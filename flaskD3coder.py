#!/usr/bin/env python3
import base64
import zlib
import sys
import argparse
import textwrap

# --- ANSI COLORS ---
RED     = "\033[91m"
GREEN   = "\033[92m"
CYAN    = "\033[96m"
YELLOW  = "\033[93m"
RESET   = "\033[0m"
BOLD    = "\033[1m"

BANNER = f"""
{CYAN}{BOLD}
   ███████╗██╗      █████╗ ███████╗██╗  ██╗
   ██╔════╝██║     ██╔══██╗██╔════╝██║ ██╔╝
   █████╗  ██║     ███████║███████╗█████╔╝
   ██╔══╝  ██║     ██╔══██║╚════██║██╔═██╗
   ██║     ███████╗██║  ██║███████║██║  ██╗
   ╚═╝     ╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝

          FlaskD3coder — decode Flask sessions
{RESET}
"""

def die(msg):
    print(f"{RED}[!] {msg}{RESET}")
    sys.exit(1)

def info(msg):
    print(f"{CYAN}[*] {msg}{RESET}")

def success(msg):
    print(f"{GREEN}[+] {msg}{RESET}")

def decode_flask_session(cookie):
    if cookie.startswith("."):
        cookie = cookie[1:]

    parts = cookie.split(".")
    if len(parts) < 3:
        die("Not a valid Flask session cookie")

    payload = parts[0]
    info("Detected Flask-style session cookie")
    info("Fixing Base64 padding")

    payload += "=" * (-len(payload) % 4)

    try:
        raw = base64.urlsafe_b64decode(payload)
        info("Base64 decoding OK")
    except Exception as e:
        die(f"Base64 decoding failed: {e}")

    try:
        decompressed = zlib.decompress(raw)
        success("zlib decompression OK")
    except Exception as e:
        die(f"zlib decompression failed: {e}")

    try:
        text = decompressed.decode()
    except:
        text = repr(decompressed)

    print(f"\n{YELLOW}{BOLD}--- Decoded Session Payload ---{RESET}")
    print(textwrap.indent(text, "  "))
    print(f"{YELLOW}{BOLD}--------------------------------{RESET}")

def main():
    print(BANNER)

    parser = argparse.ArgumentParser(
        prog="FlaskD3coder",
        formatter_class=argparse.RawTextHelpFormatter,
        description=f"""{BOLD}Decode Flask session cookies (read-only){RESET}

This tool:
  • Decodes URL-safe Base64
  • Decompresses zlib payloads
  • Prints Flask session contents

What it does NOT do:
  • Forge sessions
  • Crack SECRET_KEY
  • Verify signatures
"""
    )

    parser.add_argument(
        "cookie",
        help="Flask session cookie value (paste it as-is)"
    )

    args = parser.parse_args()
    decode_flask_session(args.cookie)

if __name__ == "__main__":
    main()

