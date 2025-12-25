import streamlit as st
import json

# Page configuration
st.set_page_config(
    page_title="Pakistani LawGPT",
    page_icon="⚖️",
    layout="wide"
)

# Enhanced Pakistani legal database with EXPLANATIONS
PAKISTANI_LAWS_DETAILED = {
    "constitution": {
        "title": "Constitution of Pakistan 1973",
        "laws": [
            {
                "name": "Article 4: Right to be dealt with according to law",
                "explanation": "Every citizen has the right to enjoy protection of law and to be treated in accordance with law. This is a fundamental right that applies to all persons in Pakistan."
            },
            {
                "name": "Article 9: Security of person",
                "explanation": "No person shall be deprived of life or liberty except according to law. This protects against illegal arrest and detention."
            },
            {
                "name": "Article 10: Safeguards as to arrest and detention",
                "explanation": "An arrested person must be informed of charges, has right to legal counsel, and cannot be detained for more than 24 hours without magistrate's permission."
            },
            {
                "name": "Article 25: Equality of citizens",
                "explanation": "All citizens are equal before law and entitled to equal protection. Discrimination based on sex alone is prohibited."
            }
        ]
    },
    "criminal": {
        "title": "Criminal Laws & Procedures",
        "laws": [
            {
                "name": "FIR (First Information Report)",
                "explanation": "A written document prepared by police when they receive information about a cognizable offence. Must contain: date/time, place, facts, names, description. Can be filed at any police station (zero FIR concept)."
            },
            {
                "name": "Bail Procedures",
                "explanation": "Two types: Pre-arrest bail (anticipatory) under Section 498 CrPC, and post-arrest bail. Bail can be granted by Session Court or High Court. Factors considered: nature of offence, evidence, flight risk."
            },
            {
                "name": "Arrest Procedures",
                "explanation": "Police must: identify themselves, inform of arrest reason, allow legal counsel. Section 46 CrPC allows reasonable force if resisted. Medical examination required if requested."
            },
            {
                "name": "Pakistan Penal Code 1860",
                "explanation": "Main criminal code defining offences and punishments. Key sections: 302 (murder), 376 (rape), 379 (theft), 420 (cheating)."
            }
        ]
    },
    "family": {
        "title": "Family Laws in Pakistan",
        "laws": [
            {
                "name": "Muslim Family Laws Ordinance 1961",
                "explanation": "Governs marriage, divorce, maintenance for Muslims. Key provisions: Nikah registration mandatory (Section 5), Polygamy requires arbitration council permission (Section 6), Divorce must be notified to Chairman (Section 7)."
            },
            {
                "name": "Divorce (Talaq) Procedures",
                "explanation": "For Muslims: 1. Husband pronounces talaq 2. Notice to Chairman Union Council 3. Arbitration Council tries reconciliation (90 days) 4. Divorce effective after 90 days if no reconciliation. Triple talaq in one sitting not recognized."
            },
            {
                "name": "Maintenance (Nafaqa)",
                "explanation": "Wife entitled to maintenance during marriage and iddat period. Can claim under Section 9 of Family Courts Act. Amount depends on husband's income and wife's status."
            },
            {
                "name": "Child Custody (Hizanat)",
                "explanation": "Mother gets custody of sons till 7 years, daughters till puberty. Father remains natural guardian. Custody can be changed if mother remarries or unfit."
            }
        ]
    },
    "civil": {
        "title": "Civil Laws & Property",
        "laws": [
            {
                "name": "Property Transfer",
                "explanation": "Three main ways: 1. Sale deed (baynama) 2. Gift deed (hiba) 3. Inheritance. Must be registered with Registrar of Properties. Stamp duty and registration fee apply."
            },
            {
                "name": "Contract Enforcement",
                "explanation": "Under Contract Act 1872. Essentials: offer, acceptance, consideration, capacity, free consent. Breach remedies: damages, specific performance, injunction."
            },
            {
                "name": "Landlord-Tenant Laws",
                "explanation": "Rent control laws vary by province. Generally: Written agreement recommended, Security deposit limited, Eviction requires court order for specific grounds."
            }
        ]
    },
    "labor": {
        "title": "Labor & Employment Laws",
        "laws": [
            {
                "name": "Industrial Relations Act 2012",
                "explanation": "Governs trade unions, collective bargaining, strikes. Workers can form unions, bargain collectively. Illegal to fire for union activities."
            },
            {
                "name": "Minimum Wage",
                "explanation": "Fixed by provincial governments annually (approx. Rs. 32,000 in 2024 for unskilled workers). Applies to all establishments."
            },
            {
                "name": "Termination Procedures",
                "explanation": "Cannot terminate without valid reason. Notice period required (usually 1 month). Severance pay: 30 days wages for each completed year of service."
            }
        ]
    }
}

