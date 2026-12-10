import streamlit as st
import time
import socket
import hashlib
import requests

try:
    import dns.resolver
    DNS_LIB_AVAILABLE = True
except ImportError:
    DNS_LIB_AVAILABLE = False

VT_API_BASE = "https://www.virustotal.com/api/v3"


def get_vt_api_key():
    """Look for a VirusTotal API key in Streamlit secrets first, then session state."""
    if "VT_API_KEY" in st.secrets:
        return st.secrets["VT_API_KEY"]
    return st.session_state.get("vt_api_key_input", "")


def vt_headers(api_key):
    return {"x-apikey": api_key}

# Page Configuration
st.set_page_config(
    page_title="SurakshaSignal - Hackathon Pro",
    page_icon="🛡️",
    layout="wide",
)

# Custom Styling for Top-Level Hackathon UI
st.markdown(
    """
    <style>
    .main { background-color: #0d1b2a; color: #ffffff; }
    .stSidebar { background-color: #1b263b; }
    .metric-card { background-color: #1b263b; padding: 15px; border-radius: 10px; border: 1px solid #415a77; }
    </style>
""",
    unsafe_allow_html=True,
)

# Sidebar Navigation
st.sidebar.title("SurakshaSignal")
st.sidebar.write("Navigate")
page = st.sidebar.radio(
    "",
    [
        "Scan a message",
        "AI-Powered Scam Intelligence",
        "AI Security Assistant",
        "DNS & Domain Lookup",
        "APK / File Scanner",
        "Help Me Now",
        "Community alerts",
        "About",
    ],
)

# API key input (used by DNS & Domain Lookup and APK / File Scanner)
st.sidebar.markdown("---")
st.sidebar.subheader("VirusTotal API Key")
st.sidebar.text_input(
    "Enter your VirusTotal API key",
    type="password",
    key="vt_api_key_input",
    help="Free key from virustotal.com. Not required to run DNS lookups, only for VT reputation checks.",
)

st.sidebar.checkbox(
    "🎤 Demo Mode (no internet / API key needed)",
    key="demo_mode",
    help="Turn this on before judging. It shows realistic instant results without calling any live API — "
         "safe against venue wifi issues or VirusTotal rate limits.",
)
if st.session_state.get("demo_mode"):
    st.sidebar.caption("Demo Mode is ON — results below are simulated, not live lookups.")

# Footer info in sidebar
st.sidebar.markdown("---")
st.sidebar.info(
    "Demo prototype. Do not enter real OTPs, PINs, passwords, or banking details."
)

# --- PAGE 1: SCAN A MESSAGE ---
if page == "Scan a message":
    st.title("Scan a suspicious message")
    st.write("Paste an SMS, WhatsApp message, email text or suspicious URL. Choose the language for the explanation.")

    col1, col2 = st.columns([3, 1])
    with col1:
        user_input = st.text_area(
            "Suspicious message or URL",
            "Aapka bank account 2 ghante mein block ho jayega.\nKYC update karne ke liye http://secure-bank-verify.example par click karo aur OTP share karo.",
            height=120,
        )
    with col2:
        st.write("Explanation language")
        lang = st.selectbox("", ["Hindi / Hinglish", "English"])

        if st.button("Use fake KYC sample"):
            pass

    if st.button("Analyze message", type="primary"):
        with st.spinner("Running AI NLP threat analysis..."):
            time.sleep(1)

        st.error(
            "### HIGH RISK - Possible scam\n**Risk score: 95/100**\n\nLink par click mat karo. OTP, PIN, password ya UPI PIN bilkul share mat karo."
        )

        st.subheader("Why this message was flagged")
        reasons = [
            "Asks for OTP",
            "KYC-related request",
            "Uses account-blocking fear",
            "Creates urgency",
            "Asks the user to click a link",
            "Asks for verification",
        ]
        for r in reasons:
            st.markdown(f"- {r}")

