# SecureMe
<p>🛡️ SecureMe: Privacy-First Breach Detector
SecureMe is a high-security Python dashboard that audits password safety against 12.5 billion+ leaked credentials without ever exposing the user's secret to the internet.</p>

<p>🔗 Launch Live App : https://secureme-kst3cubgmuywbmoopeksku.streamlit.app/</p>

<p>🚀 What makes SecureMe special?</p>

<p>Zero-Knowledge Audit: Uses k-Anonymity via the Have I Been Pwned API. Only 5 characters of a password's hash are transmitted; your actual password stays 100% local.</p>

<p>Hybrid Analysis: Combines Reactive Security (checking historical leaks) with Proactive Security (real-time complexity scoring).</p>

<p>Modern UX: A clean, responsive dashboard built for speed and clarity.</p>

<p>🛠️ Technical Stack</p>

<p>Python 3.12+ - Core logic</p>

<p>Streamlit - Web Interface</p>

<p>Requests & Hashlib - API communication and SHA-1 Hashing</p>

<p>🧬 The "Under the Hood" Logic</p>

<p>Hash: SecureMe generates a SHA-1 fingerprint of the user input.</p>

<p>Prefix: It sends only the first 5 characters of that fingerprint to the cloud.</p>

<p>Local Match: The API returns a list of potential matches, and SecureMe verifies the final result on the user's machine.</p>
