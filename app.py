import streamlit as st

st.set_page_config(
    page_title="Health & Wellness Info Finder",
    page_icon="🩺",
    layout="wide",
)

# Sample educational dataset (non-prescriptive reference examples)
GOAL_DATA = {
    "General Daily Nutrition / Micronutrient Support": {
        "summary": "Foundational vitamins or minerals sometimes considered when dietary intake or lab levels fall short.",
        "examples": [
            {
                "name": "Vitamin D3 (Cholecalciferol)",
                "category": "Vitamin / Supplement",
                "notes": "Commonly discussed for bone health and immune support, especially in low-sunlight regions. Excess intake can accumulate.",
            },
            {
                "name": "Magnesium (e.g., Glycinate or Citrate)",
                "category": "Mineral / Supplement",
                "notes": "Often explored for muscle function and general wellness; can cause GI upset and interact with certain medications.",
            },
        ],
    },
    "Everyday Energy & Recovery Support": {
        "summary": "Lifestyle habits come first; specific nutrients are usually only targeted if a deficiency or need is identified.",
        "examples": [
            {
                "name": "Vitamin B12 / B-Complex",
                "category": "Vitamin / Supplement",
                "notes": "Supports normal energy metabolism and red blood cell formation; testing is helpful before supplementing long-term.",
            },
            {
                "name": "Iron",
                "category": "Mineral / Supplement",
                "notes": "Only appropriate when iron deficiency is confirmed or advised by a clinician—too much iron can be harmful.",
            },
        ],
    },
}

ILLNESS_DATA = {
    "Mild Seasonal Cold / Nasal Congestion": {
        "summary": "Most viral colds resolve on their own with rest and fluids; over-the-counter (OTC) options target specific symptoms.",
        "examples": [
            {
                "name": "Saline Nasal Spray or Rinse",
                "category": "Non-Medicated / OTC",
                "notes": "Helps flush mucus and moisturize nasal passages with minimal drug-interaction risk (always use distilled/sterile water for rinses).",
            },
            {
                "name": "Decongestants or Pain Relievers (e.g., Acetaminophen / Ibuprofen)",
                "category": "OTC Medication",
                "notes": "Target specific symptoms like sinus pressure, fever, or body aches. Check active ingredients so you don't double-dose.",
            },
        ],
    },
    "Mild Headache or Muscle Ache": {
        "summary": "Hydration, sleep, and stress management matter; OTC pain relievers are short-term options if safe for you.",
        "examples": [
            {
                "name": "Acetaminophen or NSAIDs (e.g., Ibuprofen)",
                "category": "OTC Medication",
                "notes": "Choice depends on medical history, stomach/kidney/liver considerations, and other meds you take.",
            },
        ],
    },
    "Mild Heartburn / Acid Indigestion": {
        "summary": "Trigger foods, meal timing, and posture play a big role alongside short-term OTC options.",
        "examples": [
            {
                "name": "Antacids (Calcium Carbonate / Magnesium Hydroxide)",
                "category": "OTC Medication",
                "notes": "Provide fast, short-term relief; can affect how other drugs are absorbed if taken at the same time.",
            },
        ],
    },
}

WHERE_AND_HOW_TO_GET_RECS = [
    {
        "place": "Community Pharmacist (In-Person or Phone Consultation)",
        "how": "Walk up to the pharmacy counter or ask for a quick consultation. Share any current medications, supplements, allergies, and your exact goal or symptoms.",
        "best_for": "Fast guidance on OTC medications, vitamins, side effects, and drug/supplement interactions.",
    },
    {
        "place": "Family Doctor, Walk-In Clinic, or Telehealth Provider",
        "how": "Book an appointment or virtual visit, especially if symptoms last more than a few days, worsen, or you want prescription options or bloodwork.",
        "best_for": "Diagnosing an illness, ordering lab tests, and getting prescription treatments.",
    },
    {
        "place": "Healthline / Local Health Authority (e.g., 811 in many provinces)",
        "how": "Call your regional health advice line or check official public health / national health guidance portals for symptom triage.",
        "best_for": "Deciding whether self-care, a pharmacist, a clinic, or urgent care is the right next step.",
    },
    {
        "place": "Urgent Care or Emergency Department",
        "how": "Go immediately or call emergency services if there are severe or red-flag symptoms (such as trouble breathing, chest pain, high persistent fever, severe allergic reaction, or confusion).",
        "best_for": "Acute or potentially serious medical situations.",
    },
]

st.title("🩺 Medication, Drug & Vitamin Info Finder")
st.caption(
    "Educational prototype built with Streamlit. This tool does **not** diagnose conditions or prescribe treatments."
)

st.warning(
    "**Important Safety Notice:** This app provides general educational examples only—not medical advice. "
    "Always verify dosing, suitability, and interactions with a licensed pharmacist or healthcare provider."
)

mode = st.radio(
    "What are you looking into?",
    ["Achieve a Goal", "Manage a Common Illness / Symptom"],
    horizontal=True,
)

st.divider()

if mode == "Achieve a Goal":
    selected_goal = st.selectbox("Select a goal", list(GOAL_DATA.keys()))
    info = GOAL_DATA[selected_goal]
    st.subheader(selected_goal)
    st.write(info["summary"])

    for item in info["examples"]:
        with st.expander(f"{item['name']} — *{item['category']}*", expanded=True):
            st.write(item["notes"])
else:
    selected_illness = st.selectbox("Select a symptom or illness", list(ILLNESS_DATA.keys()))
    info = ILLNESS_DATA[selected_illness]
    st.subheader(selected_illness)
    st.write(info["summary"])

    for item in info["examples"]:
        with st.expander(f"{item['name']} — *{item['category']}*", expanded=True):
            st.write(item["notes"])

st.divider()
st.header("Where & How to Get Real Recommendations")
st.write(
    "Use the guide below to find qualified people and services that can give you safe, personalized advice:"
)

for source in WHERE_AND_HOW_TO_GET_RECS:
    with st.container(border=True):
        st.markdown(f"### {source['place']}")
        st.markdown(f"**How to get help:** {source['how']}")
        st.markdown(f"**Best for:** {source['best_for']}")

st.divider()
st.subheader("Quick Checklist Before You Ask a Pharmacist or Doctor")
st.markdown(
    """
- **List everything you already take:** Prescription drugs, OTC meds, vitamins, minerals, and herbal teas/supplements.
- **Note timing & severity:** When did it start, how strong is it, and has anything changed?
- **Mention allergies & health conditions:** Include past reactions and any ongoing conditions.
"""
)
