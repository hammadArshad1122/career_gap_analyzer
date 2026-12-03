import streamlit as st
from database import init_db, save_profile, get_latest_profile

st.set_page_config(page_title="CareerCompass AI", page_icon="🧭", layout="wide")
st.markdown("""
<style>
.block-container{padding-top:2rem;max-width:1200px}
.hero{padding:1.6rem;border-radius:16px;background:linear-gradient(120deg,#102a43,#334e68);color:white}
.hero h1{color:white}.hero p{color:#d9eafd}
div[data-testid="stMetric"]{border:1px solid rgba(128,128,128,.25);padding:14px;border-radius:12px}
</style>
""", unsafe_allow_html=True)
init_db()

with st.sidebar:
    st.title("🧭 CareerCompass")
    st.caption("AI Career Gap Analyzer")
    page = st.radio("NAVIGATION", ["Dashboard", "Career Profile", "About"])
    st.divider()
    st.caption("Phase 2 · Profile & interface")

if page == "Dashboard":
    st.markdown('<div class="hero"><h1>Find your direction. Build your future.</h1><p>Discover the skills your target career needs and turn your goals into a practical learning plan.</p></div>', unsafe_allow_html=True)
    profile = get_latest_profile()
    if profile:
        st.subheader("Your career snapshot")
        a,b,c = st.columns(3)
        a.metric("Target career", profile["desired_career"])
        b.metric("Experience", profile["experience_level"])
        c.metric("Weekly learning", f'{profile["weekly_hours"]} hrs')
        st.markdown("#### Current skills")
        st.write(" · ".join(profile["skills"]) if profile["skills"] else "No skills added yet.")
        st.info("Your profile is saved. AI career analysis will be added in Phase 3.")
        if st.button("Edit career profile"):
            st.session_state["go_profile"] = True
            st.rerun()
    else:
        st.subheader("Get started")
        st.write("Create a career profile to personalize your future skill-gap analysis.")
        if st.button("Create my career profile", type="primary"):
            st.session_state["go_profile"] = True
            st.rerun()
    st.markdown("---")
    cols = st.columns(3)
    for col, title, body in zip(cols,
        ["01 · Profile","02 · Analyze","03 · Improve"],
        ["Record your target career, current skills, and study time.",
         "Compare your skills with typical career requirements.",
         "Follow a personalized roadmap and track your progress."]):
        with col:
            st.markdown(f"**{title}**")
            st.write(body)

elif page == "Career Profile":
    st.title("Your career profile")
    st.write("Tell us about your goals and current abilities. You can update this profile at any time.")
    old = get_latest_profile()
    skills_catalog = ["Python","Java","JavaScript","C++","SQL","HTML","CSS","Data Analysis","Machine Learning","Excel","Power BI","Communication","Problem Solving","Teamwork","Project Management","Git","React","Django","Flask","Cloud Computing"]
    if old:
        skills_catalog = sorted(set(skills_catalog + old["skills"]))
    with st.form("career_profile"):
        left,right = st.columns(2)
        with left:
            name = st.text_input("Name (optional)", value=old["name"] if old else "")
            career = st.text_input("Desired career / job title *", value=old["desired_career"] if old else "", placeholder="e.g. Data Scientist")
            education_opts = ["High school","Diploma","Bachelor's","Master's","PhD","Other"]
            education = st.selectbox("Current education", education_opts, index=education_opts.index(old["education"]) if old and old["education"] in education_opts else 2)
            exp_opts = ["Beginner","Intermediate","Advanced"]
            exp = st.selectbox("Experience level", exp_opts, index=exp_opts.index(old["experience_level"]) if old and old["experience_level"] in exp_opts else 0)
        with right:
            selected = st.multiselect("Your current skills", skills_catalog, default=[s for s in old["skills"] if s in skills_catalog] if old else [])
            custom = st.text_input("Other skills (comma-separated)", placeholder="e.g. Figma, Linux")
            interests = st.text_area("Career interests and goals", value=old["interests"] if old else "", height=110)
            style_opts = ["Videos","Reading","Hands-on projects","Courses","Mixed"]
            style = st.selectbox("Preferred learning style", style_opts, index=style_opts.index(old["learning_style"]) if old and old["learning_style"] in style_opts else 4)
        hours = st.slider("How many hours can you study each week?", 1, 40, int(old["weekly_hours"]) if old else 7)
        submitted = st.form_submit_button("Save career profile", type="primary", use_container_width=True)
    if submitted:
        if not career.strip():
            st.error("Please enter your desired career or job title.")
        else:
            extra = [x.strip() for x in custom.split(",") if x.strip()]
            data = {"name":name.strip(),"desired_career":career.strip(),"education":education,
                    "experience_level":exp,"skills":list(dict.fromkeys(selected+extra)),
                    "interests":interests.strip(),"weekly_hours":hours,"learning_style":style}
            save_profile(data)
            st.success("Your career profile has been saved successfully.")
            st.info("Next: Phase 3 adds Groq-powered career gap analysis.")

elif page == "About":
    st.title("About CareerCompass AI")
    st.write("A student-focused career planning app that helps compare current skills with typical skills associated with a target career.")
    st.progress(0.2, text="Phase 2 of 10 · Profile and interface")
    st.markdown("""
**Available now**
- Streamlit dashboard and navigation
- Career profile form and skill selection
- Education, experience, interests, and weekly study availability
- SQLite profile storage

**Planned next**
- Groq career gap analysis
- Personalized 30/60/90-day roadmap
- Learning resources and career chatbot
- Progress tracking, resume parsing, and PDF reports
""")
    st.caption("CareerCompass provides educational guidance, not an official employer assessment or a guarantee of employment.")
