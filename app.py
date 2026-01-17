import streamlit as st
import hashlib
import requests
import re

# Set up the look of the website
st.set_page_config(page_title="VaultGuard 2026", page_icon="🛡️")

# --- THE LOGIC ---
def check_pwned_api(password):
    sha1_hash = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix, suffix = sha1_hash[:5], sha1_hash[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    
    response = requests.get(url)
    hashes = (line.split(':') for line in response.text.splitlines())
    for h, count in hashes:
        if h == suffix:
            return int(count)
    return 0

# --- THE USER INTERFACE ---
st.title("🛡️ VaultGuard Password Audit")
st.write("Check if your password has been stolen in a data breach.")

user_pw = st.text_input("Enter Password to Check:", type="password")

if user_pw:
    # 1. Check for breaches
    with st.spinner("Scanning databases..."):
        leaks = check_pwned_api(user_pw)
    
    # 2. Show results
    if leaks > 0:
        st.error(f"⚠️ DANGER: This password was found in {leaks:,} public leaks!")
        st.progress(20)
    else:
        st.success("✅ SECURE: No known breaches found for this password.")
        st.progress(100)
    
    # 3. Sidebar Educational Info
    st.sidebar.info("How it works: We use k-Anonymity. We only send the first 5 characters of your hash to the API, keeping your full password 100% private.")
