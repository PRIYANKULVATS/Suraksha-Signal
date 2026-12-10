# SurakshaSignal 🛡️

**An AI-assisted scam and phishing awareness tool for everyday users — with real DNS reputation lookups and VirusTotal-powered APK/file scanning.**

## The problem

Phishing SMS, fake KYC messages, and malicious APKs (fake bank/UPI apps) cause massive financial loss in India every year, disproportionately affecting people unfamiliar with digital scam patterns. Most victims have no quick way to check "is this link/file safe?" before it's too late.

## What SurakshaSignal does

| Feature | What it does |
|---|---|
| **Scan a message** | Paste an SMS/WhatsApp/email text and get a plain-language risk breakdown (urgency cues, OTP requests, fake links) |
| **AI-Powered Scam Intelligence** | Tone, intent, and confidence scoring for the pasted message |
| **AI Security Assistant** | A chat-style assistant for quick safety questions in Hindi/Hinglish or English |
| **DNS & Domain Lookup** | Real DNS record lookups (A/MX/NS/TXT/CNAME) plus live VirusTotal domain reputation |
| **APK / File Scanner** | Upload an APK or any file — SHA-256 hashed locally, checked/scanned against 70+ AV engines via the VirusTotal API |
| **Help Me Now** | Immediate action checklist if a user already clicked a link, shared an OTP, or lost money (incl. India's 1930 cyber helpline) |
| **Community alerts** | Aggregate, privacy-safe view of recently reported scam patterns |

## Tech stack

- **Frontend/App:** Streamlit (Python)
- **DNS resolution:** `dnspython`
- **Threat intelligence:** VirusTotal Public API v3 (`requests`)
- **Hashing:** Python `hashlib` (SHA-256, computed client-side before any network call)

## Running locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (usually `http://localhost:8501`).

### VirusTotal API key (optional but recommended)

Get a free key at [virustotal.com](https://www.virustotal.com) → sign up → your profile → API key. Free tier allows ~4 requests/minute and 500/day, which is enough for a live demo.

- **Local/dev:** paste it into the sidebar "VirusTotal API Key" field.
- **Deployed (Streamlit Community Cloud):** add it under app Settings → Secrets as:
  ```toml
  VT_API_KEY = "your_key_here"
  ```

### 🎤 Demo Mode

If you don't want to depend on venue wifi or a live API during judging, toggle **"Demo Mode"** in the sidebar. It shows realistic, pre-scripted results for the DNS Lookup and APK Scanner pages instantly, with no network calls — safe to use even fully offline.

## Suggested 3-minute demo script for judges

1. **Hook (20s):** "Every year millions of people in India lose money to fake KYC SMS and fraudulent banking APKs. SurakshaSignal helps a normal user check both in seconds."
2. **Scan a message (30s):** Show the pre-filled fake KYC SMS example → click Analyze → point out the risk score and flagged reasons.
3. **AI Security Assistant (30s):** Ask it "is this link safe?" in the chat, show the Hinglish response.
4. **DNS & Domain Lookup (40s):** Enter a domain, run the lookup, check the VirusTotal domain reputation panel.
5. **APK / File Scanner (40s):** Upload a sample `.apk`, run the scan, show the malicious/suspicious/harmless breakdown and per-vendor detail.
6. **Help Me Now (20s):** Show the "I lost money" flow and the 1930 helpline guidance.
7. **Close (20s):** "This is a working prototype today — DNS and file reputation checks are live against real VirusTotal data, not mocked."

## Roadmap / what we'd add with more time

- APK static analysis (permissions, manifest inspection) alongside the VirusTotal signature check
- Multi-language OCR for screenshot-based scam reports
- A browser extension / WhatsApp bot front-end for real-world reach
- Persistent, privacy-preserving community alert database (currently demo data only)

## Safety note

This is a hackathon prototype. Do not enter real OTPs, PINs, passwords, or banking details into any field.
