import streamlit as st
import datetime
from data import bids, client_names, bid_owners, bid_technical_owners, service_owners, industries, regions, gtm_services_list

def search_bids():
    st.title("🔍 Search Bids")
    with st.form(key="search_form"):
        st.write("### Search Criteria")
        col1, col2 = st.columns(2)

        with col1:
            bid_id = st.text_input("Bid ID (exact match)", placeholder="Enter Bid ID (e.g., BID001)")
            status = st.selectbox("Status", options=["", "active", "completed", "submitted"])
            client_name = st.selectbox("Client Name", [""] + client_names)
            bid_owner = st.selectbox("Bid Owner", [""] + bid_owners)
            technical_owner = st.selectbox("Technical Owner", [""] + bid_technical_owners)

        with col2:
            service_owner = st.selectbox("Service Owner", [""] + service_owners)
            region = st.selectbox("Region", [""] + regions)
            industry = st.selectbox("Industry", [""] + industries)
            gtm_service = st.selectbox("GTM Service", [""] + gtm_services_list)

        deadline_before = st.date_input("Deadline Before", datetime.date.today())
        completion = st.slider("Minimum Completion (%)", 0, 100, 0)

        submitted = st.form_submit_button("Search")

    if submitted:
        filtered_bids = filter_bids(
            bid_id=bid_id if bid_id else None,
            status=status if status else None,
            client_name=client_name if client_name else None,
            bid_owner=bid_owner if bid_owner else None,
            technical_owner=technical_owner if technical_owner else None,
            service_owner=service_owner if service_owner else None,
            region=region if region else None,
            industry=industry if industry else None,
            gtm_service=gtm_service if gtm_service else None,
            deadline_before=deadline_before if deadline_before else None,
            completion=completion
        )

        if filtered_bids:
            st.write(f"### Search Results ({len(filtered_bids)} bids found)")
            columns = st.columns(len(filtered_bids))
            
            for idx, bid in enumerate(filtered_bids):
                with columns[idx]:
                    with st.expander(f"**Bid ID: {bid['bid_id']} - {bid['bid_name']}**", expanded=False):
                        st.markdown(f"**Client Name**: {bid['client_name']}")
                        st.markdown(f"**Bid Owner**: {bid['bid_owner']}")
                        st.markdown(f"**Technical Owner**: {bid['bid_technical_owner']}")
                        st.markdown(f"**Service Owner**: {bid['service_owner']}")
                        st.markdown(f"**Status**: {bid['status']}")
                        st.markdown(f"**Region**: {bid['region']}")
                        st.markdown(f"**Industry**: {bid['industry']}")
                        st.markdown(f"**Completion**: {bid['completion']}%")
                        st.markdown(f"**Deadline**: {bid['deadline']}")

        else:
            st.write("No bids found matching the criteria.")
        
        st.write("---")

def filter_bids(bid_id=None, status=None, client_name=None, bid_owner=None, technical_owner=None, service_owner=None,
                region=None, industry=None, gtm_service=None, deadline_before=None, completion=None):
    """
    Helper function to filter bids based on the provided criteria.
    """
    filtered_bids = []
    for bid in bids.values():
        if bid_id and bid['bid_id'] != bid_id:
            continue
        if status and bid['status'] != status:
            continue
        if client_name and client_name.lower() not in bid['client_name'].lower():
            continue
        if bid_owner and bid['bid_owner'] != bid_owner:
            continue
        if technical_owner and bid['bid_technical_owner'] != technical_owner:
            continue
        if service_owner and bid['service_owner'] != service_owner:
            continue
        if region and bid['region'] != region:
            continue
        if industry and industry.lower() not in bid['industry'].lower():
            continue
        if gtm_service and gtm_service not in bid['gtm_services']:
            continue
        if deadline_before:
            bid_deadline = datetime.datetime.strptime(bid['deadline'], "%Y-%m-%d").date()
            if bid_deadline <= deadline_before: 
                continue
        if completion is not None and bid['completion'] < completion:
            continue

        filtered_bids.append(bid)

    return filtered_bids
