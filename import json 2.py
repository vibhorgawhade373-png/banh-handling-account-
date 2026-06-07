import json
import random
import string
from pathlib import Path
import streamlit as st

# ─── PAGE CONFIG ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Vault — Banking",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─── STYLING ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

/* ── Reset & Base ── */
html, body, [class*="css"] { font-family: 'Syne', sans-serif; }
.stApp { background: #0A0A0F; }

/* ── Hide Streamlit Branding ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2.5rem 1rem 4rem; max-width: 680px; }

/* ── Animated Gradient Hero ── */
.vault-hero {
    text-align: center;
    padding: 3rem 0 2rem;
    position: relative;
}
.vault-hero::before {
    content: '';
    position: absolute;
    top: -40px; left: 50%;
    transform: translateX(-50%);
    width: 320px; height: 320px;
    background: radial-gradient(ellipse, rgba(99,102,241,.25) 0%, transparent 70%);
    pointer-events: none;
}
.vault-logo {
    font-size: 3.8rem;
    font-weight: 800;
    letter-spacing: -2px;
    background: linear-gradient(135deg, #e0e7ff 0%, #818cf8 50%, #4f46e5 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    line-height: 1;
}
.vault-sub {
    color: #64748b;
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    margin-top: 0.4rem;
}

/* ── Tab Bar ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0;
    background: #111118;
    border: 1px solid #1e1e2e;
    border-radius: 14px;
    padding: 5px;
    margin-bottom: 1.8rem;
}
.stTabs [data-baseweb="tab"] {
    flex: 1;
    border-radius: 10px;
    padding: 0.65rem 0.5rem;
    font-family: 'Syne', sans-serif;
    font-size: 0.82rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    color: #475569;
    background: transparent;
    border: none;
    transition: all .22s ease;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #4338ca, #6366f1) !important;
    color: #fff !important;
}
.stTabs [data-baseweb="tab-border"] { display: none; }
.stTabs [data-baseweb="tab-panel"] { padding: 0; }

/* ── Cards ── */
.card {
    background: #111118;
    border: 1px solid #1e1e2e;
    border-radius: 20px;
    padding: 2rem 2.2rem;
    margin-bottom: 1.2rem;
}
.card-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: #4f46e5;
    margin-bottom: 1.2rem;
}

/* ── Inputs ── */
.stTextInput > div > div > input,
.stNumberInput > div > div > input {
    background: #0d0d18 !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 12px !important;
    color: #e2e8f0 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.88rem !important;
    padding: 0.7rem 1rem !important;
    transition: border-color .2s;
}
.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 3px rgba(99,102,241,.15) !important;
}
.stTextInput label, .stNumberInput label, .stSelectbox label {
    font-family: 'Syne', sans-serif !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    color: #94a3b8 !important;
    letter-spacing: 0.02em !important;
}

/* ── Buttons ── */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #4338ca, #6366f1) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.75rem 1.5rem !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.04em !important;
    transition: all .22s ease !important;
    margin-top: 0.5rem;
}
.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 8px 24px rgba(99,102,241,.4) !important;
}
.stButton > button:active { transform: translateY(0); }

/* ── Success / Error / Info ── */
.stAlert {
    border-radius: 14px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.82rem !important;
}