# Common legal questions and detailed answers
LEGAL_QA = {
    "how to take divorce": {
        "steps": [
            "1. **Pronouncement**: Husband pronounces talaq (can be verbal or written)",
            "2. **Notice to Chairman**: Send notice to Chairman of Union Council within 7 days (Form C under MFLO)",
            "3. **Arbitration Council**: Chairman constitutes Arbitration Council within 30 days",
            "4. **Reconciliation**: Council tries reconciliation for 90 days",
            "5. **Effective Date**: If reconciliation fails, divorce becomes effective after 90 days",
            "6. **Certificate**: Obtain divorce certificate from Union Council"
        ],
        "important_notes": [
            "• Triple talaq in one sitting is not recognized",
            "• Wife can also seek divorce through Khula or Tafweez",
            "• Rights of wife: Maintenance during Iddat, Haq Mehr",
            "• Children's custody determined separately"
        ]
    },
    "how to file fir": {
        "steps": [
            "1. **Go to Police Station**: Any police station can register (Zero FIR concept)",
            "2. **Provide Information**: Give complete details of incident",
            "3. **Written Statement**: Your statement will be recorded",
            "4. **FIR Registration**: Police must register FIR for cognizable offences",
            "5. **Get Copy**: You have right to free copy of FIR",
            "6. **Follow-up**: Check investigation progress regularly"
        ],
        "important_notes": [
            "• FIR must be registered immediately for cognizable offences",
            "• If police refuse, approach Superintendent of Police (SP)",
            "• Can also approach Session Judge under Section 22-A CrPC",
            "• False FIR is punishable under Section 182 PPC"
        ]
    },
    "property transfer process": {
        "steps": [
            "1. **Title Verification**: Check property documents and ownership",
            "2. **Sale Agreement**: Draft and sign sale agreement (usually 10% advance)",
            "3. **Tax Clearance**: Obtain property tax clearance certificate",
            "4. **Stamp Paper**: Buy non-judicial stamp paper (value varies by province)",
            "5. **Sale Deed**: Execute sale deed before Sub-Registrar",
            "6. **Registration**: Pay registration fee and get deed registered",
            "7. **Mutation**: Apply for mutation in revenue records"
        ],
        "important_notes": [
            "• Always verify title through lawyer",
            "• Check for any encumbrances or loans",
            "• Witnesses required for registration",
            "• Different rates for filers/non-filers"
        ]
    }
}


