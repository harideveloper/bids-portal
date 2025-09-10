from datetime import datetime

bids = {
    "bid_1": {
        "bid_id": "BID001",
        "bid_name": "Project Phoenix",
        "region": "North America",
        "client_name": "Acme Corp",
        "status": "active",
        "deadline": "2024-11-20",
        "bid_owner": "Emily Chen",
        "bid_technical_owner": "John Roberts",
        "service_owner": "Grace Mitchell",
        "gtm_services": ["RAG Accelerator", "Data Insights"],
        "bid_members": ["Emily Chen", "John Roberts"],
        "bid_docs": ["Phoenix_Spec.pdf", "Phoenix_Design.docx"],
        "investory_docs": ["Phoenix_Inventory.pdf"],
        "industry": "financial services",
        "bid_amount": 150000,
        "completion": 90
    },
    "bid_2": {
        "bid_id": "BID002",
        "bid_name": "Project Atlas",
        "region": "Europe",
        "client_name": "Globex Inc.",
        "status": "active",
        "deadline": "2024-11-05",
        "bid_owner": "Sarah Lee",
        "bid_technical_owner": "James Porter",
        "service_owner": "Daniel Brooks",
        "gtm_services": ["Cloud Migration"],
        "bid_members": ["Sarah Lee", "James Porter"],
        "bid_docs": ["Atlas_Spec.pdf", "Atlas_Design.docx"],
        "investory_docs": ["Atlas_Inventory.pdf"],
        "industry": "retail",
        "bid_amount": 160000,
        "completion": 80
    },
    "bid_3": {
        "bid_id": "BID003",
        "bid_name": "Project Zenith",
        "region": "Asia Pacific",
        "client_name": "Initech",
        "status": "active",
        "deadline": "2024-11-30",
        "bid_owner": "Michael Chan",
        "bid_technical_owner": "Priya Patel",
        "service_owner": "Grace Mitchell",
        "gtm_services": ["AI Development"],
        "bid_members": ["Michael Chan", "Priya Patel"],
        "bid_docs": ["Zenith_Spec.pdf", "Zenith_Design.docx"],
        "investory_docs": ["Zenith_Inventory.pdf"],
        "industry": "retail",
        "bid_amount": 190000,
        "completion": 90
    },
    "bid_4": {
        "bid_id": "BID004",
        "bid_name": "Project Orion",
        "region": "South America",
        "client_name": "Umbrella Corp",
        "status": "submitted",
        "deadline": "2024-11-15",
        "bid_owner": "Anthony Vega",
        "bid_technical_owner": "Grace Mitchell",
        "service_owner": "John Roberts",
        "gtm_services": ["Cybersecurity"],
        "bid_members": ["Anthony Vega", "Grace Mitchell"],
        "bid_docs": ["Orion_Spec.pdf", "Orion_Design.docx"],
        "investory_docs": ["Orion_Inventory.pdf"],
        "industry": "healthcare",
        "bid_amount": 110000,
        "completion": 90
    },
    "bid_5": {
        "bid_id": "BID005",
        "bid_name": "Project Horizon",
        "region": "Africa",
        "client_name": "Wayne Enterprises",
        "status": "completed",
        "deadline": "2024-10-20",
        "bid_owner": "Rachel Adams",
        "bid_technical_owner": "Daniel Brooks",
        "service_owner": "Sarah Lee",
        "gtm_services": ["AWS Solutions"],
        "bid_members": ["Rachel Adams", "Daniel Brooks"],
        "bid_docs": ["Horizon_Spec.pdf", "Horizon_Design.docx"],
        "investory_docs": ["Horizon_Inventory.pdf"],
        "industry": "healthcare",
        "bid_amount": 90000,
        "completion": 100
    },
    "bid_6": {
        "bid_id": "BID006",
        "bid_name": "Project Voyager",
        "region": "Middle East",
        "client_name": "Stark Industries",
        "status": "active",
        "deadline": "2024-12-05",
        "bid_owner": "David Li",
        "bid_technical_owner": "Sarah Lee",
        "service_owner": "Emily Chen",
        "gtm_services": ["GCP Solutions", "Data Science"],
        "bid_members": ["David Li", "Sarah Lee"],
        "bid_docs": ["Voyager_Spec.pdf", "Voyager_Design.docx"],
        "investory_docs": ["Voyager_Inventory.pdf"],
        "industry": "travel",
        "bid_amount": 250000,
        "completion": 90
    },
    "bid_7": {
        "bid_id": "BID007",
        "bid_name": "Project Horizon II",
        "region": "Europe",
        "client_name": "Wayne Enterprises",
        "status": "submitted",
        "deadline": "2024-11-25",
        "bid_owner": "Nina Brown",
        "bid_technical_owner": "Anthony Vega",
        "service_owner": "Priya Patel",
        "gtm_services": ["Machine Learning", "Cloud Optimization"],
        "bid_members": ["Nina Brown", "Anthony Vega"],
        "bid_docs": ["HorizonII_Spec.pdf", "HorizonII_Design.docx"],
        "investory_docs": ["HorizonII_Inventory.pdf"],
        "industry": "government",
        "bid_amount": 350000,
        "completion": 85
    },
    "bid_8": {
        "bid_id": "BID008",
        "bid_name": "Project Odyssey",
        "region": "North America",
        "client_name": "Cyberdyne Systems",
        "status": "active",
        "deadline": "2024-11-15",
        "bid_owner": "Evelyn Thompson",
        "bid_technical_owner": "James Porter",
        "service_owner": "Daniel Brooks",
        "gtm_services": ["Digital Transformation"],
        "bid_members": ["Evelyn Thompson", "James Porter"],
        "bid_docs": ["Odyssey_Spec.pdf", "Odyssey_Design.docx"],
        "investory_docs": ["Odyssey_Inventory.pdf"],
        "industry": "government",
        "bid_amount": 450000,
        "completion": 90
    }
}

