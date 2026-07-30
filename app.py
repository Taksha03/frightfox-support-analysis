import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ─── PAGE CONFIGURATION ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Support Analytics Pro",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── CUSTOM CSS (SAAS STYLING) ─────────────────────────────────────────────────
st.markdown("""
<style>
    /* Main background and font */
    .stApp {
        background-color: #F8F9FA;
    }
    
    /* KPI Cards */
    div[data-testid="metric-container"] {
        background-color: #FFFFFF;
        border: 1px solid #E0E4E8;
        padding: 5% 5% 5% 10%;
        border-radius: 10px;
        box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.05);
        transition: transform 0.2s ease-in-out;
    }
    div[data-testid="metric-container"]:hover {
        transform: translateY(-5px);
        box-shadow: 0px 8px 15px rgba(0, 0, 0, 0.1);
    }
    /* Force text color on metrics for compatibility with dark/light themes */
    div[data-testid="metric-container"] label, 
    div[data-testid="metric-container"] div, 
    div[data-testid="metric-container"] p, 
    div[data-testid="stMetricLabel"], 
    div[data-testid="stMetricValue"] {
        color: #1E293B !important;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #1E293B;
        font-weight: 700;
    }
    
    /* Insights Panel Box */
    .insight-box {
        background-color: #EFF6FF;
        border-left: 5px solid #3B82F6;
        padding: 15px;
        border-radius: 5px;
        margin-top: 10px;
        margin-bottom: 20px;
        color: #1E293B;
        font-size: 0.95rem;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E0E4E8;
    }
</style>
""", unsafe_allow_html=True)


# ─── DATA LOADING & CLEANING ───────────────────────────────────────────────────
@st.cache_data
def load_and_clean_data():
    df = pd.read_csv("data/customer_tickets.csv")
    
    df_clean = df.drop_duplicates(subset='ticket_id', keep='first').copy()
    df_clean['created_date'] = pd.to_datetime(df_clean['created_date'], errors='coerce')
    df_clean['resolved_date'] = pd.to_datetime(df_clean['resolved_date'], errors='coerce')
    df_clean = df_clean[(df_clean['resolution_time_hours'] >= 0) | (df_clean['resolution_time_hours'].isna())]
    df_clean['sla_breached'] = df_clean['sla_breached'].map({'Yes': True, 'No': False})
    
    return df_clean

# Load data
df = load_and_clean_data()

# ─── SIDEBAR FILTERS ───────────────────────────────────────────────────────────
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/4233/4233830.png", width=50)
st.sidebar.title("Filters")
st.sidebar.markdown("Use these filters to drill down into specific segments.")

# Filter Widgets
selected_region = st.sidebar.multiselect("Region", options=df['region'].unique(), default=df['region'].unique())
selected_category = st.sidebar.multiselect("Category", options=df['category'].unique(), default=df['category'].unique())
selected_priority = st.sidebar.multiselect("Priority", options=df['priority'].unique(), default=df['priority'].unique())
selected_agent = st.sidebar.multiselect("Agent", options=sorted(df['agent_id'].unique()), default=sorted(df['agent_id'].unique()))

# Apply Filters
filtered_df = df[
    (df['region'].isin(selected_region)) &
    (df['category'].isin(selected_category)) &
    (df['priority'].isin(selected_priority)) &
    (df['agent_id'].isin(selected_agent))
]

# ─── DASHBOARD HEADER ──────────────────────────────────────────────────────────
st.title("⚡ Support Operations Hub")
st.markdown("""
<div style='font-size: 1.1rem; color: #475569; margin-bottom: 20px;'>
    Executive Overview of Ticket Volumes, SLA Adherence, and Agent Performance.
</div>
""", unsafe_allow_html=True)

# ─── KPI CARDS ─────────────────────────────────────────────────────────────────
kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

total_tickets = len(filtered_df)
sla_breach_pct = (filtered_df['sla_breached'].mean() * 100) if total_tickets > 0 else 0
avg_res_time = filtered_df['resolution_time_hours'].mean()
avg_csat = filtered_df['csat_score'].mean()
reopened_count = len(filtered_df[filtered_df['status'] == 'Reopened'])

kpi1.metric("Total Tickets", f"{total_tickets:,}")
kpi2.metric("SLA Breach Rate", f"{sla_breach_pct:.1f}%")
kpi3.metric("Avg Resolution Time", f"{avg_res_time:.1f} hrs")
kpi4.metric("Average CSAT", f"{avg_csat:.2f} / 5.0")
kpi5.metric("Reopened Tickets", f"{reopened_count:,}")

st.markdown("<hr style='border-top: 1px solid #E0E4E8; margin: 30px 0;'>", unsafe_allow_html=True)

# ─── ROW 1: AGENT PERFORMANCE & PRIORITY DEVIATION ────────────────────────────
row1_col1, row1_col2 = st.columns([6, 4])

with row1_col1:
    st.subheader("Agent Performance (SLA Breach Rate)")
    agent_sla = filtered_df.groupby('agent_id')['sla_breached'].mean().mul(100).reset_index().sort_values('sla_breached', ascending=False)
    
    fig1 = px.bar(
        agent_sla, x='agent_id', y='sla_breached', 
        color='sla_breached', color_continuous_scale='Reds',
        labels={'agent_id': 'Agent', 'sla_breached': 'SLA Breach Rate (%)'}
    )
    fig1.update_layout(template='plotly_white', font=dict(color='#1E293B'), plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=30, b=0))
    st.plotly_chart(fig1, use_container_width=True, theme=None)
    
    st.markdown("""
    <div class='insight-box'>
        <strong>💡 Key Insight:</strong> AGENT_07 is severely underperforming with an SLA breach rate exceeding 91%, heavily skewing overall operations.
    </div>
    """, unsafe_allow_html=True)

