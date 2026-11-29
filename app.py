import streamlit as st

st.set_page_config(
    page_title="Custom Goal & Illness Info Finder",
    page_icon="🩺",
    layout="wide",
)

KNOWLEDGE_BASE = [
    {
        "title": "Vitamin D & Daily Nutrition Support",
        "kind": "Goal / Wellness",
        "keywords": ["vitamin d", "sun", "bone", "bones", "immunity", "immune", "nutrition", "deficiency", "daily vitamin"],
        "overview": "Often explored when sun exposure, diet, or blood levels are low. Testing or clinician guidance helps avoid taking more than needed.",
        "options": [
            {
                "name": "Vitamin D3 (Cholecalciferol)",
                "type": "Vitamin / Supplement",
                "notes": "Supports calcium absorption and bone health. Fat-soluble, so high doses can build up over time.",
            },
            {
                "name": "Balanced Diet / Multivitamin",
                "type": "Food & Supplement",
                "notes": "Food sources (like fatty fish or fortified foods) and targeted testing are usually better starting points than guessing high doses.",
            },
        ],
    },
    {
        "title": "Sleep & Evening Wind-Down Support",
        "kind": "Goal / Wellness",
        "keywords": ["sleep", "insomnia", "rest", "tired", "wake", "night", "relax", "calm"],
        "overview": "Consistent sleep timing, light exposure, and wind-down habits do the heavy lifting; supplements are secondary and not right for everyone.",
        "options": [
            {
                "name": "Magnesium (e.g., Glycinate)",
                "type": "Mineral / Supplement",
                "notes": "Sometimes used to support relaxation and muscle comfort. Can cause digestive upset and interact with certain medications.",
            },
            {
                "name": "Melatonin",
                "type": "Hormone Supplement",
                "notes": "Best suited for circadian timing shifts (like jet lag) rather than chronic sleep trouble; ask a pharmacist or doctor before regular use.",
            },
        ],
    },
    {
        "title": "Colds, Congestion & Sinus Pressure",
        "kind": "Illness / Symptom",
        "keywords": ["cold", "congestion", "stuffy", "runny nose", "sinus", "sneeze", "cough", "sore throat", "sick"],
        "overview": "Most common colds are viral and clear up on their own with fluids and rest. Over-the-counter (OTC) options target specific symptoms.",
        "options": [
            {
                "name": "Saline Nasal Spray or Rinse",
                "type": "Non-Medicated / OTC",
                "notes": "Helps clear mucus and moisten nasal passages with low interaction risk. Always use sterile or distilled water for sinus rinses.",
            },
            {
                "name": "Targeted OTC Symptom Relief (e.g., Acetaminophen / Ibuprofen / Decongestants)",
                "type": "OTC Medication",
                "notes": "Used for short-term fever, aches, or congestion. Check active ingredients on multi-symptom products to avoid accidental double-dosing.",
            },
        ],
    },
    {
        "title": "Headaches & Everyday Body Aches",
        "kind": "Illness / Symptom",
        "keywords": ["headache", "migraine", "ache", "aches", "pain", "muscle", "sore", "back", "cramp", "cramps"],
        "overview": "Dehydration, eye strain, lack of sleep, and stress frequently trigger mild aches. OTC pain relievers are short-term options when safe for you.",
        "options": [
            {
                "name": "Acetaminophen or NSAIDs (e.g., Ibuprofen)",
                "type": "OTC Medication",
                "notes": "Which option fits best depends on your medical history, stomach/kidney/liver health, and other medications you take.",
            },
        ],
    },
    {
        "title": "Heartburn & Acid Indigestion",
        "kind": "Illness / Symptom",
        "keywords": ["heartburn", "reflux", "gerd", "acid", "indigestion", "stomach", "burning", "nausea", "bloating"],
        "overview": "Meal size, trigger foods, caffeine, and lying down right after eating play major roles alongside short-term relief options.",
        "options": [
            {
                "name": "Antacids (Calcium Carbonate / Magnesium Hydroxide)",
                "type": "OTC Medication",
                "notes": "Act quickly for occasional acid symptoms, but can interfere with how other medications or supplements are absorbed if taken together.",
            },
        ],
    },
    {
        "title": "Allergies & Itchy Eyes / Skin",
        "kind": "Illness / Symptom",
        "keywords": ["allergy", "allergies", "hay fever", "pollen", "itchy", "hives", "rash", "watery eyes"],
        "overview": "Avoiding triggers helps reduce flare-ups; pharmacists can also assess mild seasonal allergies and skin rashes.",
        "options": [
            {
                "name": "Oral or Intranasal Antihistamines",
                "type": "OTC / Pharmacy Option",
                "notes": "Non-drowsy options are often preferred during the day; check with a pharmacist if you take other meds or have underlying conditions.",
            },
        ],
    },
]