class PakistaniLawGPT:
    def __init__(self):
        self.laws = PAKISTANI_LAWS_DETAILED
        self.legal_qa = LEGAL_QA

    def explain_law(self, query: str) -> str:
        """Provide detailed explanation of laws"""
        query_lower = query.lower()

        # Check for specific questions
        if "divorce" in query_lower or "talaq" in query_lower:
            return self.get_divorce_explanation()

        if "fir" in query_lower or "first information" in query_lower:
            return self.get_fir_explanation()

        if "bail" in query_lower:
            return self.get_bail_explanation()

        if "property" in query_lower or "transfer" in query_lower:
            return self.get_property_explanation()

        # Check for general law categories
        for category, data in self.laws.items():
            if any(keyword in query_lower for keyword in [category, data['title'].lower()]):
                return self.explain_category(category)

        # Default response
        return self.get_general_response()

    def get_divorce_explanation(self) -> str:
        """Detailed explanation of divorce laws"""
        qa = self.legal_qa["how to take divorce"]

        response = "## 📋 **Divorce Procedures in Pakistan (Muslim Law)**\n\n"
        response += "### **Step-by-Step Process:**\n"
        for step in qa["steps"]:
            response += f"{step}\n"

        response += "\n### **Important Legal Points:**\n"
        for note in qa["important_notes"]:
            response += f"{note}\n"

        response += "\n### **Relevant Laws:**\n"
        response += "• **Muslim Family Laws Ordinance 1961** - Main law governing divorce\n"
        response += "• **Section 7 MFLO** - Procedure for talaq\n"
        response += "• **Section 8 MFLO** - Revocation of talaq\n"
        response += "• **Dissolution of Muslim Marriages Act 1939** - Wife's right to divorce\n"

        response += "\n### **Time Periods:**\n"
        response += "• **Iddat Period**: 3 menstrual cycles or 3 months\n"
        response += "• **Reconciliation Period**: 90 days mandatory\n"
        response += "• **Notice Period**: 7 days to inform Union Council\n"

        response += "\n*⚠️ Always consult a family lawyer for your specific case.*"

        return response

    def get_fir_explanation(self) -> str:
        """Detailed explanation of FIR process"""
        qa = self.legal_qa["how to file fir"]

        response = "## 🚨 **How to File FIR in Pakistan**\n\n"
        response += "### **Step-by-Step Procedure:**\n"
        for step in qa["steps"]:
            response += f"{step}\n"

        response += "\n### **Important Notes:**\n"
        for note in qa["important_notes"]:
            response += f"{note}\n"

        response += "\n### **Cognizable vs Non-Cognizable:**\n"
        response += "• **Cognizable**: Police can arrest without warrant (murder, robbery, rape)\n"
        response += "• **Non-Cognizable**: Warrant required (simple hurt, cheating under Rs. 250)\n"

        response += "\n### **Your Rights:**\n"
        response += "1. Right to free FIR copy\n"
        response += "2. Right to know investigation status\n"
        response += "3. Right to approach superior officer if refused\n"
        response += "4. Right to legal counsel\n"

        response += "\n### **Legal Provisions:**\n"
        response += "• **Section 154 CrPC** - FIR registration\n"
        response += "• **Section 22-A CrPC** - Judicial order for FIR\n"
        response += "• **Section 182 PPC** - Punishment for false FIR\n"

        return response

    def get_bail_explanation(self) -> str:
        """Detailed explanation of bail laws"""
        response = "## 🏛️ **Bail Procedures in Pakistan**\n\n"

        response += "### **Types of Bail:**\n"
        response += "1. **Pre-Arrest Bail (Anticipatory)** - Section 498 CrPC\n"
        response += "   • Applied before arrest\n"
        response += "   • Granted by Session Court/High Court\n"
        response += "   • Must show arrest is mala fide\n\n"

        response += "2. **Post-Arrest Bail** - Section 497 CrPC\n"
        response += "   • Applied after arrest\n"
        response += "   • Granted by Magistrate/Session Court/High Court\n"
        response += "   • Right in bailable offences\n\n"

        response += "3. **Interim Bail**\n"
        response += "   • Temporary bail during bail hearing\n"
        response += "   • Usually for 7-14 days\n\n"

        response += "### **Factors Considered:**\n"
        response += "• Nature and gravity of offence\n"
        response += "• Strength of evidence\n"
        response += "• Previous criminal record\n"
        response += "• Likelihood of fleeing\n"
        response += "• Threat to witnesses\n"

        response += "\n### **Procedure:**\n"
        response += "1. File bail application in appropriate court\n"
        response += "2. Attach necessary documents\n"
        response += "3. Present arguments through lawyer\n"
        response += "4. Court decides based on merits\n"
        response += "5. If granted, furnish bail bonds\n"

        response += "\n### **Bailable vs Non-Bailable:**\n"
        response += "• **Bailable Offences**: Right to bail (punishment < 3 years)\n"
        response += "• **Non-Bailable Offences**: Discretionary (punishment > 3 years)\n"

        return response

    def explain_category(self, category: str) -> str:
        """Explain all laws in a category"""
        if category not in self.laws:
            return "Category not found."

        data = self.laws[category]
        response = f"## 📚 **{data['title']}**\n\n"

        for law in data['laws']:
            response += f"### **{law['name']}**\n"
            response += f"{law['explanation']}\n\n"

        response += "---\n"
        response += "*Note: This is general information. Laws may have exceptions. Consult a lawyer for specific advice.*"

        return response

    def get_general_response(self) -> str:
        """Default response with categories"""
        response = "## ⚖️ **Pakistani LawGPT - Legal Information Hub**\n\n"
        response += "I can explain Pakistani laws in detail. Ask me about:\n\n"

        for category, data in self.laws.items():
            response += f"### **{data['title']}**\n"
            for law in data['laws'][:2]:  # Show first 2 laws as examples
                response += f"• {law['name'].split(':')[0]}\n"
            response += "\n"

        response += "### **Common Questions:**\n"
        response += "• How to take divorce in Pakistan?\n"
        response += "• How to file FIR?\n"
        response += "• Bail procedures and types?\n"
        response += "• Property transfer process?\n"
        response += "• Marriage registration requirements?\n"

        response += "\n*Ask specific questions for detailed explanations!*"

        return response


def main():
    # Initialize chatbot
    law_gpt = PakistaniLawGPT()

    # Sidebar
    with st.sidebar:
        st.image("https://upload.wikimedia.org/wikipedia/commons/3/32/Flag_of_Pakistan.svg", width=80)
        st.title("⚖️ Pakistani LawGPT")
        st.markdown("---")

        st.subheader("📚 Browse Detailed Laws")
        category = st.selectbox(
            "Select Law Category",
            ["Choose Category"] + list(PAKISTANI_LAWS_DETAILED.keys())
        )

        if category != "Choose Category":
            st.info(f"**{PAKISTANI_LAWS_DETAILED[category]['title']}**")
            for law in PAKISTANI_LAWS_DETAILED[category]['laws']:
                if st.button(law['name'], key=law['name']):
                    st.session_state['selected_law'] = law['name']

        st.markdown("---")
        st.subheader("❓ Common Questions")
        questions = [
            "How to take divorce?",
            "How to file FIR?",
            "Bail procedures?",
            "Property transfer?",
            "Marriage registration?"
        ]

        for question in questions:
            if st.button(question, key=f"q_{question}"):
                st.session_state['user_input'] = question

        st.markdown("---")
        st.warning("""
        **⚠️ Legal Disclaimer:**
        This provides general information only.
        Not a substitute for legal advice.
        Consult a qualified lawyer for your case.
        """)

    # Main content
    st.title("⚖️ Pakistani LawGPT")
    st.markdown("### Your Detailed Legal Information Assistant")

    # Initialize chat
    if 'messages' not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": law_gpt.get_general_response()}
        ]

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Ask detailed questions about Pakistani laws..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Get detailed explanation
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response = law_gpt.explain_law(prompt)
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})


if __name__ == "__main__":
    main()