with row1_col2:
    st.subheader("Resolution Time by Priority")
    fig2 = px.box(
        filtered_df[filtered_df['resolution_time_hours'] < 300], 
        x='priority', y='resolution_time_hours', color='priority',
        category_orders={"priority": ["Critical", "High", "Medium", "Low"]},
        color_discrete_sequence=['#EF4444', '#F97316', '#3B82F6', '#10B981'],
        labels={'priority': 'Priority', 'resolution_time_hours': 'Hours'}
    )
    fig2.update_layout(template='plotly_white', font=dict(color='#1E293B'), plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=30, b=0), showlegend=False)
    st.plotly_chart(fig2, use_container_width=True, theme=None)
    
    st.markdown("""
    <div class='insight-box'>
        <strong>💡 Key Insight:</strong> Priority levels function properly at the median, but 'High' priority suffers from extreme outliers driven by rogue agents.
    </div>
    """, unsafe_allow_html=True)

# ─── ROW 2: CATEGORY & REGION SLA ─────────────────────────────────────────────
st.markdown("<hr style='border-top: 1px solid #E0E4E8; margin: 30px 0;'>", unsafe_allow_html=True)
row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.subheader("SLA Breach by Region")
    region_sla = filtered_df.groupby('region')['sla_breached'].mean().mul(100).reset_index().sort_values('sla_breached', ascending=False)
    
    fig3 = px.bar(
        region_sla, y='region', x='sla_breached', orientation='h',
        color='sla_breached', color_continuous_scale='Blues',
        labels={'region': 'Region', 'sla_breached': 'SLA Breach Rate (%)'}
    )
    fig3.update_layout(template='plotly_white', font=dict(color='#1E293B'), plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=30, b=0))
    st.plotly_chart(fig3, use_container_width=True, theme=None)
    
    st.markdown("""
    <div class='insight-box'>
        <strong>💡 Key Insight:</strong> SLA breaches are systemic. No single region performs significantly better than the rest (all ~63-66%).
    </div>
    """, unsafe_allow_html=True)

with row2_col2:
    st.subheader("SLA Breach by Category")
    cat_sla = filtered_df.groupby('category')['sla_breached'].mean().mul(100).reset_index().sort_values('sla_breached', ascending=False)
    
    fig4 = px.bar(
        cat_sla, y='category', x='sla_breached', orientation='h',
        color='sla_breached', color_continuous_scale='Purples',
        labels={'category': 'Ticket Category', 'sla_breached': 'SLA Breach Rate (%)'}
    )
    fig4.update_layout(template='plotly_white', font=dict(color='#1E293B'), plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=30, b=0))
    st.plotly_chart(fig4, use_container_width=True, theme=None)
    
    st.markdown("""
    <div class='insight-box'>
        <strong>💡 Key Insight:</strong> Similarly, all categories suffer equal breach rates, proving the failure is a systemic capacity issue, not a specific ticket type issue.
    </div>
    """, unsafe_allow_html=True)

# ─── ROW 3: CSAT & REOPENED CUSTOMERS ──────────────────────────────────────────
st.markdown("<hr style='border-top: 1px solid #E0E4E8; margin: 30px 0;'>", unsafe_allow_html=True)
row3_col1, row3_col2 = st.columns(2)

with row3_col1:
    st.subheader("Top Customers (By Reopened Tickets)")
    reopened = filtered_df[filtered_df['status'] == 'Reopened']
    top_cust = reopened['customer_id'].value_counts().head(5).reset_index()
    top_cust.columns = ['customer_id', 'count']
    
    fig5 = px.pie(
        top_cust, values='count', names='customer_id', hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig5.update_layout(template='plotly_white', font=dict(color='#1E293B'), margin=dict(l=0, r=0, t=30, b=0))
    st.plotly_chart(fig5, use_container_width=True, theme=None)
    
    st.markdown("""
    <div class='insight-box'>
        <strong>💡 Key Insight:</strong> Customers like CUST_084 and CUST_126 experience high reopens across multiple agents, signaling complex account-level issues.
    </div>
    """, unsafe_allow_html=True)

with row3_col2:
    st.subheader("CSAT Score Distribution")
    csat_dist = filtered_df['csat_score'].value_counts().reset_index()
    csat_dist.columns = ['csat_score', 'count']
    csat_dist = csat_dist.sort_values('csat_score')
    
    fig6 = px.bar(
        csat_dist, x='csat_score', y='count',
        color='csat_score', color_continuous_scale='Viridis',
        labels={'csat_score': 'CSAT Rating (1-5)', 'count': 'Number of Tickets'}
    )
    fig6.update_layout(template='plotly_white', font=dict(color='#1E293B'), plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=30, b=0))
    st.plotly_chart(fig6, use_container_width=True, theme=None)
    
    st.markdown("""
    <div class='insight-box'>
        <strong>💡 Key Insight:</strong> While overall satisfaction leans positive (4s and 5s), there is a distinct block of ~450 highly dissatisfied (1-2) interactions requiring audit.
    </div>
    """, unsafe_allow_html=True)
