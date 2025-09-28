import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# Configure page
st.set_page_config(
    page_title="AI-Powered Procurement Automation",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
.main-header {
    font-size: 3rem;
    color: #1f77b4;
    text-align: center;
    margin-bottom: 2rem;
    font-weight: bold;
}

.metric-card {
    background: linear-gradient(45deg, #f0f2f6, #ffffff);
    padding: 1rem;
    border-radius: 10px;
    border-left: 4px solid #1f77b4;
    margin: 0.5rem 0;
}

.success-metric {
    background: linear-gradient(45deg, #d4edda, #f8fff9);
    border-left: 4px solid #28a745;
}

.warning-metric {
    background: linear-gradient(45deg, #fff3cd, #fffef7);
    border-left: 4px solid #ffc107;
}

.sidebar-header {
    font-size: 1.5rem;
    color: #1f77b4;
    font-weight: bold;
    margin-bottom: 1rem;
}

.status-approved {
    color: #28a745;
    font-weight: bold;
}

.status-pending {
    color: #ffc107;
    font-weight: bold;
}

.status-rejected {
    color: #dc3545;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

class ProcurementDashboard:
    def __init__(self):
        self.data_path = "c:/Learnings_2025/PR_TO_PO/outputs"
        self.load_data()
    
    def load_data(self):
        """Load all data files"""
        try:
            # Load performance metrics
            with open(os.path.join(self.data_path, 'performance_metrics.json'), 'r') as f:
                self.performance_metrics = json.load(f)
            
            # Load vendor database
            self.vendors_df = pd.read_csv(os.path.join(self.data_path, 'vendor_database.csv'))
            
            # Load material categories
            self.materials_df = pd.read_csv(os.path.join(self.data_path, 'material_categories.csv'))
            
            # Load BOM data
            self.bom_df = pd.read_csv(os.path.join(self.data_path, 'bom_data.csv'))
            
            # Load processed PRs
            with open(os.path.join(self.data_path, 'processed_prs.json'), 'r') as f:
                self.prs_data = json.load(f)
            
            # Load RFQ packages
            with open(os.path.join(self.data_path, 'rfq_packages.json'), 'r') as f:
                self.rfq_data = json.load(f)
            
            # Load generated POs
            with open(os.path.join(self.data_path, 'generated_pos.json'), 'r') as f:
                self.pos_data = json.load(f)
            
            # Load cleaned PR data
            self.pr_df = pd.read_csv(os.path.join(self.data_path, 'cleaned_pr_data.csv'))
            
            st.success("✅ All data loaded successfully!")
            
        except Exception as e:
            st.error(f"❌ Error loading data: {e}")
            # Create sample data if files don't exist
            self.create_sample_data()
    
    def create_sample_data(self):
        """Create sample data for demo purposes"""
        st.warning("⚠️ Using sample data for demonstration")
        
        self.performance_metrics = {
            'automation_performance': {
                'total_prs_processed': 3,
                'total_rfqs_generated': 3,
                'total_quotations_received': 9,
                'total_pos_generated': 3,
                'time_savings_percentage': 70.0
            },
            'financial_performance': {
                'total_pr_value': 587530.52,
                'total_po_value': 325817.22,
                'cost_savings_achieved': 173838.11
            },
            'quality_metrics': {
                'ai_parsing_accuracy': 93.1,
                'compliance_score': 88.7,
                'approval_rate': 100.0
            }
        }
        
        # Sample vendor data
        self.vendors_df = pd.DataFrame({
            'Vendor_Name': ['Industrial Parts Co', 'Bought Out Solutions', 'Component Suppliers Ltd'],
            'Category_Specialization': ['Machining', 'Bought Out', 'Bought Out'],
            'Rating': [4.2, 4.5, 3.8],
            'Active_Status': ['Active', 'Active', 'Active']
        })

def main():
    dashboard = ProcurementDashboard()
    
    # Main header
    st.markdown('<h1 class="main-header">🚀 AI-Powered Procurement Automation Dashboard</h1>', 
                unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.markdown('<div class="sidebar-header">📋 Navigation</div>', 
                       unsafe_allow_html=True)
    
    page = st.sidebar.selectbox(
        "Select Dashboard Page",
        [
            "🏠 Overview Dashboard",
            "📊 Performance Analytics", 
            "📄 Purchase Requests",
            "📋 RFQ Management",
            "💰 Quotation Analysis",
            "🛒 Purchase Orders",
            "🏢 Vendor Management",
            "⚙️ System Configuration"
        ]
    )
    
    # Page routing
    if page == "🏠 Overview Dashboard":
        show_overview_dashboard(dashboard)
    elif page == "📊 Performance Analytics":
        show_performance_analytics(dashboard)
    elif page == "📄 Purchase Requests":
        show_purchase_requests(dashboard)
    elif page == "📋 RFQ Management":
        show_rfq_management(dashboard)
    elif page == "💰 Quotation Analysis":
        show_quotation_analysis(dashboard)
    elif page == "🛒 Purchase Orders":
        show_purchase_orders(dashboard)
    elif page == "🏢 Vendor Management":
        show_vendor_management(dashboard)
    elif page == "⚙️ System Configuration":
        show_system_configuration(dashboard)

def show_overview_dashboard(dashboard):
    """Main overview dashboard"""
    st.header("📊 System Overview")
    
    # Key metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card success-metric">', unsafe_allow_html=True)
        st.metric(
            label="PRs Processed",
            value=dashboard.performance_metrics['automation_performance']['total_prs_processed'],
            delta="+100%"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card success-metric">', unsafe_allow_html=True)
        st.metric(
            label="RFQs Generated", 
            value=dashboard.performance_metrics['automation_performance']['total_rfqs_generated'],
            delta="+200%"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card success-metric">', unsafe_allow_html=True)
        st.metric(
            label="POs Created",
            value=dashboard.performance_metrics['automation_performance']['total_pos_generated'],
            delta="+150%"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card warning-metric">', unsafe_allow_html=True)
        st.metric(
            label="Time Savings",
            value=f"{dashboard.performance_metrics['automation_performance']['time_savings_percentage']:.1f}%",
            delta="vs Traditional Process"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Charts row
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Process Volume Overview")
        
        # Process volume chart
        process_data = {
            'Process': ['PRs', 'RFQs', 'Quotations', 'POs'],
            'Count': [
                dashboard.performance_metrics['automation_performance']['total_prs_processed'],
                dashboard.performance_metrics['automation_performance']['total_rfqs_generated'],
                dashboard.performance_metrics['automation_performance']['total_quotations_received'],
                dashboard.performance_metrics['automation_performance']['total_pos_generated']
            ]
        }
        
        fig = px.bar(
            process_data, 
            x='Process', 
            y='Count',
            title="Procurement Process Flow",
            color='Count',
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("💰 Financial Impact")
        
        # Financial metrics
        financial_data = {
            'Metric': ['Total PR Value', 'Total PO Value', 'Cost Savings'],
            'Amount': [
                dashboard.performance_metrics['financial_performance']['total_pr_value'],
                dashboard.performance_metrics['financial_performance']['total_po_value'],
                dashboard.performance_metrics['financial_performance']['cost_savings_achieved']
            ]
        }
        
        fig = px.pie(
            financial_data,
            values='Amount',
            names='Metric',
            title="Financial Breakdown"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Recent activity
    st.subheader("🕐 Recent Activity")
    
    activities = [
        {"Time": "2 mins ago", "Activity": "PO202509270003 approved and sent to vendor", "Status": "✅"},
        {"Time": "5 mins ago", "Activity": "Quotation analysis completed for RFQ20250927001", "Status": "📊"},
        {"Time": "10 mins ago", "Activity": "RFQ distributed to 3 vendors", "Status": "📧"},
        {"Time": "15 mins ago", "Activity": "PR1330 created from BOM001", "Status": "📄"},
        {"Time": "20 mins ago", "Activity": "AI analysis completed with 93.1% accuracy", "Status": "🤖"}
    ]
    
    activity_df = pd.DataFrame(activities)
    st.dataframe(activity_df, use_container_width=True, hide_index=True)

def show_performance_analytics(dashboard):
    """Performance analytics page"""
    st.header("📊 Performance Analytics")
    
    # Performance metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("⚡ Efficiency Metrics")
        st.metric("AI Parsing Accuracy", f"{dashboard.performance_metrics['quality_metrics']['ai_parsing_accuracy']:.1f}%")
        st.metric("Compliance Score", f"{dashboard.performance_metrics['quality_metrics']['compliance_score']:.1f}%")
        st.metric("Approval Rate", f"{dashboard.performance_metrics['quality_metrics']['approval_rate']:.1f}%")
    
    with col2:
        st.subheader("💰 Financial Impact")
        st.metric("Total PR Value", f"₹{dashboard.performance_metrics['financial_performance']['total_pr_value']:,.2f}")
        st.metric("Total PO Value", f"₹{dashboard.performance_metrics['financial_performance']['total_po_value']:,.2f}")
        st.metric("Cost Savings", f"₹{dashboard.performance_metrics['financial_performance']['cost_savings_achieved']:,.2f}")
    
    with col3:
        st.subheader("🎯 Process Metrics")
        st.metric("PRs Processed", dashboard.performance_metrics['automation_performance']['total_prs_processed'])
        st.metric("RFQs Generated", dashboard.performance_metrics['automation_performance']['total_rfqs_generated'])
        st.metric("POs Created", dashboard.performance_metrics['automation_performance']['total_pos_generated'])
    
    # Time savings visualization
    st.subheader("⏱️ Cycle Time Comparison")
    
    time_data = {
        'Process': ['Traditional Process', 'AI-Automated Process'],
        'Time (Hours)': [360, 108],  # 15 days vs 4.5 days
        'Improvement': ['Baseline', '70% Faster']
    }
    
    fig = go.Figure(data=[
        go.Bar(name='Cycle Time', x=time_data['Process'], y=time_data['Time (Hours)'],
               marker_color=['#ff7f7f', '#90ee90'])
    ])
    
    fig.update_layout(
        title='Procurement Cycle Time Comparison',
        yaxis_title='Hours',
        xaxis_title='Process Type'
    )
    
    st.plotly_chart(fig, use_container_width=True)

def show_purchase_requests(dashboard):
    """Purchase requests management page"""
    st.header("📄 Purchase Request Management")
    
    # PR creation form
    with st.expander("➕ Create New Purchase Request", expanded=False):
        col1, col2 = st.columns(2)
        
        with col1:
            pr_number = st.text_input("PR Number", value=f"PR{datetime.now().strftime('%Y%m%d')}001")
            department = st.selectbox("Department", ["Production", "Maintenance", "Quality", "Engineering"])
            priority = st.selectbox("Priority", ["High", "Medium", "Low"])
        
        with col2:
            requestor = st.text_input("Requestor", value="User_01")
            required_date = st.date_input("Required Date", value=datetime.now() + timedelta(days=30))
            project_code = st.text_input("Project Code", value="PRJ01")
        
        if st.button("Create PR", type="primary"):
            st.success(f"✅ Purchase Request {pr_number} created successfully!")
    
    # Existing PRs
    st.subheader("📋 Existing Purchase Requests")
    
    # Sample PR data
    if hasattr(dashboard, 'pr_df') and not dashboard.pr_df.empty:
        pr_display = dashboard.pr_df.head(10).copy()
        pr_display['Total_Value'] = pr_display['Total_Value'].apply(lambda x: f"₹{x:,.2f}")
        st.dataframe(pr_display, use_container_width=True)
    else:
        sample_prs = pd.DataFrame({
            'PR_Number': ['PR001', 'PR002', 'PR003'],
            'Department': ['Production', 'Maintenance', 'Quality'],
            'Status': ['Approved', 'Pending', 'In Progress'],
            'Priority': ['High', 'Medium', 'Low'],
            'Total_Value': ['₹50,000', '₹25,000', '₹75,000'],
            'Created_Date': ['2025-09-25', '2025-09-26', '2025-09-27']
        })
        st.dataframe(sample_prs, use_container_width=True, hide_index=True)

def show_rfq_management(dashboard):
    """RFQ management page"""
    st.header("📋 RFQ Management")
    
    # RFQ generation
    with st.expander("📤 Generate New RFQ", expanded=False):
        col1, col2 = st.columns(2)
        
        with col1:
            selected_pr = st.selectbox("Select PR", ["PR001", "PR002", "PR003"])
            material_category = st.selectbox("Material Category", 
                                           ["Machining", "Raw Material", "Electrical", "Hardware"])
        
        with col2:
            submission_deadline = st.date_input("Submission Deadline", 
                                              value=datetime.now() + timedelta(days=7))
            vendor_count = st.number_input("Number of Vendors", min_value=1, max_value=10, value=3)
        
        if st.button("Generate RFQ", type="primary"):
            st.success(f"✅ RFQ generated and sent to {vendor_count} vendors!")
    
    # Active RFQs
    st.subheader("📊 Active RFQs")
    
    rfq_data = pd.DataFrame({
        'RFQ_ID': ['RFQ20250927001', 'RFQ20250927002', 'RFQ20250927003'],
        'PR_Number': ['PR001', 'PR002', 'PR003'],
        'Vendors_Contacted': [3, 3, 3],
        'Responses_Received': [2, 3, 1],
        'Status': ['Open', 'Under Review', 'Pending'],
        'Deadline': ['2025-10-04', '2025-10-05', '2025-10-06']
    })
    
    st.dataframe(rfq_data, use_container_width=True, hide_index=True)
    
    # RFQ analytics
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Response Rate")
        response_rate = (rfq_data['Responses_Received'].sum() / 
                        (rfq_data['Vendors_Contacted'].sum())) * 100
        st.metric("Overall Response Rate", f"{response_rate:.1f}%")
    
    with col2:
        st.subheader("⏰ Average Response Time")
        st.metric("Avg Response Time", "2.3 days")

def show_quotation_analysis(dashboard):
    """Quotation analysis page"""
    st.header("💰 Quotation Analysis")
    
    # Quotation upload
    with st.expander("📤 Upload New Quotation", expanded=False):
        col1, col2 = st.columns(2)
        
        with col1:
            rfq_id = st.selectbox("RFQ ID", ["RFQ20250927001", "RFQ20250927002", "RFQ20250927003"])
            vendor_name = st.selectbox("Vendor", ["Industrial Parts Co", "Bought Out Solutions", "Component Suppliers Ltd"])
        
        with col2:
            uploaded_file = st.file_uploader("Upload Quotation", type=['pdf', 'xlsx', 'csv'])
            
        if st.button("Process Quotation", type="primary"):
            st.success("✅ Quotation processed with AI analysis!")
    
    # Quotation comparison
    st.subheader("📊 Quotation Comparison")
    
    quotation_data = pd.DataFrame({
        'Vendor': ['Industrial Parts Co', 'Bought Out Solutions', 'Component Suppliers Ltd'],
        'Total_Value': [175459.15, 248609.56, 199186.12],
        'Compliance_Score': [87.9, 93.7, 83.5],
        'Delivery_Days': [30, 25, 35],
        'Overall_Score': [85.2, 91.4, 78.3],
        'Rank': [2, 1, 3]
    })
    
    # Style the dataframe
    def highlight_best(row):
        if row['Rank'] == 1:
            return ['background-color: #d4edda'] * len(row)
        elif row['Rank'] == 2:
            return ['background-color: #fff3cd'] * len(row)
        else:
            return [''] * len(row)
    
    styled_quotations = quotation_data.style.apply(highlight_best, axis=1)
    st.dataframe(styled_quotations, use_container_width=True, hide_index=True)
    
    # AI Analysis insights
    st.subheader("🤖 AI Analysis Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("💡 **Best Value**: Bought Out Solutions offers the best overall score with high compliance")
        st.warning("⚠️ **Price Alert**: 41.7% price variance detected - negotiation opportunity available")
    
    with col2:
        st.success("✅ **Quality Check**: All quotations meet minimum compliance requirements")
        st.info("📅 **Delivery**: Average delivery time is 30 days across all vendors")

def show_purchase_orders(dashboard):
    """Purchase orders management page"""
    st.header("🛒 Purchase Order Management")
    
    # PO creation
    with st.expander("➕ Create Purchase Order", expanded=False):
        col1, col2 = st.columns(2)
        
        with col1:
            selected_quotation = st.selectbox("Select Winning Quotation", 
                                            ["Bought Out Solutions - ₹248,609", 
                                             "Industrial Parts Co - ₹175,459"])
            po_number = st.text_input("PO Number", value=f"PO{datetime.now().strftime('%Y%m%d')}001")
        
        with col2:
            delivery_date = st.date_input("Expected Delivery", 
                                        value=datetime.now() + timedelta(days=30))
            payment_terms = st.selectbox("Payment Terms", ["30 Days", "45 Days", "60 Days"])
        
        if st.button("Generate PO", type="primary"):
            st.success(f"✅ Purchase Order {po_number} generated and sent for approval!")
    
    # PO status
    st.subheader("📋 Purchase Order Status")
    
    po_data = pd.DataFrame({
        'PO_Number': ['PO202509270001', 'PO202509270002', 'PO202509270003'],
        'Vendor': ['Industrial Parts Co', 'Bought Out Solutions', 'Industrial Parts Co'],
        'Total_Value': ['₹175,459.15', '₹22,639.01', '₹127,719.06'],
        'Status': ['Fully Approved', 'Fully Approved', 'Fully Approved'],
        'Items': [3, 3, 3],
        'Creation_Date': ['2025-09-27', '2025-09-27', '2025-09-27']
    })
    
    # Color code status
    def color_status(val):
        if val == 'Fully Approved':
            return 'color: green; font-weight: bold'
        elif val == 'Pending Approval':
            return 'color: orange; font-weight: bold'
        else:
            return 'color: red; font-weight: bold'
    
    styled_po = po_data.style.applymap(color_status, subset=['Status'])
    st.dataframe(styled_po, use_container_width=True, hide_index=True)
    
    # PO analytics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total POs", len(po_data))
    
    with col2:
        approved_pos = len(po_data[po_data['Status'] == 'Fully Approved'])
        st.metric("Approved POs", approved_pos)
    
    with col3:
        total_value = "₹325,817.22"
        st.metric("Total PO Value", total_value)

def show_vendor_management(dashboard):
    """Vendor management page"""
    st.header("🏢 Vendor Management")
    
    # Vendor registration
    with st.expander("➕ Register New Vendor", expanded=False):
        col1, col2 = st.columns(2)
        
        with col1:
            vendor_name = st.text_input("Vendor Name")
            contact_person = st.text_input("Contact Person")
            email = st.text_input("Email Address")
        
        with col2:
            phone = st.text_input("Phone Number")
            category = st.selectbox("Specialization", 
                                  ["Machining", "Raw Material", "Electrical", "Hardware", "Bought Out"])
            rating = st.slider("Initial Rating", 1.0, 5.0, 3.5, 0.1)
        
        if st.button("Register Vendor", type="primary"):
            st.success(f"✅ Vendor {vendor_name} registered successfully!")
    
    # Vendor list
    st.subheader("📋 Registered Vendors")
    
    if hasattr(dashboard, 'vendors_df') and not dashboard.vendors_df.empty:
        vendor_display = dashboard.vendors_df.copy()
        vendor_display['Rating'] = vendor_display['Rating'].apply(lambda x: f"{x:.1f}⭐")
        st.dataframe(vendor_display, use_container_width=True, hide_index=True)
    
    # Vendor performance
    st.subheader("📊 Vendor Performance Analysis")
    
    vendor_performance = pd.DataFrame({
        'Vendor': ['Industrial Parts Co', 'Bought Out Solutions', 'Component Suppliers Ltd'],
        'Orders_Completed': [15, 22, 8],
        'On_Time_Delivery': [95, 98, 87],
        'Quality_Score': [92, 96, 85],
        'Overall_Rating': [4.2, 4.5, 3.8]
    })
    
    # Performance chart
    fig = px.scatter(vendor_performance, 
                    x='On_Time_Delivery', 
                    y='Quality_Score',
                    size='Orders_Completed',
                    hover_name='Vendor',
                    title='Vendor Performance Matrix')
    
    st.plotly_chart(fig, use_container_width=True)

def show_system_configuration(dashboard):
    """System configuration page"""
    st.header("⚙️ System Configuration")
    
    # AI Configuration
    st.subheader("🤖 AI Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        ai_confidence = st.slider("AI Parsing Confidence Threshold", 0.5, 1.0, 0.85, 0.05)
        compliance_threshold = st.slider("Compliance Score Threshold", 50, 100, 80, 5)
    
    with col2:
        auto_approval_limit = st.number_input("Auto-Approval Limit (₹)", 0, 100000, 50000, 5000)
        negotiation_threshold = st.slider("Price Variance for Negotiation (%)", 5, 50, 15, 5)
    
    # Email Configuration
    st.subheader("📧 Email Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        smtp_server = st.text_input("SMTP Server", value="smtp.company.com")
        smtp_port = st.number_input("SMTP Port", 1, 9999, 587)
    
    with col2:
        email_username = st.text_input("Email Username", value="procurement@company.com")
        enable_notifications = st.checkbox("Enable Email Notifications", value=True)
    
    # Workflow Configuration
    st.subheader("🔄 Workflow Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        rfq_response_days = st.number_input("RFQ Response Days", 1, 30, 7)
        max_vendors_per_rfq = st.number_input("Max Vendors per RFQ", 1, 20, 5)
    
    with col2:
        auto_po_generation = st.checkbox("Enable Auto PO Generation", value=True)
        require_manager_approval = st.checkbox("Require Manager Approval", value=True)
    
    # Save configuration
    if st.button("💾 Save Configuration", type="primary"):
        st.success("✅ Configuration saved successfully!")
        st.balloons()

if __name__ == "__main__":
    main()
