import string
import streamlit as st

# ---------- Page configuration ----------
st.set_page_config(
    page_title="Password Strength Checker",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ---------- Modern interface styling ----------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #101411;
    color: #edf3ed;
}

.block-container {
    max-width: 1120px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #171d19, #242e27);
    padding: 2.3rem 2.5rem;
    border-radius: 22px;
    color: #f5fff5;
    margin-bottom: 1.6rem;
    border: 1px solid #35443a;
}

.hero-kicker {
    color: #a7d77a;
    text-transform: uppercase;
    letter-spacing: 2px;
    font-size: 0.72rem;
    font-weight: 700;
    margin-bottom: 0.8rem;
}

.hero h1 {
    color: #f5fff5;
    font-size: clamp(2rem, 4vw, 3rem);
    line-height: 1.1;
    margin: 0;
    font-weight: 800;
}

.hero p {
    color: #c0cec2;
    font-size: 1rem;
    margin: 0.8rem 0 0;
}

.panel {
    background: #1b231e;
    border: 1px solid #344238;
    border-radius: 18px;
    padding: 1.45rem;
    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.18);
    height: 100%;
}

.panel-title {
    font-size: 1.05rem;
    font-weight: 700;
    color: #f0f6f0;
    margin-bottom: 0.35rem;
}

.muted {
    color: #a6b4a9;
    font-size: 0.88rem;
}

.result-score {
    font-size: 3rem;
    font-weight: 800;
    letter-spacing: -2px;
    color: #f0f6f0;
    line-height: 1.1;
}

.result-label {
    display: inline-block;
    margin-top: 0.65rem;
    padding: 0.35rem 0.75rem;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 700;
}

.stTextInput label {
    font-weight: 600 !important;
    color: #e4eee5 !important;
}

div[data-testid="stTextInput"] input {
    background: #111813;
    color: #f0f6f0;
    border-radius: 11px;
    border: 1px solid #46564a;
    min-height: 3rem;
}

div[data-testid="stTextInput"] input::placeholder {
    color: #829286;
}

div.stButton > button {
    background: #a3e635;
    color: #17210e;
    border: 0;
    border-radius: 11px;
    min-height: 3rem;
    font-weight: 800;
    width: 100%;
    transition: 0.2s ease;
}

div.stButton > button:hover {
    background: #bef264;
    color: #17210e;
    border: 0;
}

.check-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.72rem 0;
    border-bottom: 1px solid #303d33;
    gap: 1rem;
}

.check-row:last-child {
    border-bottom: 0;
}

.check-name {
    color: #d8e4da;
    font-size: 0.9rem;
}

.check-state {
    font-size: 0.78rem;
    font-weight: 700;
}

.tip {
    background: #222e24;
    border: 1px solid #3d523e;
    border-radius: 12px;
    padding: 0.85rem 1rem;
    color: #c8e5b0;
    font-size: 0.86rem;
}

div[data-testid="stProgress"] > div {
    background-color: #354238;
}

div[data-testid="stProgress"] > div > div {
    background-color: #a3e635;
}

