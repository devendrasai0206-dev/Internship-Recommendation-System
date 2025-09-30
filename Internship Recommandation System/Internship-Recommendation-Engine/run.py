#!/usr/bin/env python3
"""
Run script for the Internship Recommendation Engine.

This script provides a convenient way to run the application with different
configurations and options.
"""

import os
import sys
import argparse
from pathlib import Path

# Add src directory to Python path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from src.main import create_app


def main():
    """Main entry point for the application."""
    parser = argparse.ArgumentParser(description='Internship Recommendation Engine')
    parser.add_argument('--host', default='127.0.0.1', help='Host to bind to')
    parser.add_argument('--port', type=int, default=5000, help='Port to bind to')
    parser.add_argument('--debug', action='store_true', help='Enable debug mode')
    parser.add_argument('--reload', action='store_true', help='Enable auto-reload')
    parser.add_argument('--log-level', default='INFO', 
                       choices=['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'],
                       help='Log level')
    parser.add_argument('--config', help='Configuration file path')
    
    args = parser.parse_args()
    
    # Print startup information
    print(f"Starting Internship Recommendation Engine")
    print(f"Debug mode: {args.debug}")
    
    # Create Flask app
    app = create_app()
    
    # Configure app based on arguments
    if args.debug:
        app.config['DEBUG'] = True
        app.config['TEMPLATES_AUTO_RELOAD'] = True
    
    # Run the application
    try:
        app.run(
            host=args.host,
            port=args.port,
            debug=args.debug,
            use_reloader=args.reload
        )
    except KeyboardInterrupt:
        print("Application stopped by user")
    except Exception as e:
        print(f"Application error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
