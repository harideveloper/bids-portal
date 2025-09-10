import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from data import bids 

def dashboard_section():
    st.title("🏨 Bid Management")
    st.markdown("---")
    
    st.subheader("📋 Summary Overview")

    total_bids = len(bids)
    active_bids = sum(1 for bid in bids.values() if bid['status'] == 'active')
    completed_bids = sum(1 for bid in bids.values() if bid['completion'] == 100)
    summary_container = st.container()
    with summary_container:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(
                """
                <div style='padding: 5px; background-color: #f9f9f9; border-radius: 5px; text-align: center;'>
                    <h4 style='color: #4CAF50;'>📊 Total Bids</h4>
                    <h2 style='color: #4CAF50;'>{}</h2>
                </div>
                """.format(total_bids),
                unsafe_allow_html=True
            )

        with col2:
            st.markdown(
                """
                <div style='padding: 5px; background-color: #f9f9f9; border-radius: 5px; text-align: center;'>
                    <h4 style='color: #2196F3;'>🟢 Active Bids</h4>
                    <h2 style='color: #2196F3;'>{}</h2>
                </div>
                """.format(active_bids),
                unsafe_allow_html=True
            )

        with col3:
            st.markdown(
                """
                <div style='padding: 5px; background-color: #f9f9f9; border-radius: 5px; text-align: center;'>
                    <h4 style='color: #FF9800;'>✅ Completed Bids</h4>
                    <h2 style='color: #FF9800;'>{}</h2>
                </div>
                """.format(completed_bids),
                unsafe_allow_html=True
            )

    st.markdown("---")

    col_a, col_b, col_c = st.columns(3)
    with col_a.container():
        st.markdown("### 📊 Bid Distribution")
        status_counts = {
            "Active": active_bids,
            "Completed": completed_bids,
            "Pending": total_bids - active_bids - completed_bids,
        }
        status_labels = status_counts.keys()
        status_sizes = status_counts.values()
        fig1, ax1 = plt.subplots(figsize=(3, 3))
        wedges, texts, autotexts = ax1.pie(
            status_sizes,
            labels=status_labels,
            autopct='%1.1f%%',
            startangle=90,
            colors=['#66c2a5', '#fc8d62', '#8da0cb']
        )
            
        ax1.axis('equal')
        for text in texts:
            text.set_fontsize(5)
        for autotext in autotexts:
            autotext.set_fontsize(5)
        st.pyplot(fig1)

    with col_b.container():
        st.markdown("### 💰 Bids by Industry")
        industry_counts = {}
        for bid in bids.values():
            industry = bid.get("industry", "Unknown")
            industry_counts[industry] = industry_counts.get(industry, 0) + 1

        industry_labels = list(industry_counts.keys())
        industry_sizes = list(industry_counts.values())
        fig3, ax3 = plt.subplots(figsize=(2.5, 2.5)) 
        wedges, texts, autotexts = ax3.pie(
            industry_sizes, labels=industry_labels, autopct='%1.1f%%',
            startangle=90, colors=plt.cm.tab20.colors
        )
        for text in texts:
            text.set_fontsize(5) 
        for autotext in autotexts:
            autotext.set_fontsize(5)

        centre_circle = plt.Circle((0, 0), 0.70, fc='white') 
        fig3.gca().add_artist(centre_circle)
        ax3.axis('equal')
        st.pyplot(fig3)

    with col_c.container():
        st.markdown("### 🌐 Bids by Region")
        region_counts = {}
        for bid in bids.values():
            region = bid.get("region", "Unknown")
            region_counts[region] = region_counts.get(region, 0) + 1

        region_labels = region_counts.keys()
        region_sizes = region_counts.values()

        fig2, ax2 = plt.subplots(figsize=(2, 2))
        ax2.bar(region_labels, region_sizes, color='skyblue')
        ax2.set_title('Bids by Region', fontsize=5)
        ax2.set_ylabel('Number of Bids', fontsize=5)
        plt.xticks(rotation=45, fontsize=5)
        plt.yticks(fontsize=5)
        ax2.spines['top'].set_visible(False)
        ax2.spines['right'].set_visible(False)
        ax2.spines['left'].set_visible(True)
        ax2.spines['bottom'].set_visible(True)
        st.pyplot(fig2)

    st.markdown("---")
    col_a, col_b = st.columns([1, 3])
    with col_a:
        st.subheader("📈 Completion Rate Summary")
        total_completion_rate = sum(bid['completion'] for bid in bids.values() if bid['status'] == 'active') / max(active_bids, 1)
        st.metric("Average Completion Rate of Active Bids", f"{total_completion_rate:.2f}%", delta=None)

    with col_b:
        st.subheader("📅 Upcoming Bids")
        upcoming_bids = [bid for bid in bids.values() if bid['status'] == 'active' and datetime.strptime(bid['deadline'], "%Y-%m-%d") > datetime.now()]
        upcoming_bids.sort(key=lambda bid: datetime.strptime(bid['deadline'], "%Y-%m-%d"))
        if upcoming_bids:
            col1, col2 = st.columns(2)
            columns = [col1, col2]
            for idx, bid in enumerate(upcoming_bids):
                col = columns[idx % 2]
                deadline_date = datetime.strptime(bid['deadline'], "%Y-%m-%d")
                days_remaining = (deadline_date - datetime.now()).days
                total_days = 30 
                deadline_progress = max(0, 1 - days_remaining / total_days)
                with col:
                    col.markdown(
                        f"""
                        <div style="display:flex; align-items:center; margin-bottom:5px; font-size:0.85em;">
                            <strong>{bid['bid_id']}</strong> - {bid['bid_name']}<br>
                            <span style="color:gray;">Deadline: {bid['deadline']} ({days_remaining} days)</span>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                    col.progress(deadline_progress)
        else:
            st.write("No upcoming bids available.")

    st.markdown("---")

    st.subheader("📋 Bid Status Overview")
    col_a, col_b, col_c, col_d = st.columns(4)
    
    with st.container():
        columns = [col_a, col_b, col_c, col_d]

        for idx, (bid_id, bid_info) in enumerate(bids.items()):
            with columns[idx % 4]:  
                status_color = "#d4edda" if bid_info['status'] == "active" else "#f8d7da"
                st.markdown(
                    f"<div style='padding: 8px; border-radius: 5px; background-color: {status_color}; margin: 5px 0;'>"
                    f"<strong>{bid_info['bid_id']}</strong><br>"
                    f"<strong>{bid_info['bid_name']}</strong><br>"
                    f"<strong>Client:</strong> {bid_info.get('client_name', 'None')}<br>"
                    f"<strong>Owner:</strong> {bid_info.get('bid_owner', 'None')}<br>"
                    f"<strong>Deadline:</strong> {bid_info.get('deadline', 'None')}<br>"
                    f"<strong>Services:</strong> {', '.join(bid_info.get('gtm_services', []))}"
                    f"</div>", unsafe_allow_html=True
                )
