import streamlit as st
import json
from pathlib import Path

# ---------------------------------------------------------
# Tamanna Joshi | Editable Streamlit E-Portfolio
# Add/edit projects from the sidebar. Changes are saved in
# portfolio_data.json in the same folder as this app.
# ---------------------------------------------------------

st.set_page_config(
    page_title="Tamanna Joshi | E-Portfolio",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_FILE = Path(__file__).with_name("portfolio_data.json")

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
            # Keep new default fields available if the data file is older.
            merged = DEFAULT_DATA.copy()
            merged.update(saved)
            return merged
        except (json.JSONDecodeError, OSError):
            st.warning("Could not read portfolio_data.json. Showing the default profile.")
    return DEFAULT_DATA.copy()

def save_data(data):
    DATA_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

data = load_data()

st.markdown("""
<style>
    .block-container {padding-top: 2rem; padding-bottom: 3rem; max-width: 1150px;}
    .hero {padding: 2rem; border-radius: 18px; background: linear-gradient(120deg,#102a43,#243b53); color: white;}
    .hero h1 {color: white; margin-bottom: .2rem;}
    .hero p {color: #e6edf5; font-size: 1.05rem;}
    .small-muted {color: #64748b; font-size: .9rem;}
    div[data-testid="stMetric"] {background: #f4f7fb; padding: 14px; border-radius: 12px;}
</style>
""", unsafe_allow_html=True)

# Sidebar editor
with st.sidebar:
    st.title("Portfolio editor")
    st.caption("Edit your profile and manage projects here.")

    with st.expander("Edit profile", expanded=False):
        data["name"] = st.text_input("Name", data["name"])
        data["headline"] = st.text_input("Headline", data["headline"])
        data["location"] = st.text_input("Location", data["location"])
        data["phone"] = st.text_input("Phone", data["phone"])
        data["email"] = st.text_input("Email", data["email"])
        data["linkedin"] = st.text_input("LinkedIn URL", data["linkedin"])
        data["summary"] = st.text_area("Professional summary", data["summary"], height=150)
        if st.button("Save profile", use_container_width=True):
            save_data(data)
            st.success("Profile saved.")

    with st.expander("Add a project", expanded=True):
        with st.form("add_project_form", clear_on_submit=True):
            new_title = st.text_input("Project title")
            new_category = st.text_input("Category (e.g. Finance, Marketing)")
            new_description = st.text_area("What did you work on?")
            new_learning = st.text_area("Key learning / outcome")
            new_link = st.text_input("Project link (optional)")
            add_project = st.form_submit_button("Add project", use_container_width=True)
        if add_project:
            if new_title.strip():
                data["projects"].append({
                    "title": new_title.strip(),
                    "category": new_category.strip(),
                    "description": new_description.strip(),
                    "learning": new_learning.strip(),
                    "link": new_link.strip()
                })
                save_data(data)
                st.success("Project added.")
                st.rerun()
            else:
                st.error("Please enter a project title.")

    with st.expander("Edit or delete projects", expanded=False):
        if data["projects"]:
            project_names = [p.get("title", f"Project {i+1}") for i, p in enumerate(data["projects"])]
            selected_name = st.selectbox("Choose a project", project_names)
            selected_index = project_names.index(selected_name)
            selected_project = data["projects"][selected_index]
            with st.form("edit_project_form"):
                edit_title = st.text_input("Title", selected_project.get("title", ""))
                edit_category = st.text_input("Category", selected_project.get("category", ""))
                edit_description = st.text_area("Description", selected_project.get("description", ""))
                edit_learning = st.text_area("Key learning / outcome", selected_project.get("learning", ""))
                edit_link = st.text_input("Project link", selected_project.get("link", ""))
                save_project = st.form_submit_button("Save changes", use_container_width=True)
            if save_project:
                data["projects"][selected_index] = {
                    "title": edit_title, "category": edit_category,
                    "description": edit_description, "learning": edit_learning, "link": edit_link
                }
                save_data(data)
                st.success("Project updated.")
                st.rerun()
            if st.button("Delete selected project", type="secondary", use_container_width=True):
                data["projects"].pop(selected_index)
                save_data(data)
                st.rerun()
        else:
            st.info("No projects added yet. Use the Add a project section.")

    with st.expander("Edit skills and other details", expanded=False):
        skills_text = st.text_area("Skills (one per line)", "\n".join(data["skills"]))
        cert_text = st.text_area("Certifications (one per line)", "\n".join(data["certifications"]))
        interests_text = st.text_area("Areas of interest (one per line)", "\n".join(data["interests"]))
        if st.button("Save skills and details", use_container_width=True):
            data["skills"] = [x.strip() for x in skills_text.splitlines() if x.strip()]
            data["certifications"] = [x.strip() for x in cert_text.splitlines() if x.strip()]
            data["interests"] = [x.strip() for x in interests_text.splitlines() if x.strip()]
            save_data(data)
            st.success("Details saved.")

# Main page
st.markdown(
    f"""<div class="hero">
    <h1>{data['name']}</h1>
    <p>{data['headline']}</p>
    <p>📍 {data['location']} &nbsp; | &nbsp; ✉️ {data['email']} &nbsp; | &nbsp; ☎️ {data['phone']}</p>
    </div>""",
    unsafe_allow_html=True
)

col1, col2 = st.columns([1, 1])
with col1:
    st.markdown("### About me")
    st.write(data["summary"])
with col2:
    st.markdown("### Connect")
    st.write(f"**Email:** [{data['email']}](mailto:{data['email']})")
    st.write(f"**LinkedIn:** [View LinkedIn profile]({data['linkedin']})")

st.divider()
st.markdown("## Education")
for item in data["education"]:
    with st.container(border=True):
        left, right = st.columns([3, 1])
        left.markdown(f"**{item['qualification']}**")
        left.write(item["institution"])
        right.markdown(f"<div style='text-align:right'>{item['year']}</div>", unsafe_allow_html=True)

st.markdown("## Skills")
if data["skills"]:
    st.write("  •  ".join(data["skills"]))
else:
    st.caption("Add skills from the sidebar.")

st.markdown("## Certifications")
for cert in data["certifications"]:
    st.write(f"🏅 {cert}")

st.markdown("## Areas of interest")
st.write("  •  ".join(data["interests"]) if data["interests"] else "Add interests from the sidebar.")

st.divider()
st.markdown("## Projects")
st.caption("Your projects will appear here. Add or update them anytime using the sidebar.")
if data["projects"]:
    cols = st.columns(2)
    for i, project in enumerate(data["projects"]):
        with cols[i % 2]:
            with st.container(border=True):
                st.markdown(f"### {project.get('title', 'Untitled project')}")
                if project.get("category"):
                    st.caption(project["category"])
                if project.get("description"):
                    st.write(project["description"])
                if project.get("learning"):
                    st.markdown("**Key learning / outcome**")
                    st.write(project["learning"])
                if project.get("link"):
                    st.markdown(f"[Open project]({project['link']})")
else:
    st.info("No projects added yet. Use the sidebar to add your first project.")

st.divider()
st.markdown("### Resume")
st.caption("Place your resume PDF in this folder and name it `Tamanna_Joshi_Resume.pdf` to show a download link here.")
resume_path = Path(__file__).with_name("Tamanna_Joshi_Resume.pdf")
if resume_path.exists():
    st.download_button(
        "Download my resume",
        data=resume_path.read_bytes(),
        file_name="Tamanna_Joshi_Resume.pdf",
        mime="application/pdf"
    )

st.markdown("---")
st.markdown("<p class='small-muted' style='text-align:center'>© Tamanna Joshi | E-Portfolio</p>", unsafe_allow_html=True)
