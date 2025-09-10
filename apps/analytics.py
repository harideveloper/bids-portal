import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt 
import matplotlib.dates as mdates
import seaborn as sns
import numpy as np
from datetime import datetime, timedelta
from data import bids 

sns.set_theme(style="whitegrid", palette="pastel")

def analytics_section():
    st.title("📈 Bid Analytics")
    st.markdown("---")
    bid_data = pd.DataFrame(bids.values())
    bid_data['deadline'] = pd.to_datetime(bid_data['deadline'], format='%Y-%m-%d')
    bid_data['predicted_success'] = (bid_data['completion'] > 80).astype(int)
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("<h3 style='color:grey;'>📊 Trends in Completion Rates Over Time</h3>", unsafe_allow_html=True)
        bid_data['month'] = bid_data['deadline'].dt.to_period('M')
        avg_completion_rate = bid_data.groupby('month')['completion'].mean()

        fig, ax = plt.subplots(figsize=(5, 4))
        avg_completion_rate.plot(kind='line', marker='o', color='#4C72B0', ax=ax)
        ax.set_xlabel("Month", fontsize=10)
        ax.set_ylabel("Completion Rate (%)", fontsize=10) 
        ax.tick_params(axis='x', labelsize=8) 
        ax.tick_params(axis='y', labelsize=10)  
        
        ax.grid(True, linestyle='--', linewidth=0.5)
        for x, y in zip(avg_completion_rate.index, avg_completion_rate):
            ax.annotate(f"{y:.1f}%", (x, y), textcoords="offset points", xytext=(0, 5), ha='center', fontsize=10)
        st.pyplot(fig)

    with col2:
        st.markdown("<h3 style='color:grey;'>🌐 Industry & Regional Bid Distribution</h3>", unsafe_allow_html=True)
        industry_region_counts = bid_data.groupby(['industry', 'region']).size().unstack().fillna(0)

        fig, ax = plt.subplots(figsize=(9, 8))
        industry_region_counts.plot(kind="bar", stacked=True, ax=ax, colormap="Paired")
        ax.set_title("Bids by Industry and Region", fontsize=14, fontweight='bold') 
        ax.set_xlabel("Industry", fontsize=14)  
        ax.set_ylabel("Number of Bids", fontsize=14)  
        ax.legend(title="Region", bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8)  
        ax.grid(axis='y', linestyle='--', linewidth=0.5)
        st.pyplot(fig)

    st.markdown("---")


    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("<h3 style='color:grey;'>🔮 Deadline vs Completion Rate</h3>", unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(4, 2))

        scatter = ax.scatter(bid_data['deadline'], bid_data['completion'], c=bid_data['predicted_success'], cmap='coolwarm', alpha=0.7, edgecolor='k')
        ax.set_xlabel("Deadline Date", fontsize=4)
        ax.set_ylabel("Completion Rate (%)", fontsize=4) 
        ax.tick_params(axis='x', labelsize=4) 
        ax.tick_params(axis='y', labelsize=4)  

        ax.grid(True, linestyle='--', linewidth=0.5)
        for i, row in bid_data.iterrows():
            if row['completion'] > 90 or row['completion'] < 20:
                ax.annotate(f"{row['completion']}%", (row['deadline'], row['completion']),
                            textcoords="offset points", xytext=(5, -5), ha='center', fontsize=9, color='gray')
        st.pyplot(fig)
    with col2:
        st.markdown("<h3 style='color:grey;'>📈  Predicted Success Rate</h3>", unsafe_allow_html=True)
    
        predicted_success_rate = bid_data['predicted_success'].value_counts(normalize=True) * 100
        predicted_success_rate = predicted_success_rate.rename({0: "Low Success", 1: "High Success"})
        fig, ax = plt.subplots(figsize=(2, 2))
        
        def func(pct):
            return f'{pct:.1f}%'
        wedges, texts, autotexts = ax.pie(
            predicted_success_rate,
            labels=predicted_success_rate.index,
            autopct=func,
            startangle=90,
            colors=sns.color_palette("pastel"),
            textprops=dict(color="black")  
        )
        for autotext in autotexts:
            autotext.set_size(4)
        for text in texts:
            text.set_size(4) 
        
        ax.axis('equal') 
        st.pyplot(fig)



    st.markdown("---")
    col1, col2 = st.columns([2, 1 ])

    with col1:
        st.markdown("<h3 style='color:grey;'>🗓️ Key Upcoming Deadlines</h3>", unsafe_allow_html=True)
        today = datetime.today()
        upcoming_bids = bid_data[
            (bid_data['deadline'] > today) & 
            (bid_data['deadline'] <= today + timedelta(days=30))
        ].sort_values(by='deadline')

        if not upcoming_bids.empty:
            fig, ax = plt.subplots(figsize=(10, 6))
            
            ax.plot(upcoming_bids['deadline'], upcoming_bids['bid_name'], marker='o', linestyle='-', color='teal', markersize=8)
            ax.xaxis.set_major_locator(mdates.DayLocator(interval=2))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
            plt.xticks(rotation=45)
            ax.grid(True, linestyle='--', linewidth=0.5)

            for index, row in upcoming_bids.iterrows():
                ax.annotate(row['bid_name'], (row['deadline'], row['bid_name']), textcoords="offset points", xytext=(0,10), ha='center', fontsize=8)

            st.pyplot(fig)
        else:
            st.info("No upcoming deadlines within the next 30 days.")


    with col2:
        st.markdown("<h3 style='color:grey;'>📊 Summary Stats</h3>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)

        with col1:

            total_bids = len(bid_data)
            st.metric(label="Total Bids", value=str(total_bids), delta=None)
            

            avg_completion_rate = bid_data['completion'].mean()
            st.metric(label="Avg Completion Rate", value=f"{avg_completion_rate:.1f}%", delta=None)

        with col2:
            most_active_industry = bid_data['industry'].mode()[0]
            st.metric(label="Most Active Industry", value=most_active_industry, delta=None)
        
            most_active_region = bid_data['region'].mode()[0]
            st.metric(label="Most Active Region", value=most_active_region, delta=None)

        st.markdown("<br>", unsafe_allow_html=True)


    st.markdown("---")

    st.markdown("<h3 style='color:grey;'>💡 Strategic Recommendations Overview</h3>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("<h4 style='color:grey;'>💪 Harnessing Unique Strengths</h4>", unsafe_allow_html=True)
        strengths = ["Expertise", "Experience", "Innovation", "Customer Service", "Project Management"]
        values = [80, 70, 90, 85, 75]  
        angles = np.linspace(0, 2 * np.pi, len(strengths), endpoint=False).tolist()

        values += values[:1]
        angles += angles[:1]

        fig, ax = plt.subplots(figsize=(5, 5), subplot_kw=dict(polar=True))
        ax.fill(angles, values, color='blue', alpha=0.25)
        ax.set_yticklabels([])
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(strengths)
        st.pyplot(fig)

    with col2:
        st.markdown("<h4 style='color:grey;'>🛡️ Effective Risk Mitigation Tactics</h4>", unsafe_allow_html=True)
        risks = ['Supply Chain', 'Compliance', 'Market', 'Technology Faults']
        strategies = [3, 4, 2, 5]  

        fig, ax = plt.subplots(figsize=(5, 4))
        ax.bar(risks, strategies, color='orange')
        ax.grid(axis='y', linestyle='--', linewidth=0.5)
        st.pyplot(fig)


    with col3:
        st.markdown("<h4 style='color:grey;'>🌱 Sustainable Practices for Success</h4>", unsafe_allow_html=True)
        sustainability_labels = ['Renewable Energy', 'Waste Reduction', 'Sustainable Materials', 'Water Conservation']
        sustainability_values = [30, 25, 20, 25]  

        fig, ax = plt.subplots(figsize=(5, 4))
        ax.pie(sustainability_values, labels=sustainability_labels, autopct='%1.1f%%', startangle=90, colors=sns.color_palette("pastel"))
        ax.axis('equal')  
        st.pyplot(fig)

    st.markdown("---")

    # 6. Forecast Section
    st.markdown("<h3 style='color:grey;'>🔍 Future Forecasts & Insights</h3>", unsafe_allow_html=True)


    col1, col2 = st.columns(2)

    with col1:
        st.markdown("<h4 style='color:grey;'>💰 Projected Financial Outlook</h4>", unsafe_allow_html=True)
        projected_months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
        projected_revenues = [10000, 12000, 15000, 13000, 16000, 17000]  # Example data
        projected_costs = [5000, 6000, 7000, 8000, 7000, 9000]
        profit_margins = np.array(projected_revenues) - np.array(projected_costs)

        fig, ax = plt.subplots(figsize=(5, 4))
        ax.plot(projected_months, projected_revenues, marker='o', label='Projected Revenues', color='blue')
        ax.plot(projected_months, projected_costs, marker='o', label='Projected Costs', color='orange')
        ax.plot(projected_months, profit_margins, marker='o', label='Profit Margins', color='green')
        ax.set_xlabel("Months", fontsize=8)
        ax.set_ylabel("Amount ($)", fontsize=8)
        ax.legend()
        ax.grid(True, linestyle='--', linewidth=0.5)
        st.pyplot(fig)

    with col2:
        st.markdown("<h4 style='color:grey;'>📅 Detailed Project Timeline</h4>", unsafe_allow_html=True)
        milestones = ['Initiation', 'Planning', 'Execution', 'Closure']
        timeline_days = [5, 15, 30, 5]  # Duration in days

        fig, ax = plt.subplots(figsize=(5, 4))
        ax.barh(milestones, timeline_days, color='skyblue')
        ax.set_xlabel("Duration (Days)", fontsize=8)
        st.pyplot(fig)


    col1, col2 = st.columns(2)

    with col1:
        st.markdown("<h4 style='color:grey;'>📈 Assessing Return on Investment (ROI)</h4>", unsafe_allow_html=True)
        roi_periods = ['Year 1', 'Year 2', 'Year 3', 'Year 4', 'Year 5']
        roi_values = [5, 10, 15, 20, 25]  
        fig, ax = plt.subplots(figsize=(3, 2)) 
        ax.bar(roi_periods, roi_values, color='coral')
        ax.set_xlabel("Investment Period", fontsize=8)  
        ax.set_ylabel("ROI (%)", fontsize=4)  
        ax.tick_params(axis='both', labelsize=4)  
        ax.grid(axis='y', linestyle='--', linewidth=0.5)
        st.pyplot(fig)

    with col2:
        st.markdown("<h4 style='color:grey;'>📊 Analyzing Customer Demand Trends</h4>", unsafe_allow_html=True)
        demand_months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
        demand_trends = [150, 180, 200, 210, 250, 300] 

        fig, ax = plt.subplots(figsize=(5, 4))
        ax.plot(demand_months, demand_trends, marker='o', color='purple', label='Customer Demand')
        ax.set_xlabel("Months", fontsize=8)
        ax.set_ylabel("Demand Units", fontsize=8)
        ax.legend()
        ax.grid(True, linestyle='--', linewidth=0.5)
        st.pyplot(fig)

    # Add a separator for better layout
    st.markdown("---")

