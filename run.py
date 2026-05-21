#!/usr/bin/env python
"""
AI-NIDS Application Entry Point
================================
Run this file to start the Flask application.

Usage:
    python run.py                 # Development mode
    python run.py --production    # Production mode (use gunicorn instead)
"""

import os
import sys
import argparse
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).resolve().parent))

# Load local environment variables early so API keys from `.env` are available
# before the Flask app reads configuration values.
try:
    from dotenv import load_dotenv

    load_dotenv(Path(__file__).resolve().parent / '.env')
except Exception:
    # Fallback: simple .env parser if python-dotenv is not installed
    try:
        env_path = Path(__file__).resolve().parent / '.env'
        if env_path.exists():
            with env_path.open('r', encoding='utf-8') as fh:
                for raw in fh:
                    line = raw.strip()
                    if not line or line.startswith('#'):
                        continue
                    if '=' not in line:
                        continue
                    key, val = line.split('=', 1)
                    key = key.strip()
                    val = val.strip().strip('"').strip("'")
                    if key and val:
                        os.environ.setdefault(key, val)
    except Exception:
        pass

from app import create_app
from config import get_config


def parse_arguments():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description='AI-NIDS - AI-Powered Network Intrusion Detection System'
    )
    parser.add_argument(
        '--host',
        type=str,
        default='127.0.0.1',
        help='Host to bind to (default: 127.0.0.1)'
    )
    parser.add_argument(
        '--port',
        type=int,
        default=5000,
        help='Port to bind to (default: 5000)'
    )
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Enable debug mode'
    )
    parser.add_argument(
        '--production',
        action='store_true',
        help='Run in production mode'
    )
    return parser.parse_args()


def main():
    """Main entry point."""
    args = parse_arguments()
    
    # Set environment
    if args.production:
        os.environ['FLASK_ENV'] = 'production'
    else:
        os.environ['FLASK_ENV'] = os.environ.get('FLASK_ENV', 'development')
    
    # Create application
    app = create_app()
    
    # Print startup banner
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║     █████╗ ██╗      ███╗   ██╗██╗██████╗ ███████╗            ║
    ║    ██╔══██╗██║      ████╗  ██║██║██╔══██╗██╔════╝            ║
    ║    ███████║██║█████╗██╔██╗ ██║██║██║  ██║███████╗            ║
    ║    ██╔══██║██║╚════╝██║╚██╗██║██║██║  ██║╚════██║            ║
    ║    ██║  ██║██║      ██║ ╚████║██║██████╔╝███████║            ║
    ║    ╚═╝  ╚═╝╚═╝      ╚═╝  ╚═══╝╚═╝╚═════╝ ╚══════╝            ║
    ║                                                               ║
    ║    AI-Powered Network Intrusion Detection System              ║
    ║    Version 1.0.0 | SOC-Grade Security                         ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)
    
    print(f"    🚀 Starting AI-NIDS...")
    print(f"    📍 Environment: {os.environ.get('FLASK_ENV', 'development')}")
    print(f"    🌐 URL: http://{args.host}:{args.port}")
    print(f"    📊 Dashboard: http://{args.host}:{args.port}/dashboard")
    print(f"    🔌 API: http://{args.host}:{args.port}/api/v1")
    print()

    debug_enabled = args.debug or (not args.production)
    # Werkzeug reloader can crash during shutdown with heavy threaded workloads on Windows.
    use_reloader = debug_enabled and os.name != 'nt'
    
    # Run application
    app.run(
        host=args.host,
        port=args.port,
        debug=debug_enabled,
        threaded=True,
        use_reloader=use_reloader
    )


if __name__ == '__main__':
    main()
