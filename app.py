import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Yifan Cheng | Interactive Resume", page_icon="📄", layout="wide")

# ----------------------------
# Data
# ----------------------------
PROFILE = {
    "name": "Yifan (Vivian) Cheng",
    "title": "Data-driven Analytics Professional | MMA Candidate",
    "phone": "(+1) 647-534-9365",
    "email": "yifan.cheng@rotman.utoronto.ca",
    "linkedin": "https://www.linkedin.com/in/yifan-cheng-634b19222/",
    "location": "Toronto, Ontario, Canada",
    "summary": (
        "Data-driven analytics professional with 9 years of overseas study and work experience. "
        "Skilled in data cleaning, statistical analysis, and visualization, with proven ability "
        "to translate business needs into analytical solutions and actionable insights."
    )
}

education_df = pd.DataFrame([
    ["Rotman School of Management, University of Toronto", "Master of Management Analytics", "Candidate", "2026"],
    ["University of Toronto", "B.Sc. in Statistics & Economics (Double Major)", "Completed", "2022"],
], columns=["School", "Program", "Status", "Year"])

experience_df = pd.DataFrame([
    ["Berkshire Hathaway", "Client Data Analyst, Reinsurance Division", "Nov 2022 - Dec 2024",
     "Analyzed premiums, validated raw reinsurer data, and built monthly/quarterly reports using Excel and Power BI."],
    ["Freshfind", "Product Development Intern", "Sep 2022 - Nov 2022",
     "Conducted market research, partner outreach, and marketing analysis that supported 1.343M TikTok views."],
    ["KPMG", "Audit Intern", "Jul 2021 - Sep 2021",
     "Supported IPO audits, verified financial data, drafted workpapers, and coordinated with finance teams."],
    ["BesTV", "Audit Intern", "Jul 2020 - Sep 2020",
     "Managed Weibo operations, analyzed click-through rates, and provided content optimization insights."],
], columns=["Company", "Role", "Period", "Highlights"])

skills_df = pd.DataFrame([
    ["Python", 7, "Programming"],
    ["SQL", 9, "Programming"],
    ["R", 8, "Programming"],
    ["Excel", 9, "Analytics Tools"],
    ["Power BI", 8, "Analytics Tools"],
    ["Tableau", 8, "Analytics Tools"],
    ["Statistical Modeling", 9, "Analytics"],
    ["Machine Learning", 7, "Analytics"],
    ["Data Visualization", 9, "Analytics"],
], columns=["Skill", "Proficiency", "Category"])

project_df = pd.DataFrame([
    [
        "Strategy Analysis of MINGAR's New Product Lines and Device Performances",
        ">19K customer profiles analyzed using R, ANOVA, linear/logistic regression, and GLMM Poisson models",
        "Identified lower-income, non-middle-aged customers as 3x more likely to purchase affordable product lines"
    ]
], columns=["Project", "Methods", "Result"])

# ----------------------------
# Sidebar widgets (4 widgets)
# ----------------------------
st.sidebar.title("Customize This Resume")
section = st.sidebar.selectbox(
    "Choose a section",
    ["Overview", "Education", "Experience", "Skills", "Projects"]
)

min_proficiency = st.sidebar.slider(
    "Minimum skill proficiency to display",
    min_value=1,
    max_value=10,
    value=7
)

selected_categories = st.sidebar.multiselect(
    "Filter skill categories",
    options=skills_df["Category"].unique().tolist(),
    default=skills_df["Category"].unique().tolist()
)

show_full_experience = st.sidebar.checkbox("Show all work experience", value=True)

# ----------------------------
# Header
# ----------------------------
st.title(PROFILE["name"])
st.subheader(PROFILE["title"])

col1, col2 = st.columns([2, 1])
with col1:
    st.write(PROFILE["summary"])
with col2:
    st.markdown(f"**Location:** {PROFILE['location']}")
    st.markdown(f"**Phone:** {PROFILE['phone']}")
    st.markdown(f"**Email:** {PROFILE['email']}")
    st.markdown(f"**LinkedIn:** [Profile]({PROFILE['linkedin']})")

st.markdown("---")

# ----------------------------
# Content sections
# ----------------------------
if section == "Overview":
    st.header("Professional Snapshot")
    st.write(PROFILE["summary"])

    st.subheader("Top Strengths")
    st.markdown("- Data cleaning and validation")
    st.markdown("- Statistical analysis and business insights")
    st.markdown("- Dashboarding and visualization")
    st.markdown("- Translating business needs into analytical solutions")

    st.subheader("Quick Skills Table")
    quick_skills = skills_df[
        (skills_df["Proficiency"] >= min_proficiency) &
        (skills_df["Category"].isin(selected_categories))
    ]
    st.dataframe(quick_skills, use_container_width=True)

elif section == "Education":
    st.header("Education")
    st.table(education_df)

elif section == "Experience":
    st.header("Professional Experience")
    display_exp = experience_df if show_full_experience else experience_df.head(2)
    st.dataframe(display_exp, use_container_width=True)

    for _, row in display_exp.iterrows():
        with st.expander(f"{row['Role']} | {row['Company']}"):
            st.write(f"**Period:** {row['Period']}")
            st.write(row["Highlights"])

elif section == "Skills":
    st.header("Technical Skills")
    filtered_skills = skills_df[
        (skills_df["Proficiency"] >= min_proficiency) &
        (skills_df["Category"].isin(selected_categories))
    ]

    st.dataframe(filtered_skills, use_container_width=True)

    st.subheader("Skill Proficiency Chart")
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(filtered_skills["Skill"], filtered_skills["Proficiency"])
    ax.set_xlabel("Skill")
    ax.set_ylabel("Proficiency")
    ax.set_title("Skill Proficiency Overview")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    st.pyplot(fig)

elif section == "Projects":
    st.header("Technical Project")
    st.table(project_df)
    st.success("Key finding: the most responsive customer segment was 3x more likely to purchase affordable product lines.")

st.markdown("---")
st.caption("Built with Streamlit as an interactive personalized resume.")
