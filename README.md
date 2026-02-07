# FlaskD3coder 🧪🍪

**Decode Flask session cookies. Read-only. No suffering.**

> Are you tired of copying the same Python snippet from random blogs?
> Are you FED UP with asking ChatGPT *again* how to decode a Flask session?
> Do Flask cookies keep whispering secrets you can’t quite hear?

**NOOOOOOOOW** introducing **FlaskD3coder** —
a tool created by **security engineers for security engineers**
💸 **ONLY 0.00$** in the open‑source markets 💸

---

## What is this?

`FlaskD3coder` is a **read-only decoder** for Flask session cookies.

It does ONE job:

* Takes a Flask session cookie
* Decodes it
* Decompresses it
* Prints what the app *should not have trusted the client with*

No magic.
No crypto breaking.
Just **truth**.

---

## Why does this exist?

Because:

* Developers store **OTP, passwords, and secrets** in cookies
* They think *“signed = encrypted”*
* They are wrong
* And you keep wasting time rewriting the same decoder

**Pain is inefficient.**
So this tool exists.

---

## Features 🔥

This tool:

* ✅ Detects Flask-style session cookies
* ✅ Fixes Base64 padding automatically
* ✅ Decodes URL-safe Base64
* ✅ Decompresses zlib-compressed payloads
* ✅ Prints session contents in plain text

This tool does **NOT**:

* ❌ Forge sessions
* ❌ Crack `SECRET_KEY`
* ❌ Verify signatures
* ❌ Do crypto wizardry
* ❌ Save badly designed apps

---

## Installation

No pip. No drama. Just Python.

```sh
git clone https://github.com/KoussayDhifi/flaskD3coder.git
cd FlaskD3coder
```

Python 3 required.
Brain required.

---

## Usage

Paste the Flask session cookie **as-is** between double quotes.

```sh
python3 flaskD3coder.py ".eJw9jDsOwyAQRO9CnQICNpDLoMXsKlFsQHxkRZHvHgqUbuaN3nzZ9mof9mDEbmyrhVxLb4wDiJU4p2VVCizpuwHJJQTjvVWeOElrbACJZnjU991FOHD-pJZHUkpooUfNUOuZSphrfqaILvbDY5moVyx___oBuLQsQw.aYdc_Q.8lNWGN2dwIgW9e-wbKHarGCPNwA"
```

### Output

```text
[*] Detected Flask-style session cookie
[*] Fixing Base64 padding
[*] Base64 decoding OK
[+] zlib decompression OK

--- Decoded Session Payload ---
{"city":"f","csrf_token":"16f00f5644a9f728a303ad8bb94bf0f3989da3e8","full_name":"f","otp":"441717","password":"f","phone_number":"f","username":"f"}
--------------------------------
```

If you see secrets here, congratulations 🎉
The app is already compromised.

---

## When should I use this?

* 🏴‍☠️ CTFs
* 🐞 Bug bounty
* 🔍 Pentests
* 😐 “Why is this OTP client-side?” moments
* 🤨 Anytime you see `session=` and feel suspicious

---

## Security Disclaimer ⚠️

If this tool works on your application:

* the problem is **not the tool**
* the problem is **your architecture**

Signed ≠ encrypted
Integrity ≠ confidentiality
Client-side ≠ safe

---

## Philosophy

> Solve challenge
> Extract lesson
> Write tool
> Never suffer again
> Leave

---

## License

MIT — because gatekeeping tools is cringe.

---

## Final Words

If FlaskD3coder saved you time:

* ⭐ Star the repo
* 🧠 Fix your apps
* 🔥 Stop storing secrets in cookies

Happy hacking.
And remember: **Base64 is not security.** 😌