WHERE_AND_HOW_TO_GET_RECS = [
    {
        "place": "Local Community Pharmacist (Walk-In or Counter Consultation)",
        "how": "Go to a nearby pharmacy counter or book an assessment. Bring a list of everything you take (prescriptions, OTC meds, vitamins, herbal teas) and share your symptoms or goal.",
        "best_for": "Quick advice on OTC drugs, vitamins, side effects, interactions, and pharmacist-assessable minor ailments (such as mild allergies, headaches, rashes, or heartburn in B.C.).",
    },
    {
        "place": "HealthLink BC (8-1-1) or Regional Health Advice Line",
        "how": "Call 8-1-1 (or 7-1-1 for deaf/hard of hearing) to speak with a health service navigator or nurse, or check official provincial/public health guidance.",
        "best_for": "Figuring out whether self-care, a pharmacist, a clinic, or urgent care is the safest next step.",
    },
    {
        "place": "Family Doctor, Walk-In Clinic, or Telehealth Clinician",
        "how": "Schedule an in-person or virtual appointment, especially if symptoms are persistent, recurring, or you want lab work or prescription medication.",
        "best_for": "Diagnosis, blood tests/deficiency checks, and prescription treatments.",
    },
    {
        "place": "Urgent Care or Emergency Services (9-1-1)",
        "how": "Seek immediate care if symptoms are severe or alarming—such as trouble breathing, chest pain, severe allergic reactions, confusion, or high/worsening fever.",
        "best_for": "Urgent or potentially serious medical issues.",
    },
]


def find_matches(query: str) -> list[dict]:
    cleaned = query.strip().lower()
    if not cleaned:
        return []

    scored = []
    for entry in KNOWLEDGE_BASE:
        score = 0
        if cleaned in entry["title"].lower():
            score += 5
        for kw in entry["keywords"]:
            if kw in cleaned:
                score += 3
        for word in cleaned.split():
            if len(word) >= 3 and any(word in kw for kw in entry["keywords"]):
                score += 1
        if score > 0:
            scored.append((score, entry))

    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [entry for _, entry in scored]


st.title("🩺 Custom Goal & Sickness Info Finder")
st.caption(
    "Type a health goal, vitamin/supplement topic, or illness/symptom to see educational reference examples and where to get real recommendations."
)

st.warning(
    "**Educational Disclaimer:** This app shares general information only—not medical advice or a diagnosis. "
    "Always confirm medications, drugs, or vitamins with a licensed pharmacist or healthcare provider."
)

with st.form(key="custom_query_form"):
    user_input = st.text_input(
        "What is your goal or sickness?",
        placeholder="Example: trouble sleeping, stuffy nose, low vitamin d, or mild headache",
    )
    submitted = st.form_submit_button("Find Information")

if submitted or user_input.strip():
    matches = find_matches(user_input)
    st.divider()
    st.subheader(f'Results for: "{user_input.strip()}"')

    if matches:
        for match in matches:
            st.markdown(f"### {match['title']}  `{match['kind']}`")
            st.write(match["overview"])
            for opt in match["options"]:
                with st.expander(f"{opt['name']} — {opt['type']}", expanded=True):
                    st.write(opt["notes"])
    else:
        st.info(
            "No exact keyword match in this starter sample dataset yet. "
            "Try broader terms like **sleep**, **cold**, **congestion**, **headache**, **heartburn**, **allergy**, or **vitamin d**, "
            "or use the **Where & How to Get Real Recommendations** guide below."
        )

st.divider()
st.header("Where & How to Get Real Recommendations")
st.write("Use these options to get accurate, personalized advice on medications, drugs, or vitamins:")

for source in WHERE_AND_HOW_TO_GET_RECS:
    with st.container(border=True):
        st.markdown(f"### {source['place']}")
        st.markdown(f"**How to get it:** {source['how']}")
        st.markdown(f"**Best for:** {source['best_for']}")
