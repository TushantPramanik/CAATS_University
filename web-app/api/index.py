"""Vercel Python serverless entrypoint wrapping the CAATS University HTTP handler."""
from pathlib import Path
import sys

WEB_APP_DIR = Path(__file__).resolve().parent.parent
if str(WEB_APP_DIR) not in sys.path:
    sys.path.insert(0, str(WEB_APP_DIR))

from app import Handler


class handler(Handler):
    """Vercel expects a top-level `handler` subclassing BaseHTTPRequestHandler."""
