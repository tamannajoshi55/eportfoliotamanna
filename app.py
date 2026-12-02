import streamlit as st
import json
from pathlib import Path

st.set_page_config(
    page_title="Tamanna Joshi | E-Portfolio",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_FILE = Path(__file__).with_name("portfolio_data.json")
RESUME_FILE = Path(__file__).with_name("Tamanna_Joshi_Resume.docx")

DEFAULT_DATA = {
    "name": "Tamanna Joshi",
    "headline": "PGDM Student | Finance & Business Management",
    "location": "New Delhi, India",
    "phone": "9560108297",
    "email": "Tammanajoshi997@gmail.com",
    "linkedin": "https://www.linkedin.com/in/tamanna-joshi-195076338/",
    "summary": (
        "Motivated and detail-oriented B.Com (Hons.) graduate from the University of Delhi, "
        "currently pursuing a PGDM at Fortune Institute of International Business (FIIB), "
        "New Delhi. Completed a Stenography course from YMCA, developing strong communication, "
        "documentation, and organizational skills. Eager to build a career in business management "
        "through continuous learning, analytical thinking, and teamwork."
    ),
    "education": [
        {"qualification": "PGDM", "institution": "Fortune Institute of International Business (FIIB), New Delhi", "year": "2026 – Present"},
        {"qualification": "Bachelor of Commerce (Hons.)", "institution": "University of Delhi (School of Open Learning)", "year": "2023 – 2025"},
        {"qualification": "12th Standard", "institution": "Government Co-Ed Sr. Secondary School, Preet Vihar", "year": "2022"},
        {"qualification": "10th Standard", "institution": "Rishabh Public School", "year": "2020"},
    ],
    "skills": [
        "Communication", "Documentation", "Organizational Skills", "Analytical Thinking",
        "Teamwork", "MS Office", "Business Management Fundamentals", "Problem Solving"
    ],
    "certifications": ["Stenography Course – YMCA"],
    "interests": ["Business Management", "Marketing", "Organizational Development"],
    "projects": []
}

def load_data():
    if DATA_FILE.exists():
        try:
            saved = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            merged = DEFAULT_DATA.copy()
            merged.update(saved)
            return merged
        except (json.JSONDecodeError, OSError):
            st.warning("The portfolio data file could not be read. Default details are being shown.")
    return DEFAULT_DATA.copy()

data = load_data()

st.markdown("""
<style>
    .block-container {max-width: 1100px; padding-top: 2rem; padding-bottom: 3rem;}
    .hero {
        padding: 2.2rem; border-radius: 18px;
        background: linear-gradient(120deg, #102a43, #243b53);
        color: white; margin-bottom: 1.3rem;
    }
    .hero h1 {color: white; font-size: 2.5rem; margin: 0;}
    .hero p {color: #e6edf5; margin: .45rem 0 0 0; font-size: 1.05rem;}
    .section-note {color: #64748b; font-size: .92rem;}
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 14px;
    }
</style>
""", unsafe_allow_html=True)

# Section navigation: each resume section opens separately.
sections = [
    "Overview", "Education", "Skills", "Certifications",
    "Areas of Interest", "Projects", "Contact"
]

with st.sidebar:
    st.title("Tamanna Joshi")
    st.caption("E-Portfolio")
    selected_section = st.radio("Explore my portfolio", sections, label_visibility="visible")
    st.divider()
    st.caption("Select a section to view it in its own block.")

st.markdown(
    f"""<div class="hero">
        <h1>{data['name']}</h1>
        <p>{data['headline']}</p>
        <p>📍 {data['location']} &nbsp; • &nbsp; ✉️ {data['email']}</p>
    </div>""",
    unsafe_allow_html=True
)

if selected_section == "Overview":
    st.header("Professional Summary")
    with st.container(border=True):
        st.write(data["summary"])
    st.subheader("At a glance")
    c1, c2, c3 = st.columns(3)
    c1.metric("Current programme", "PGDM")
    c2.metric("Graduation", "B.Com (Hons.)")
    c3.metric("Institute", "FIIB")

elif selected_section == "Education":
    st.header("Education")
    st.caption("Academic qualifications")
    for item in data["education"]:
        with st.container(border=True):
            left, right = st.columns([4, 1])
            with left:
                st.subheader(item["qualification"])
                st.write(item["institution"])
            with right:
                st.markdown(f"**{item['year']}**")

elif selected_section == "Skills":
    st.header("Key Skills")
    st.caption("Core skills listed in my resume")
    for start in range(0, len(data["skills"]), 2):
        cols = st.columns(2)
        for j, skill in enumerate(data["skills"][start:start+2]):
            with cols[j]:
                with st.container(border=True):
                    st.markdown(f"**{skill}**")

elif selected_section == "Certifications":
    st.header("Certifications")
    for cert in data["certifications"]:
        with st.container(border=True):
            st.markdown(f"🏅 **{cert}**")

elif selected_section == "Areas of Interest":
    st.header("Areas of Interest")
    for interest in data["interests"]:
        with st.container(border=True):
            st.write(interest)

elif selected_section == "Projects":
    st.header("Projects & Practical Exposure")
    st.caption("Project work can be listed here as part of the portfolio.")
    if data.get("projects"):
        for project in data["projects"]:
            with st.container(border=True):
                st.subheader(project.get("title", "Project"))
                if project.get("category"):
                    st.caption(project["category"])
                st.write(project.get("description", ""))
                if project.get("learning"):
                    st.markdown("**Key learning / outcome**")
                    st.write(project["learning"])
                if project.get("link"):
                    st.markdown(f"[View project]({project['link']})")
    else:
        with st.container(border=True):
            st.info("Project details will be added here when available.")

elif selected_section == "Contact":
    st.header("Contact")
    with st.container(border=True):
        st.write(f"**Email:** [{data['email']}](mailto:{data['email']})")
        st.write(f"**Phone:** {data['phone']}")
        st.write(f"**Location:** {data['location']}")
        st.write(f"**LinkedIn:** [Visit my LinkedIn profile]({data['linkedin']})")

    if RESUME_FILE.exists():
        st.download_button(
            "Download Resume",
            data=RESUME_FILE.read_bytes(),
            file_name="Tamanna_Joshi_Resume.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

st.markdown("---")
st.caption("© Tamanna Joshi | E-Portfolio")