client_names = ["Acme Corp", "Globex Inc.", "Initech", "Umbrella Corp", "Wayne Enterprises", "Cyberdyne Systems"]
bid_owners = ["Emily Chen", "Sarah Lee", "Michael Chan", "Anthony Vega", "Rachel Adams", "Nina Brown", "Oliver Smith", "Isabella Johnson", "Liam Martinez", "Sophia Clark"]
bid_technical_owners = ["James Wilson", "Ava Taylor", "Benjamin Harris", "Mia Lewis", "Lucas Walker", "Chloe Hall", "Alexander Young", "Amelia Allen", "Ethan King", "Charlotte Wright"]
service_owners = ["Jacob Scott", "Ella Green", "Daniel Adams", "Grace Thompson", "Matthew Hill", "Scarlett Martinez", "Henry Nelson", "Zoe Carter", "Noah Mitchell", "Lily Perez"]
team_members = ["Ryan Turner", "Aria Rodriguez", "Isaac Lewis", "Nora Lee", "Samuel White", "Victoria King", "Matthew Davis", "Sophie Gonzalez", "Jackson Taylor", "Madison Harris"]
industries = ["Financial services", "Retail", "Healthcare", "Government", "Technology", "Sports", "Investments"]
regions = ["North America", "Europe", "Asia Pacific", "South America", "Africa", "Middle East"]
gtm_services_list = ["RAG Accelerator", "Data Insights", "Cloud Migration", "AI Development", "Cybersecurity", "AWS Solutions", "GCP Solutions", "Digital Transformation"]

recommended_docs = {
    "Financial services": ["Financial_Report_Template.pdf", "Investment_Proposal.docx"],
    "Retail": ["Marketing_Strategy.docx", "Sales_Report_Template.xlsx"],
    "Healthcare": ["Patient_Care_Guide.pdf", "Healthcare_Proposal_Template.docx"],
    "Government": ["RFP_Response_Template.docx", "Policy_Analysis_Report.pdf"],
    "Technology": ["Tech_Specifications.docx", "Project_Proposal_Template.docx"],
    "Sports": ["Event_Proposal_Template.docx", "Sponsorship_Agreement.docx"],
    "Investments": ["Investment_Analysis_Template.xlsx", "Risk_Assessment_Report.docx"]
}

case_studies = {
    "Financial services": ["Case_Study_Banking_Innovation.pdf", "Fintech_Success_Story.docx"],
    "Retail": ["Ecommerce_Growth_Study.docx", "Brick_And_Mortar_Redesign_Case_Study.pdf"],
    "Healthcare": ["Telehealth_Implementation_Case_Study.pdf", "Healthcare_Quality_Improvement.docx"],
    "Government": ["Smart_City_Initiatives_Case_Study.pdf", "Public_Sector_Transformation_Case_Study.docx"],
    "Technology": ["Cloud_Migration_Case_Study.pdf", "AI_Implementation_Success_Story.docx"],
    "Sports": ["Sports_Tech_Innovation_Case_Study.pdf", "Fan_Engagement_Case_Study.docx"],
    "Investments": ["Investment_Strategy_Case_Study.pdf", "Venture_Capital_Success_Story.docx"]
}