/* ── Balance Display ── */
.balance-card {
    background: linear-gradient(135deg, #1e1b4b 0%, #1e1e2e 100%);
    border: 1px solid #312e81;
    border-radius: 20px;
    padding: 1.8rem 2rem;
    text-align: center;
    margin: 1rem 0;
}
.balance-amount {
    font-size: 3rem;
    font-weight: 800;
    color: #e0e7ff;
    letter-spacing: -2px;
    font-family: 'Syne', sans-serif;
}
.balance-currency {
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    color: #818cf8;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-top: 0.3rem;
}

/* ── Account Badge ── */
.acc-badge {
    display: inline-block;
    background: #0d0d18;
    border: 1px solid #1e1e2e;
    border-radius: 8px;
    padding: 0.35rem 0.8rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.78rem;
    color: #818cf8;
    letter-spacing: 0.06em;
    margin: 0.8rem 0;
}

/* ── User Row ── */
.user-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 1.2rem;
    border: 1px solid #1e1e2e;
    border-radius: 14px;
    margin-bottom: 0.7rem;
    background: #0d0d18;
    transition: border-color .2s;
}
.user-row:hover { border-color: #312e81; }
.user-name { color: #e2e8f0; font-weight: 600; font-size: 0.9rem; }
.user-email { color: #475569; font-family: 'DM Mono', monospace; font-size: 0.72rem; margin-top: 2px; }
.user-bal { color: #818cf8; font-family: 'DM Mono', monospace; font-weight: 500; font-size: 0.85rem; }

/* ── Divider ── */
.vault-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #1e1e2e, transparent);
    margin: 1.5rem 0;
}
</style>
""", unsafe_allow_html=True)

# ─── BANK LOGIC ──────────────────────────────────────────────────────────────
DATABASE = "database.json"

def load_data():
    p = Path(DATABASE)
    if p.exists():
        with open(p) as f:
            return json.loads(f.read())
    return []

def save_data(data):
    with open(DATABASE, "w") as f:
        f.write(json.dumps(data, indent=2))

def generate_account():
    alpha = random.choices(string.ascii_letters, k=8)
    num   = random.choices(string.digits, k=4)
    acc   = alpha + num
    random.shuffle(acc)
    return "".join(acc)

def find_user(data, accno, pin):
    matches = [u for u in data if u["AccountNo."] == accno and u["pin"] == pin]
    return matches[0] if matches else None

# ─── HEADER ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="vault-hero">
    <p class="vault-logo">VAULT</p>
    <p class="vault-sub">Digital Banking System</p>
</div>
""", unsafe_allow_html=True)

# ─── TABS ────────────────────────────────────────────────────────────────────
tabs = st.tabs(["✦ New Account", "↓ Deposit", "↑ Withdraw", "◎ View Users"])

# ════════════════════════════════════════════════════════
# TAB 1 — CREATE ACCOUNT
# ════════════════════════════════════════════════════════
with tabs[0]:
    st.markdown('<div class="card"><div class="card-label">01 — Open Account</div>', unsafe_allow_html=True)

    name  = st.text_input("Full Name", placeholder="e.g. Arjun Sharma")
    age   = st.number_input("Age", min_value=1, max_value=120, value=None, placeholder="Must be 12+")
    email = st.text_input("Email Address", placeholder="arjun@example.com")
    pin   = st.text_input("4-Digit PIN", type="password", placeholder="••••", max_chars=4)

    if st.button("Create Account →", key="create"):
        errors = []
        if not name.strip():            errors.append("Name is required.")
        if age is None or age < 12:     errors.append("Must be at least 12 years old.")
        if not email.strip():           errors.append("Email is required.")
        if not pin.isdigit() or len(pin) != 4:
            errors.append("PIN must be exactly 4 digits.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            data  = load_data()
            accno = generate_account()
            data.append({
                "name": name.strip(),
                "age": int(age),
                "email": email.strip(),
                "AccountNo.": accno,
                "pin": int(pin),
                "balance": 0
            })
            save_data(data)
            st.success("Account created successfully!")
            st.markdown(f"""
                <div class="balance-card">
                    <div class="balance-currency">Account Number</div>
                    <div class="balance-amount" style="font-size:1.6rem; letter-spacing:2px;">{accno}</div>
                    <div class="balance-currency" style="margin-top:.8rem;">Save this — you'll need it to transact</div>
                </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ════════════════════════════════════════════════════════
# TAB 2 — DEPOSIT
# ════════════════════════════════════════════════════════
with tabs[1]:
    st.markdown('<div class="card"><div class="card-label">02 — Deposit Funds</div>', unsafe_allow_html=True)

    d_acc = st.text_input("Account Number", placeholder="Your account ID", key="d_acc")
    d_pin = st.text_input("PIN", type="password", placeholder="••••", max_chars=4, key="d_pin")
    d_amt = st.number_input("Amount (₹)", min_value=1, value=None, placeholder="Enter amount", key="d_amt")

    if st.button("Deposit →", key="dep"):
        if not d_acc or not d_pin or d_amt is None:
            st.error("All fields are required.")
        else:
            data = load_data()
            user = find_user(data, d_acc, int(d_pin))
            if not user:
                st.error("Account not found or incorrect PIN.")
            else:
                user["balance"] += int(d_amt)
                save_data(data)
                st.success(f"₹{d_amt:,} deposited successfully!")
                st.markdown(f"""
                    <div class="balance-card">
                        <div class="balance-currency">Updated Balance</div>
                        <div class="balance-amount">₹{user['balance']:,}</div>
                        <div class="acc-badge">{user['name']}</div>
                    </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ════════════════════════════════════════════════════════
# TAB 3 — WITHDRAW
# ════════════════════════════════════════════════════════
with tabs[2]:
    st.markdown('<div class="card"><div class="card-label">03 — Withdraw Funds</div>', unsafe_allow_html=True)

    w_acc = st.text_input("Account Number", placeholder="Your account ID", key="w_acc")
    w_pin = st.text_input("PIN", type="password", placeholder="••••", max_chars=4, key="w_pin")
    w_amt = st.number_input("Amount (₹)", min_value=1, value=None, placeholder="Enter amount", key="w_amt")

    if st.button("Withdraw →", key="wd"):
        if not w_acc or not w_pin or w_amt is None:
            st.error("All fields are required.")
        else:
            data = load_data()
            user = find_user(data, w_acc, int(w_pin))
            if not user:
                st.error("Account not found or incorrect PIN.")
            elif int(w_amt) > user["balance"]:
                st.error(f"Insufficient balance. Available: ₹{user['balance']:,}")
            else:
                user["balance"] -= int(w_amt)
                save_data(data)
                st.success(f"₹{w_amt:,} withdrawn successfully!")
                st.markdown(f"""
                    <div class="balance-card">
                        <div class="balance-currency">Remaining Balance</div>
                        <div class="balance-amount">₹{user['balance']:,}</div>
                        <div class="acc-badge">{user['name']}</div>
                    </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ════════════════════════════════════════════════════════
# TAB 4 — VIEW USERS
# ════════════════════════════════════════════════════════
with tabs[3]:
    st.markdown('<div class="card"><div class="card-label">04 — All Accounts</div>', unsafe_allow_html=True)

    data = load_data()
    if not data:
        st.info("No accounts found. Create one first!")
    else:
        total_bal = sum(u["balance"] for u in data)
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Accounts", len(data))
        with col2:
            st.metric("Total Deposits", f"₹{total_bal:,}")

        st.markdown('<div class="vault-divider"></div>', unsafe_allow_html=True)

        for u in data:
            st.markdown(f"""
                <div class="user-row">
                    <div>
                        <div class="user-name">{u['name']}</div>
                        <div class="user-email">{u['email']} · Age {u['age']}</div>
                        <div class="acc-badge" style="margin:0.4rem 0 0;">{u['AccountNo.']}</div>
                    </div>
                    <div class="user-bal">₹{u['balance']:,}</div>
                </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)