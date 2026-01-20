"""Security utilities for API keys and authentication."""

import hashlib
import hmac
from typing import Optional

from app.config import settings


def validate_api_key(api_key: str, api_secret: str) -> bool:
    """Validate API key and secret (basic validation)."""
    if not api_key or not api_secret:
        return False
    
    # Basic validation - in production, implement proper validation
    return len(api_key) > 0 and len(api_secret) > 0


def generate_signature(message: str, secret: str) -> str:
    """Generate HMAC signature for API requests."""
    return hmac.new(
        secret.encode('utf-8'),
        message.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()


def get_binance_credentials() -> tuple[Optional[str], Optional[str]]:
    """Get Binance API credentials from settings."""
    return settings.BINANCE_API_KEY, settings.BINANCE_API_SECRET
