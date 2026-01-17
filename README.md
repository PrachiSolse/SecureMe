# SecureMe
<p>🛡️ SecureMe: Privacy-First Breach Detector
SecureMe is a high-security Python dashboard that audits password safety against 12.5 billion+ leaked credentials without ever exposing the user's secret to the internet.</p>

🔗 Launch Live App : https://secureme-kst3cubgmuywbmoopeksku.streamlit.app/
🚀 What makes SecureMe special?
Zero-Knowledge Audit: Uses k-Anonymity via the Have I Been Pwned API. Only 5 characters of a password's hash are transmitted; your actual password stays 100% local.
Hybrid Analysis: Combines Reactive Security (checking historical leaks) with Proactive Security (real-time complexity scoring).
Modern UX: A clean, responsive dashboard built for speed and clarity.
🛠️ Technical Stack
Python 3.12+ - Core logic
Streamlit - Web Interface
Requests & Hashlib - API communication and SHA-1 Hashing
🧬 The "Under the Hood" Logic
Hash: SecureMe generates a SHA-1 fingerprint of the user input.
Prefix: It sends only the first 5 characters of that fingerprint to the cloud.
Local Match: The API returns a list of potential matches, and SecureMe verifies the final result on the user's machine.
