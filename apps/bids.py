import streamlit as st
import datetime
from data import bids, client_names, bid_owners, bid_technical_owners, service_owners, team_members, industries, regions, gtm_services_list, recommended_docs, case_studies
new_bids = []


def generate_bid_id():
    """Generate a unique bid ID automatically."""
    existing_ids = [bid['bid_id'] for bid in bids.values()]
    if existing_ids:
        last_id = sorted(existing_ids)[-1]
        new_id_num = int(last_id[-3:]) + 1
        new_bid_id = f"BID{new_id_num:03d}"
    else:
        new_bid_id = "BID001"
    return new_bid_id

def add_bid(bid_id, bid_name, client_name, bid_owner, bid_technical_owner, service_owner, status, completion, deadline, industry, region, gtm_services, team_members, bid_docs):
    new_bid = {
        "bid_id": bid_id,
        "bid_name": bid_name,
        "client_name": client_name,
        "bid_owner": bid_owner,
        "bid_technical_owner": bid_technical_owner,
        "service_owner": service_owner,
        "status": status,
        "completion": completion,
        "deadline": deadline,
        "industry": industry,
        "region": region,
        "gtm_services": gtm_services,
        "team_members": team_members,
        "bid_docs": bid_docs
    }
    new_bids.append(new_bid)

def display_recommended_docs_and_case_studies(industry):
    """Display recommended documents and case studies."""
    if industry in recommended_docs or industry in case_studies:
        st.markdown("### Recommended Documents")
        if industry in recommended_docs:
            cols = st.columns(3) 
            for i, doc in enumerate(recommended_docs[industry]):
                with cols[i % 3]:
                    st.markdown(f"<div style='border: 1px solid #e0e0e0; padding: 15px; border-radius: 8px; margin-bottom: 10px;'>"
                                f"<strong>{doc}</strong><br>"
                                f"<a href='#'>Download</a>"
                                f"</div>", unsafe_allow_html=True)

        st.markdown("### Case Studies")
        if industry in case_studies:
            cols = st.columns(3) 
            for i, case in enumerate(case_studies[industry]):
                with cols[i % 3]: 
                    st.markdown(f"<div style='border: 1px solid #e0e0e0; padding: 15px; border-radius: 8px; margin-bottom: 10px;'>"
                                f"<strong>{case}</strong><br>"
                                f"<a href='#'>Download</a>"
                                f"</div>", unsafe_allow_html=True)

def bid_form():
    st.title("📝 Submit New Bid")

    with st.form(key='bid_form'):
        col1, col2 = st.columns(2)

        with col1:
            bid_id = generate_bid_id()
            st.text_input("Bid ID", value=bid_id, disabled=True)
            bid_name = st.text_input("Bid Name")
            client_name = st.selectbox("Client Name", client_names)
            bid_owner = st.selectbox("Bid Owner", bid_owners)
            bid_technical_owner = st.selectbox("Bid Technical Owner", bid_technical_owners)
            service_owner = st.selectbox("Service Owner", service_owners)

        with col2:
            status = st.selectbox("Status", ["active", "completed", "submitted"])
            industry = st.selectbox("Industry", industries)
            region = st.selectbox("Region", regions)
            deadline = st.date_input("Deadline", datetime.date.today())
            completion = st.slider("Completion Percentage", 0, 100, 0)

        gtm_services = st.multiselect("GTM Services", gtm_services_list)
        team_members_selected = st.multiselect("Bid Team Members", team_members)

        bid_docs = st.file_uploader("Upload Bid Documents", accept_multiple_files=True, type=["pdf", "docx", "xlsx"])

        if st.form_submit_button("Submit Bid"):
            deadline_str = deadline.strftime("%Y-%m-%d")
            uploaded_files = [file.name for file in bid_docs]
            add_bid(bid_id, bid_name, client_name, bid_owner, bid_technical_owner, service_owner, status, completion, deadline_str, industry, region, gtm_services, team_members_selected, uploaded_files)
            st.success(f"Bid '{bid_name}' (ID: {bid_id}) has been submitted successfully!")
    st.markdown("---") 
    st.header("📚 Recommended Documents and Case Studies")
    display_recommended_docs_and_case_studies(industry)

if __name__ == "__main__":
    bid_form()
