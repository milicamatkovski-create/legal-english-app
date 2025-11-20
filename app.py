import streamlit as st
import random

# --- APP CONFIGURATION ---
st.set_page_config(page_title="Legal English: Understanding Contracts", layout="centered")

# --- CUSTOM STYLING ---
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        background-color: #2c3e50;
        color: white;
    }
    .feedback-correct {
        padding: 10px;
        background-color: #d4edda;
        color: #155724;
        border-radius: 5px;
    }
    .feedback-error {
        padding: 10px;
        background-color: #f8d7da;
        color: #721c24;
        border-radius: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# --- TITLE ---
st.title("⚖️ Legal English: Understanding Contracts")
st.write("A self-study interactive course on contract drafting, structure, and vocabulary.")

# --- SIDEBAR NAVIGATION ---
module = st.sidebar.radio(
    "Select a Module:",
    ["1. Legalese vs. Plain English", 
     "2. The Structure of a Contract", 
     "3. Archaic 'Here-' Words", 
     "4. Critical Prepositions"]
)

# --- SESSION STATE MANAGEMENT (To keep score) ---
if 'score' not in st.session_state:
    st.session_state.score = 0

# ==========================================
# MODULE 1: LEGALESE VS PLAIN ENGLISH
# ==========================================
if module == "1. Legalese vs. Plain English":
    st.header("Module 1: The Style of Written Contracts")
    st.info("Lawyers often use formal words (Legalese) where a simple word would do. Modern contract drafting encourages 'Plain English'.")

    st.subheader("Exercise: Match the Formal term to the Plain English meaning")
    
    # Dictionary of terms based on principles in the text
    vocab_pairs = [
        {"formal": "Terminate", "plain": "End", "options": ["Start", "End", "Pause"]},
        {"formal": "In the event of", "plain": "If", "options": ["Because", "If", "Unless"]},
        {"formal": "Remedy", "plain": "Solution/Cure", "options": ["Problem", "Solution/Cure", "Payment"]},
        {"formal": "Forthwith", "plain": "Immediately", "options": ["Later", "Immediately", "Slowly"]},
        {"formal": "Due to the fact that", "plain": "Because", "options": ["Because", "Although", "However"]},
    ]

    for i, item in enumerate(vocab_pairs):
        st.write(f"**{i+1}. What does '{item['formal']}' mean?**")
        choice = st.radio(f"Select meaning for {item['formal']}:", item['options'], key=f"m1_q{i}")
        
        if st.button(f"Check Answer {i+1}", key=f"btn_m1_{i}"):
            if choice == item['plain']:
                st.markdown(f"<div class='feedback-correct'>Correct! '{item['formal']}' is formal for '{item['plain']}'.</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div class='feedback-error'>Incorrect. The correct plain English equivalent is '{item['plain']}'.</div>", unsafe_allow_html=True)
        st.markdown("---")

# ==========================================
# MODULE 2: CONTRACT STRUCTURE
# ==========================================
elif module == "2. The Structure of a Contract":
    st.header("Module 2: Anatomy of a Contract")
    st.write("Contracts follow a logical structure. Can you identify the purpose of each section?")

    # Definitions based on the text principles
    sections = {
        "The Parties": "Identifies the people or companies entering into the agreement.",
        "The Recitals": "The background/intro (often starts with WHEREAS). Explains why they are making the deal.",
        "Defined Terms": "A dictionary section giving specific meanings to capitalized words (e.g., 'The Goods').",
        "Key Obligations": "The main duties (what everyone must actually DO).",
        "Delivery of Goods": "Specifies when and how the items will be transferred."
    }

    quiz_questions = [
        {
            "q": "You see a clause starting with 'WHEREAS the Buyer wishes to purchase...'. Which section is this?",
            "a": "The Recitals",
            "opts": ["The Parties", "The Recitals", "Defined Terms"]
        },
        {
            "q": "Where would you look to find the official address and registration number of the Company?",
            "a": "The Parties",
            "opts": ["The Parties", "Key Obligations", "Delivery of Goods"]
        },
        {
            "q": "A section lists: 'Goods means the machinery listed in Schedule A'. What is this section?",
            "a": "Defined Terms",
            "opts": ["The Recitals", "Defined Terms", "Boilerplate"]
        }
    ]

    for i, q in enumerate(quiz_questions):
        st.subheader(f"Question {i+1}")
        st.write(q["q"])
        answer = st.radio("Select the section:", q["opts"], key=f"m2_q{i}")
        
        if st.button(f"Submit Answer {i+1}", key=f"btn_m2_{i}"):
            if answer == q["a"]:
                st.success("That is Correct!")
            else:
                st.error(f"Incorrect. The right section is {q['a']}.")

# ==========================================
# MODULE 3: ARCHAIC 'HERE-' WORDS
# ==========================================
elif module == "3. Archaic 'Here-' Words":
    st.header("Module 3: Understanding Archaic Terms")
    st.write("Lawyers use words like *herein*, *thereby*, and *hereto* to be precise. These usually refer to the document itself or a specific part of it.")

    with st.expander("📖 Review the Grammar Rules"):
        st.write("""
        *   **Herein**: In this document.
        *   **Hereto**: To this document (usually attached).
        *   **Hereinafter**: In the rest of this document (from this point on).
        *   **Therefor**: For that thing mentioned earlier.
        """)

    st.subheader("Practice: Fill in the blanks")

    # Q1
    st.write("**1. The parties agree to the terms listed ______ (in this contract).**")
    col1, col2 = st.columns(2)
    if col1.button("Herein"):
        st.success("Correct! 'Herein' means 'in this document'.")
    if col2.button("Thereafter"):
        st.error("Incorrect.")

    # Q2
    st.write("**2. Please see the Schedule attached ______ (to this contract).**")
    col3, col4 = st.columns(2)
    if col3.button("Hereto"):
        st.success("Correct! We say 'attached hereto'.")
    if col4.button("Whereby"):
        st.error("Incorrect.")
        
    # Q3
    st.write("**3. ABC Ltd, referred to ______ as 'The Supplier'. (From this point on).**")
    col5, col6 = st.columns(2)
    if col5.button("Hereinafter"):
        st.success("Correct! 'Hereinafter' means 'after this point in the text'.")
    if col6.button("Hereby"):
        st.error("Incorrect. 'Hereby' means 'by means of this action/document'.")

# ==========================================
# MODULE 4: CRITICAL PREPOSITIONS
# ==========================================
elif module == "4. Critical Prepositions":
    st.header("Module 4: Prepositions in Contracts")
    st.write("Legal English relies heavily on specific prepositions (e.g., liable *for*, subject *to*).")

    questions = [
        ("The Company is engaged ____ the business of manufacturing.", "in"),
        ("The parties entered ____ a contract on May 1st.", "into"),
        ("The goods are subject ____ import tax.", "to"),
        ("The Supplier is liable ____ any damage caused during transit.", "for"),
        ("The contract is binding ____ both parties.", "upon")
    ]

    score = 0
    for i, (q, ans) in enumerate(questions):
        st.write(f"**{i+1}. {q}**")
        user_ans = st.text_input(f"Type preposition for Q{i+1}", key=f"prep_{i}").strip().lower()
        
        if user_ans:
            if user_ans == ans:
                st.success("Correct!")
            else:
                st.warning(f"Try again. (Hint: {ans[0]}...)")

# --- FOOTER ---
st.markdown("---")
st.caption("Legal English Foundation Course | Created for Self-Study")
