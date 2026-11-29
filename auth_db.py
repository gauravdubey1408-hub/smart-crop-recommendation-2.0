import os
import re
import secrets
from datetime import datetime, timedelta
from pathlib import Path

from dotenv import load_dotenv

try:
    from supabase import Client, create_client
    HAS_SUPABASE_PKG = True
except Exception:
    Client = None
    create_client = None
    HAS_SUPABASE_PKG = False

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH, override=False)

OTP_EXPIRY_MINUTES = 5


def normalize_phone(phone: str) -> str:
    """Extract digits and normalize 10-digit Indian mobile number."""
    digits = re.sub(r"\D", "", str(phone or ""))
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    elif len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    return digits


def is_valid_indian_mobile(phone: str) -> bool:
    """Validate 10-digit mobile number starting with 6-9."""
    normalized = normalize_phone(phone)
    return bool(re.fullmatch(r"[6-9]\d{9}", normalized))


def _get_supabase_client() -> tuple[Client | None, str]:
    """Return a Supabase client if SUPABASE_URL and SUPABASE_KEY are properly set."""
    if ENV_PATH.exists():
        load_dotenv(dotenv_path=ENV_PATH, override=True)

    if not HAS_SUPABASE_PKG or create_client is None:
        return None, "Supabase library (`supabase`) is not installed. Run: pip install supabase"

    url = str(os.getenv("SUPABASE_URL", "") or "").strip().strip('"').strip("'").rstrip("/")
    if ".supabase.co/" in url:
        url = url.split(".supabase.co/")[0] + ".supabase.co"

    key = str(os.getenv("SUPABASE_KEY", "") or "").strip().strip('"').strip("'")

    if not url or not key:
        return None, "SUPABASE_URL or SUPABASE_KEY is missing in .env file."

    if not url.startswith("https://"):
        return None, "SUPABASE_URL must be a valid https:// project URL."

    try:
        client = create_client(url, key)
        return client, ""
    except Exception as exc:
        return None, f"Failed to initialize Supabase client: {exc}"


def init_db() -> None:
    """Verify Supabase configuration on startup without creating local SQLite DB."""
    _get_supabase_client()


def _parse_dt(value: str) -> datetime:
    dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    if dt.tzinfo is not None:
        return dt.astimezone().replace(tzinfo=None)
    return dt


def get_farmer_by_phone(phone: str) -> dict | None:
    """Fetch existing farmer profile by phone number from Supabase only."""
    normalized = normalize_phone(phone)
    if not normalized:
        return None

    sb, err = _get_supabase_client()
    if sb is None or err:
        return None

    try:
        res = (
            sb.table("farmers")
            .select("*")
            .eq("phone_number", normalized)
            .limit(1)
            .execute()
        )
        rows = getattr(res, "data", None) or []
        if rows and isinstance(rows[0], dict):
            return rows[0]
        return None
    except Exception:
        return None


def create_otp(phone: str) -> tuple[bool, str, str]:
    """Generate a 6-digit OTP and store it in Supabase otp_codes table."""
    if not is_valid_indian_mobile(phone):
        return False, "Please enter a valid 10-digit mobile number.", ""

    sb, err = _get_supabase_client()
    if sb is None or err:
        return False, f"Supabase not connected: {err}", ""

    normalized = normalize_phone(phone)
    otp_code = f"{secrets.randbelow(900000) + 100000:06d}"
    expires_at = (datetime.now() + timedelta(minutes=OTP_EXPIRY_MINUTES)).isoformat()

    try:
        sb.table("otp_codes").upsert(
            {
                "phone_number": normalized,
                "otp_code": otp_code,
                "expires_at": expires_at,
            },
            on_conflict="phone_number",
        ).execute()
        return True, f"OTP sent and saved to Supabase (valid for {OTP_EXPIRY_MINUTES} minutes).", otp_code
    except Exception as exc:
        return False, f"Could not save OTP in Supabase: {exc}", ""


def verify_otp_and_login(
    phone: str,
    otp_input: str,
    name: str,
    state: str,
    district: str,
) -> tuple[bool, str, dict | None]:
    """Verify OTP against Supabase and insert/update farmer record in Supabase only."""
    normalized = normalize_phone(phone)
    clean_name = " ".join(str(name or "").strip().split())
    clean_state = str(state or "").strip()
    clean_district = str(district or "").strip()
    clean_otp = str(otp_input or "").strip()

    if not is_valid_indian_mobile(normalized):
        return False, "Invalid mobile number.", None
    if not clean_name:
        return False, "Please enter farmer name.", None
    if not clean_state or not clean_district:
        return False, "Please select state and district.", None
    if not clean_otp:
        return False, "Please enter the OTP.", None

    sb, err = _get_supabase_client()
    if sb is None or err:
        return False, f"Supabase not connected: {err}", None

    try:
        otp_res = (
            sb.table("otp_codes")
            .select("otp_code, expires_at")
            .eq("phone_number", normalized)
            .limit(1)
            .execute()
        )
        otp_rows = getattr(otp_res, "data", None) or []
        if not otp_rows:
            return False, "No active OTP found. Please request a new OTP.", None

        otp_row = otp_rows[0]
        if datetime.now() > _parse_dt(otp_row["expires_at"]):
            sb.table("otp_codes").delete().eq("phone_number", normalized).execute()
            return False, "OTP has expired. Please request a new OTP.", None

        if clean_otp != str(otp_row["otp_code"]).strip():
            return False, "Incorrect OTP. Please try again.", None

        now_str = datetime.now().isoformat()
        existing_res = (
            sb.table("farmers")
            .select("id, created_at")
            .eq("phone_number", normalized)
            .limit(1)
            .execute()
        )
        existing_rows = getattr(existing_res, "data", None) or []

        if existing_rows:
            created_at = existing_rows[0].get("created_at", now_str)
            sb.table("farmers").update(
                {
                    "name": clean_name,
                    "state": clean_state,
                    "district": clean_district,
                    "last_login": now_str,
                }
            ).eq("phone_number", normalized).execute()
        else:
            created_at = now_str
            sb.table("farmers").insert(
                {
                    "name": clean_name,
                    "phone_number": normalized,
                    "state": clean_state,
                    "district": clean_district,
                    "created_at": created_at,
                    "last_login": now_str,
                }
            ).execute()

        sb.table("otp_codes").delete().eq("phone_number", normalized).execute()

        saved_res = (
            sb.table("farmers")
            .select("*")
            .eq("phone_number", normalized)
            .limit(1)
            .execute()
        )
        saved_rows = getattr(saved_res, "data", None) or []
        profile = saved_rows[0] if saved_rows else {
            "name": clean_name,
            "phone_number": normalized,
            "state": clean_state,
            "district": clean_district,
            "created_at": created_at,
            "last_login": now_str,
        }
        return True, "Login successful. Farmer data stored in Supabase.", profile

    except Exception as exc:
        return False, f"Supabase storage error during login: {exc}", None