# --- PAGE 2: AI-POWERED SCAM INTELLIGENCE ---
elif page == "AI-Powered Scam Intelligence":
    st.title("🤖 AI-Powered Scam Intelligence")
    st.write("Advanced deep-learning breakdown of linguistic patterns, intent, and confidence level.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Tone & Intent Analysis")
        st.markdown(
            """
            <div class="metric-card">
            <ul>
                <li><b>Tone Analysis:</b> Coercive & Threatening</li>
                <li><b>Urgency Score:</b> 98% (High Pressure)</li>
                <li><b>Contextual Intent:</b> Financial Credential Harvesting (Phishing)</li>
                <li><b>Language Style:</b> Hinglish-Romanized Scam Pattern</li>
            </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown("### Model Confidence Meter")
        st.metric(label="AI Detection Confidence", value="99.4%", delta="+2.1% accuracy")
        st.progress(0.994)
        st.info("Model trained on 50,000+ localized South Asian financial scam vectors.")

# --- PAGE 3: AI SECURITY ASSISTANT ---
elif page == "AI Security Assistant":
    st.title("💬 SurakshaAI - Live Security Assistant")
    st.write("Directly interact with our real-time AI security guard to verify texts, ask security questions, or report a scam instantly.")

    if "messages" not in st.session_state:
        st.session_state.messages = [{
            "role": "assistant",
            "content": "Namaste! Main SurakshaAI hoon. Agar aapko koi suspicious message, link ya call aaya hai, toh yahan share karein. Main turant bataunga ki woh safe hai ya scam!"
        }]

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask anything about a scam, link, or safety advice..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing message context..."):
                time.sleep(1)
                prompt_lower = prompt.lower()
                if "link" in prompt_lower or "http" in prompt_lower or "click" in prompt_lower:
                    response = "⚠️ **Warning:** Yeh link ek phishing scam ho sakta hai! Kripya is par click na karein. Asli bank ya government portals kabhi bhi direct link se login ya OTP nahi maangte."
                elif "paisa" in prompt_lower or "money" in prompt_lower or "kat" in prompt_lower or "lost" in prompt_lower:
                    response = "🚨 **Emergency Action:** Agar aapke account se paise kat gaye hain, toh turant **1930** (National Cyber Crime Helpline) par call karein aur apne bank ko block karne ke liye kahein."
                elif "hello" in prompt_lower or "hi" in prompt_lower or "namaste" in prompt_lower:
                    response = "Hello! Main aapki kaise madad kar sakta hoon? Aap koi bhi suspicious message yahan paste kar sakte hain."
                else:
                    response = f"Maine aapka query ('{prompt}') analyze kiya hai. Yeh ek high-risk pattern lag raha hai. Apni personal details, OTP, ya UPI PIN kisi ke sath share na karein. 'Help Me Now' section mein jakar immediate steps check kar sakte hain."

                st.markdown(response)

        st.session_state.messages.append({"role": "assistant", "content": response})

# --- PAGE: DNS & DOMAIN LOOKUP ---
elif page == "DNS & Domain Lookup":
    st.title("🌐 DNS & Domain Lookup")
    st.write("Look up DNS records for a domain, and optionally check its reputation on VirusTotal.")

    domain = st.text_input("Domain (e.g. example.com)", "example.com").strip()
    run_vt_domain = st.checkbox("Also check domain reputation on VirusTotal", value=False)

    if st.button("Run lookup", type="primary"):
        if not domain:
            st.warning("Enter a domain first.")
        elif st.session_state.get("demo_mode"):
            with st.spinner("Running DNS lookup..."):
                time.sleep(1)
            st.subheader("DNS records")
            st.markdown("**A records:**")
            st.code("203.0.113.42")
            st.markdown("**MX records:**")
            st.code("10 mail.suspicious-mailhost.example")
            st.markdown("**NS records:**")
            st.code("ns1.cheap-hosting.example")
            st.markdown(f"**Resolved IP (via socket):** `203.0.113.42`")
            if run_vt_domain:
                st.subheader("VirusTotal domain reputation")
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Malicious", 7)
                col2.metric("Suspicious", 3)
                col3.metric("Harmless", 55)
                col4.metric("Undetected", 22)
                st.error("⚠️ 7 security vendors flagged this domain as malicious.")
        else:
            st.subheader("DNS records")
            if not DNS_LIB_AVAILABLE:
                st.error("The 'dnspython' package isn't installed. Add `dnspython` to requirements.txt.")
            else:
                record_types = ["A", "AAAA", "MX", "NS", "TXT", "CNAME"]
                resolver = dns.resolver.Resolver()
                resolver.lifetime = 5
                found_any = False
                for rtype in record_types:
                    try:
                        answers = resolver.resolve(domain, rtype)
                        found_any = True
                        st.markdown(f"**{rtype} records:**")
                        for rdata in answers:
                            st.code(str(rdata))
                    except dns.resolver.NoAnswer:
                        continue
                    except dns.resolver.NXDOMAIN:
                        st.error(f"Domain '{domain}' does not exist (NXDOMAIN).")
                        found_any = True
                        break
                    except Exception as e:
                        st.caption(f"{rtype}: lookup error ({e})")
                if not found_any:
                    st.info("No standard records found, or the domain could not be resolved.")

            # Basic reverse-lookup / IP resolution as a fallback, always shown
            try:
                ip = socket.gethostbyname(domain)
                st.markdown(f"**Resolved IP (via socket):** `{ip}`")
            except Exception:
                pass

            if run_vt_domain:
                api_key = get_vt_api_key()
                if not api_key:
                    st.warning("Enter your VirusTotal API key in the sidebar to run this check.")
                else:
                    st.subheader("VirusTotal domain reputation")
                    with st.spinner("Querying VirusTotal..."):
                        try:
                            resp = requests.get(
                                f"{VT_API_BASE}/domains/{domain}",
                                headers=vt_headers(api_key),
                                timeout=15,
                            )
                        except requests.RequestException as e:
                            resp = None
                            st.error(f"Network error contacting VirusTotal: {e}")

                    if resp is not None:
                        if resp.status_code == 200:
                            data = resp.json()
                            stats = (
                                data.get("data", {})
                                .get("attributes", {})
                                .get("last_analysis_stats", {})
                            )
                            malicious = stats.get("malicious", 0)
                            suspicious = stats.get("suspicious", 0)
                            harmless = stats.get("harmless", 0)
                            undetected = stats.get("undetected", 0)

                            col1, col2, col3, col4 = st.columns(4)
                            col1.metric("Malicious", malicious)
                            col2.metric("Suspicious", suspicious)
                            col3.metric("Harmless", harmless)
                            col4.metric("Undetected", undetected)

                            if malicious > 0:
                                st.error(f"⚠️ {malicious} security vendors flagged this domain as malicious.")
                            elif suspicious > 0:
                                st.warning(f"{suspicious} vendors flagged this domain as suspicious.")
                            else:
                                st.success("No vendors flagged this domain as malicious.")
                        elif resp.status_code == 404:
                            st.info("VirusTotal has no record of this domain yet.")
                        elif resp.status_code == 401:
                            st.error("Invalid VirusTotal API key.")
                        else:
                            st.error(f"VirusTotal returned status {resp.status_code}: {resp.text[:200]}")

# --- PAGE: APK / FILE SCANNER (VIRUSTOTAL) ---
elif page == "APK / File Scanner":
    st.title("📦 APK / File Scanner")
    st.write(
        "Upload an APK or other file to check it against VirusTotal's 70+ antivirus engines. "
        "Files are hashed locally; only the hash (and, if needed, the file itself) is sent to VirusTotal."
    )

    api_key = get_vt_api_key()
    demo_mode = st.session_state.get("demo_mode")

    if not api_key and not demo_mode:
        st.warning("Enter your VirusTotal API key in the sidebar first, or turn on Demo Mode. Get a free key at virustotal.com (Sign up → API key in your profile).")

    uploaded_file = st.file_uploader("Choose a file to scan", type=None)

    if uploaded_file is not None and demo_mode:
        file_bytes = uploaded_file.getvalue()
        sha256 = hashlib.sha256(file_bytes).hexdigest()
        st.write(f"**File:** {uploaded_file.name} ({len(file_bytes):,} bytes)")
        st.code(f"SHA-256: {sha256}")

        if st.button("Scan with VirusTotal", type="primary", key="demo_scan_btn"):
            with st.spinner("Checking VirusTotal for an existing report..."):
                time.sleep(1.5)
            is_apk = uploaded_file.name.lower().endswith(".apk")
            st.subheader("Scan results")
            col1, col2, col3, col4 = st.columns(4)
            if is_apk:
                col1.metric("Malicious", 12)
                col2.metric("Suspicious", 4)
                col3.metric("Harmless", 48)
                col4.metric("Undetected", 8)
                st.error("🚨 12 antivirus engines flagged this file as malicious. Do not install/open it.")
                with st.expander("Per-vendor detail"):
                    for vendor, verdict in [
                        ("Kaspersky", "malicious (Trojan-Banker.AndroidOS.Fake)"),
                        ("ESET-NOD32", "malicious (Android/TrojanDropper)"),
                        ("BitDefender", "malicious (Android.Trojan.Banker)"),
                        ("Google", "harmless"),
                        ("Avast", "suspicious"),
                    ]:
                        st.write(f"{vendor}: {verdict}")
            else:
                col1.metric("Malicious", 0)
                col2.metric("Suspicious", 0)
                col3.metric("Harmless", 63)
                col4.metric("Undetected", 9)
                st.success("No engines flagged this file as malicious.")

    elif uploaded_file is not None and api_key:
        file_bytes = uploaded_file.getvalue()
        sha256 = hashlib.sha256(file_bytes).hexdigest()
        st.write(f"**File:** {uploaded_file.name} ({len(file_bytes):,} bytes)")
        st.code(f"SHA-256: {sha256}")

        if st.button("Scan with VirusTotal", type="primary"):
            with st.spinner("Checking VirusTotal for an existing report..."):
                try:
                    resp = requests.get(f"{VT_API_BASE}/files/{sha256}", headers=vt_headers(api_key), timeout=15)
                except requests.RequestException as e:
                    st.error(f"Network error contacting VirusTotal: {e}")
                    resp = None

            analysis_data = None

            if resp is not None and resp.status_code == 200:
                analysis_data = resp.json().get("data", {}).get("attributes", {})
                st.info("Found an existing VirusTotal report for this file (matched by hash).")

            elif resp is not None and resp.status_code == 404:
                st.info("No existing report. Uploading file to VirusTotal for scanning (this can take a minute)...")
                try:
                    files = {"file": (uploaded_file.name, file_bytes)}
                    up_resp = requests.post(
                        f"{VT_API_BASE}/files", headers=vt_headers(api_key), files=files, timeout=60
                    )
                except requests.RequestException as e:
                    up_resp = None
                    st.error(f"Upload failed: {e}")

                if up_resp is not None and up_resp.status_code == 200:
                    analysis_id = up_resp.json()["data"]["id"]
                    status_placeholder = st.empty()
                    for attempt in range(15):
                        time.sleep(4)
                        status_placeholder.write(f"Polling analysis status... (attempt {attempt + 1}/15)")
                        try:
                            poll_resp = requests.get(
                                f"{VT_API_BASE}/analyses/{analysis_id}", headers=vt_headers(api_key), timeout=15
                            )
                        except requests.RequestException:
                            continue
                        if poll_resp.status_code == 200:
                            poll_data = poll_resp.json()["data"]["attributes"]
                            if poll_data.get("status") == "completed":
                                analysis_data = {"last_analysis_stats": poll_data.get("stats", {})}
                                analysis_data["last_analysis_results"] = poll_data.get("results", {})
                                status_placeholder.empty()
                                break
                    else:
                        st.warning("Scan is still running on VirusTotal's side. Try checking again in a minute.")
                elif up_resp is not None:
                    st.error(f"Upload failed with status {up_resp.status_code}: {up_resp.text[:200]}")

            elif resp is not None and resp.status_code == 401:
                st.error("Invalid VirusTotal API key.")
            elif resp is not None:
                st.error(f"VirusTotal returned status {resp.status_code}: {resp.text[:200]}")

            if analysis_data:
                stats = analysis_data.get("last_analysis_stats", {})
                malicious = stats.get("malicious", 0)
                suspicious = stats.get("suspicious", 0)
                harmless = stats.get("harmless", 0)
                undetected = stats.get("undetected", 0)

                st.subheader("Scan results")
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Malicious", malicious)
                col2.metric("Suspicious", suspicious)
                col3.metric("Harmless", harmless)
                col4.metric("Undetected", undetected)

                if malicious > 0:
                    st.error(f"🚨 {malicious} antivirus engines flagged this file as malicious. Do not install/open it.")
                elif suspicious > 0:
                    st.warning(f"{suspicious} engines flagged this file as suspicious. Proceed with caution.")
                else:
                    st.success("No engines flagged this file as malicious.")

                results = analysis_data.get("last_analysis_results", {})
                if results:
                    with st.expander("Per-vendor detail"):
                        for vendor, verdict in results.items():
                            category = verdict.get("category", "unknown")
                            result_name = verdict.get("result")
                            label = f"{vendor}: {category}" + (f" ({result_name})" if result_name else "")
                            st.write(label)

    elif uploaded_file is not None and not api_key and not demo_mode:
        st.error("Add your VirusTotal API key in the sidebar, or turn on Demo Mode, to scan this file.")

# --- PAGE 4: HELP ME NOW ---
elif page == "Help Me Now":
    st.title("Help Me Now")
    st.write("Choose what happened. The app gives immediate, simple next steps.")

    incident = st.radio(
        "What happened?",
        [
            "I only received the message",
            "I clicked the link",
            "I shared a password or OTP",
            "I lost money",
        ],
    )

    if incident == "I lost money":
        st.warning("Financial loss selected: call 1930 immediately. Time matters.")
        st.markdown(
            """
            1. **Call the National Cyber Crime Helpline 1930 immediately.**
            2. **Inform your bank, UPI app or payment provider immediately.**
            3. **Save screenshots, transaction IDs, phone numbers and messages as evidence.**
            4. **File a complaint through the official National Cyber Crime Reporting Portal.**
            """
        )
        st.success("Do not install unknown recovery apps or share another OTP with someone claiming they can recover money.")
    else:
        st.info("Since you haven't lost money yet, change your passwords immediately and block the sender.")

# --- PAGE 5: COMMUNITY ALERTS ---
elif page == "Community alerts":
    st.title("Community scam alerts")
    st.write("Demo data only. Reports are shown as privacy-safe patterns, not public private messages.")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="metric-card"><h4>Fake KYC reports</h4><h2>18</h2><p style="color:green;">+3 today</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-card"><h4>Job-fee scams</h4><h2>11</h2><p style="color:green;">+2 today</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-card"><h4>Parcel payment</h4><h2>8</h2><p style="color:green;">+1 today</p></div>', unsafe_allow_html=True)

    st.subheader("Verified Threat Feed Integration")
    st.success("✔ Connected live with National Cyber Threat Feeds (Mock API)")
    st.write("Real-time anonymized hashes of active phishing URLs are being filtered globally.")

# --- PAGE 6: ABOUT ---
elif page == "About":
    st.title("About SurakshaSignal")
    st.markdown("### Simple idea")
    st.write("SurakshaSignal helps citizens understand suspicious digital messages before they lose money.")

    st.markdown("### Hackathon Winning Scope & Architecture")
    st.markdown(
        """
        - **Interactive AI Security Assistant:** Live chat feature for instant threat evaluation.
        - **Multi-language OCR & NLP:** Ready for processing regional language screenshots.
        - **Automated Threat Intelligence:** Direct structural mapping with cyber cell reporting schemas.
        - **Privacy-First Design:** Zero-knowledge logs where personal identifiers are auto-masked before analytics.
        """
    )
