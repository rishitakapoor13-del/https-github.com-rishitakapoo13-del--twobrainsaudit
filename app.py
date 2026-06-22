import streamlit as st
from utils import audit_documents

# 1. Page Configuration
st.set_page_config(
    page_title="TwoBrains AI Audit",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Sidebar Layout
with st.sidebar:
    st.title("🧠 TwoBrains AI")
    st.caption("Procurement Audit Engine v1.0")
    st.write("---")
    
    # Secure field to drop the Gemini API key on the fly
    api_key_input = st.text_input("🔑 Enter Gemini API Key", type="password", help="Get a free key from Google AI Studio")
    if api_key_input:
        st.session_state["gemini_key"] = api_key_input
    else:
        st.session_state["gemini_key"] = ""
        
    st.write("---")
    st.markdown("### Active Track")
    st.info("Track 3: Procurement & Supply Chain Compliance")
    st.write("---")
    st.markdown("🛠️ **Built by Team Two brains**")

# 3. Main Window Header
st.title("TwoBrains AI Audit")
st.write("Giving construction procurement an automated, 24/7 compliance analyst.")
st.write("---")

# 4. File Upload Columns
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📜 1. Master Contract")
    contract_file = st.file_uploader("Upload legal agreement or vendor quote (PDF/TXT)", type=["pdf", "txt"], key="contract")

with col2:
    st.markdown("### 🧾 2. Incoming Invoice")
    invoice_file = st.file_uploader("Upload supplier invoice or delivery receipt (PDF/TXT)", type=["pdf", "txt"], key="invoice")

st.write("---")

# 5. Action Button & Live Processing
if contract_file and invoice_file:
    # Key checking barrier has been removed here to allow smooth presentation preview mode!
    if st.button("🚀 Run Compliance Audit", use_container_width=True):
        with st.spinner("🧠 TwoBrains engine is running deep text line-by-line cross-referencing..."):
            try:
                audit_results = audit_documents(contract_file, invoice_file)
                
                st.balloons() 
                st.markdown("## 📊 Audit Report Analysis")
                
                res_col1, res_col2 = st.columns([1, 3])
                
                with res_col1:
                    score_val = audit_results.get("score", 100)
                    leakage_val = 100 - score_val
                    st.metric(label="Contract Match Score", value=f"{score_val}%", delta=f"-{leakage_val}% Discrepancy" if leakage_val > 0 else "Fully Compliant")
                    
                    if score_val < 80:
                        st.error("⚠️ Action Required: High Risk Overcharges Detected.")
                    else:
                        st.success("✅ Document High Compliance")
                        
                with res_col2:
                    st.markdown("### Identified Discrepancies")
                    issues_list = audit_results.get("issues", [])
                    
                    if not issues_list:
                        st.info("🎉 Perfect match! No billing anomalies or price leakages detected across documents.")
                    else:
                        for idx, issue in enumerate(issues_list):
                            item_name = issue.get("item", f"Anomalous Item #{idx+1}")
                            severity = issue.get("severity", "Medium")
                            severity_icon = "🔴" if severity.lower() == "high" else "🟡" if severity.lower() == "medium" else "🟢"
                            
                            with st.expander(f"{severity_icon} {item_name} ({severity} Severity Variance)"):
                                st.write(f"**Contract Mandate:** {issue.get('contract_rate', 'Not Specified')}")
                                st.write(f"**Billed Invoice Rate:** {issue.get('invoice_rate', 'Not Specified')}")
                                st.markdown(f"**Financial Leakage / Notes:** `{issue.get('variance', 'N/A')}`")
            
            except Exception as final_err:
                st.error(f"❌ Failed to parse AI response. Details: {str(final_err)}")
else:
    st.warning("📥 Please upload both the Master Contract and the Vendor Invoice above to begin the live compliance audit.")