.stAlert {
    border-radius: 12px;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ---------- Password checking logic ----------

def password_check(password):
    points = 0

    if len(password) >= 8:
        points += 20

    if (any(char.islower() for char in password)
            and any(char.isupper() for char in password)):
        points += 20

    if any(char.isdigit() for char in password):
        points += 10

    if any(char in string.punctuation for char in password):
        points += 20

    if not any(char.isspace() for char in password):
        points += 10

    if all(password.count(char) <= 3 for char in password):
        points += 20

    return points


def password_strength(password, points):
    if len(password) < 8 or points < 40:
        return "Weak"
    elif points < 80:
        return "Moderate"
    else:
        return "Strong"


def password_suggestions(password):
    suggestions = []

    if len(password) < 8:
        suggestions.append("Use at least 8 characters.")

    if not (any(char.islower() for char in password)
            and any(char.isupper() for char in password)):
        suggestions.append(
            "Include uppercase and lowercase letters."
        )

    if not any(char.isdigit() for char in password):
        suggestions.append("Include at least one digit.")

    if not any(char in string.punctuation for char in password):
        suggestions.append("Include a special character.")

    if any(char.isspace() for char in password):
        suggestions.append("Avoid spaces.")

    if not all(password.count(char) <= 3 for char in password):
        suggestions.append("Avoid excessive character repetition.")

    return suggestions


def criteria_status(password):
    return [
        ("At least 8 characters", len(password) >= 8),

        ("Uppercase and lowercase letters",
         any(c.islower() for c in password)
         and any(c.isupper() for c in password)),

        ("At least one number",
         any(c.isdigit() for c in password)),

        ("At least one special character",
         any(c in string.punctuation for c in password)),

        ("No spaces",
         not any(c.isspace() for c in password)),

        ("No character repeated more than 3 times",
         all(password.count(c) <= 3 for c in password))
    ]


# ---------- Reset function ----------

def reset_password():
    st.session_state.password_input = ""


# ---------- App layout ----------

st.markdown("""
<div class="hero">
    <div class="hero-kicker">PASSWORD SECURITY</div>
    <h1>Password Strength<br>Checker</h1>
    <p>Check password strength and identify potential security weaknesses.</p>
</div>
""", unsafe_allow_html=True)


left, right = st.columns([1.05, 0.95], gap="large")


# ---------- Password input section ----------

with left:

    st.markdown(
        '<div class="panel">',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="panel-title">Password Checker</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="muted">Enter a password to check its strength and security requirements.</div>',
        unsafe_allow_html=True
    )

    password = st.text_input(
        "Password",
        type="password",
        placeholder="Enter password",
        label_visibility="collapsed",
        key="password_input"
    )

    check_col, reset_col = st.columns(2)

    with check_col:
        check_clicked = st.button(
            "Check Password",
            use_container_width=True
        )

    with reset_col:
        st.button(
            "Reset",
            use_container_width=True,
            on_click=reset_password
        )

    st.markdown('</div>', unsafe_allow_html=True)


# ---------- Results section ----------

with right:

    if check_clicked:

        if not password:
            st.warning("Please enter a password first.")

        else:
            points = password_check(password)
            strength = password_strength(password, points)
            suggestions = password_suggestions(password)

            color_map = {
                "Weak": ("#3a2022", "#ff8b8b"),
                "Moderate": ("#3a3020", "#ffd27a"),
                "Strong": ("#243622", "#b8ef83")
            }

            bg, fg = color_map[strength]

            st.markdown(
                '<div class="panel">',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="panel-title">Password Strength</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="result-score">{points}'
                f'<span style="font-size:1.2rem;color:#8a95a8;">/100</span></div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<span class="result-label" '
                f'style="background:{bg};color:{fg};">'
                f'{strength}</span>',
                unsafe_allow_html=True
            )

            st.progress(points / 100)

            st.markdown(
                f'<div class="muted">{points}% of the available '
                f'checks passed.</div>',
                unsafe_allow_html=True
            )

            st.markdown('</div>', unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Password Analysis</div>
            <div class="muted">
                Your password strength results will be displayed here.
            </div>
            <div style="height:22px"></div>
            <div style="font-size:3rem;font-weight:800;color:#d7deea;">
                —<span style="font-size:1.2rem;">/100</span>
            </div>
            <div style="height:10px;background:#354238;border-radius:20px;"></div>
            <div style="height:22px"></div>
            <div class="muted">Ready to check password</div>
        </div>
        """, unsafe_allow_html=True)


# ---------- Checklist and suggestions ----------

if check_clicked and password:

    st.markdown(
        "<div style='height:12px'></div>",
        unsafe_allow_html=True
    )

    lower_col, upper_col = st.columns([1, 1], gap="large")

    with lower_col:

        st.markdown(
            '<div class="panel">',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="panel-title">Security Requirements</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="muted">Review the requirements your password meets.</div>',
            unsafe_allow_html=True
        )

        for label, passed in criteria_status(password):

            symbol = "✓" if passed else "✕"
            color = "#b8ef83" if passed else "#ff8b8b"

            st.markdown(
                f'<div class="check-row">'
                f'<span class="check-name">{label}</span>'
                f'<span class="check-state" style="color:{color};">'
                f'{symbol} {"Passed" if passed else "Missing"}'
                f'</span></div>',
                unsafe_allow_html=True
            )

        st.markdown('</div>', unsafe_allow_html=True)

    with upper_col:

        st.markdown(
            '<div class="panel">',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="panel-title">Security Recommendations</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="muted">Recommended changes to improve password strength.</div>',
            unsafe_allow_html=True
        )

        if suggestions:

            for suggestion in suggestions:
                st.markdown(f"- {suggestion}")

        else:
            st.success(
                "Your password meets all the listed requirements."
            )

        st.markdown('</div>', unsafe_allow_html=True)


# ---------- Footer ----------

st.markdown("""
<div style="text-align:center;color:#929bad;
font-size:0.78rem;padding-top:2rem;">
    Built with Python and Streamlit · Password Strength Checker
</div>
""", unsafe_allow_html=True)