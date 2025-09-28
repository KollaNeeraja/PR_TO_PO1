# 🚀 AI-Powered Procurement Automation - Web Frontend

A modern, interactive web dashboard for the AI-Powered Procurement Automation System built with Streamlit.

## 📋 Features

### 🏠 Overview Dashboard
- **Real-time Metrics**: Live tracking of PRs, RFQs, POs, and performance indicators
- **Financial Impact**: Cost savings, budget analysis, and ROI visualization
- **Process Flow**: Visual representation of procurement workflow
- **Recent Activity**: Live feed of system activities and updates

### 📊 Performance Analytics
- **AI Performance**: Parsing accuracy, compliance scores, and approval rates
- **Time Savings**: Cycle time comparison between traditional and AI-automated processes
- **Financial Metrics**: Cost analysis, savings tracking, and budget optimization
- **Quality Indicators**: System reliability and process effectiveness metrics

### 📄 Purchase Request Management
- **Create New PRs**: Interactive form for submitting purchase requests
- **PR Tracking**: Status monitoring and progress visualization
- **Department Analytics**: Department-wise PR analysis and trends
- **Priority Management**: Urgent, normal, and low priority categorization

### 📋 RFQ Management
- **RFQ Generation**: Automated RFQ creation from approved PRs
- **Vendor Distribution**: Multi-vendor RFQ broadcasting system
- **Response Tracking**: Real-time quotation receipt monitoring
- **Deadline Management**: Automated reminders and deadline tracking

### 💰 Quotation Analysis
- **AI-Powered Analysis**: Intelligent quotation comparison and scoring
- **Compliance Checking**: Automated specification verification
- **Price Comparison**: Multi-vendor price analysis and negotiation insights
- **Recommendation Engine**: AI-driven vendor selection recommendations

### 🛒 Purchase Order Management
- **PO Generation**: Automated PO creation from winning quotations
- **Approval Workflow**: Multi-level approval process management
- **Status Tracking**: Real-time PO status and delivery monitoring
- **Document Management**: PO document generation and distribution

### 🏢 Vendor Management
- **Vendor Registration**: New vendor onboarding system
- **Performance Analytics**: Vendor scoring and performance tracking
- **Category Management**: Vendor specialization and capability mapping
- **Relationship Management**: Communication history and rating system

### ⚙️ System Configuration
- **AI Settings**: Confidence thresholds and automation parameters
- **Workflow Configuration**: Process rules and approval limits
- **Email Integration**: SMTP configuration and notification settings
- **Security Settings**: User permissions and access control

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Web browser (Chrome, Firefox, Safari, Edge)

### Quick Start (Windows)

1. **Double-click the batch file:**
   ```
   start_dashboard.bat
   ```

2. **The dashboard will automatically:**
   - Check Python installation
   - Install required packages
   - Launch the web interface
   - Open your default browser

### Manual Installation

1. **Install dependencies:**
   ```bash
   pip install -r requirements_frontend.txt
   ```

2. **Launch the application:**
   ```bash
   python launch_frontend.py
   ```

3. **Or run Streamlit directly:**
   ```bash
   streamlit run frontend_app.py
   ```

### Alternative Launch Methods

**Using Python:**
```bash
python -m streamlit run frontend_app.py
```

**Using PowerShell:**
```powershell
& python frontend_app.py
```

## 🌐 Accessing the Dashboard

Once launched, the dashboard will be available at:
- **Local URL**: http://localhost:8501
- **Network URL**: http://your-ip-address:8501

The browser should open automatically. If not, manually navigate to the local URL.

## 📊 Dashboard Navigation

### Sidebar Navigation
- **🏠 Overview Dashboard**: Main system overview and key metrics
- **📊 Performance Analytics**: Detailed performance analysis and trends
- **📄 Purchase Requests**: PR creation and management
- **📋 RFQ Management**: RFQ generation and tracking
- **💰 Quotation Analysis**: Quote comparison and AI analysis
- **🛒 Purchase Orders**: PO creation and monitoring
- **🏢 Vendor Management**: Vendor registration and performance
- **⚙️ System Configuration**: Settings and preferences

### Key Features

#### Interactive Metrics
- Real-time KPI updates
- Color-coded status indicators
- Progress tracking visualizations
- Trend analysis charts

#### Data Visualization
- Interactive Plotly charts
- Responsive design for all screen sizes
- Export capabilities for reports
- Drill-down functionality

#### Process Management
- Form-based data entry
- Workflow status tracking
- Automated notifications
- Document generation

## 🔧 Configuration

### Data Sources
The frontend automatically loads data from:
```
c:/Learnings_2025/PR_TO_PO/outputs/
├── performance_metrics.json
├── vendor_database.csv
├── material_categories.csv
├── bom_data.csv
├── processed_prs.json
├── rfq_packages.json
├── generated_pos.json
└── cleaned_pr_data.csv
```

### Customization Options

#### UI Themes
- Modify CSS in `frontend_app.py`
- Customize color schemes
- Adjust layout components
- Add company branding

#### Data Sources
- Update file paths in `ProcurementDashboard.__init__()`
- Modify data loading functions
- Add new data sources
- Configure API integrations

## 📈 Performance Optimization

### Caching
- Streamlit's built-in caching for data loading
- Automatic cache invalidation
- Memory-efficient data handling

### Responsive Design
- Mobile-friendly interface
- Tablet optimization
- Desktop full-screen support

### Real-time Updates
- Automatic data refresh
- Live metric updates
- Progressive loading

## 🔒 Security Features

### Data Protection
- Local data processing
- No external data transmission
- Secure file handling
- Session management

### Access Control
- Configurable user permissions
- Role-based access
- Audit trail logging

## 🐛 Troubleshooting

### Common Issues

**Port Already in Use:**
```bash
streamlit run frontend_app.py --server.port=8502
```

**Package Installation Issues:**
```bash
pip install --upgrade pip
pip install -r requirements_frontend.txt --force-reinstall
```

**Browser Not Opening:**
- Manually navigate to http://localhost:8501
- Check firewall settings
- Try different browser

**Data Loading Errors:**
- Verify file paths in outputs folder
- Check file permissions
- Run the main notebook first to generate data

### Support

For technical support:
1. Check the console output for error messages
2. Verify all data files are present in outputs folder
3. Ensure Python and pip are properly installed
4. Try running the notebook backend first

## 🚀 Advanced Usage

### Custom Extensions
- Add new dashboard pages
- Integrate external APIs
- Implement custom visualizations
- Add authentication systems

### Integration Options
- REST API development
- Database connectivity
- Enterprise system integration
- Cloud deployment

### Scaling Considerations
- Multi-user support
- Load balancing
- Database optimization
- Performance monitoring

## 📝 Development Notes

### Technology Stack
- **Frontend**: Streamlit
- **Visualization**: Plotly
- **Data Processing**: Pandas
- **Styling**: Custom CSS
- **Configuration**: JSON/CSV

### Code Structure
```
frontend_app.py              # Main application file
├── ProcurementDashboard     # Data management class
├── show_overview_dashboard  # Main dashboard page
├── show_performance_analytics # Analytics page
├── show_purchase_requests   # PR management page
├── show_rfq_management     # RFQ handling page
├── show_quotation_analysis # Quote analysis page
├── show_purchase_orders    # PO management page
├── show_vendor_management  # Vendor operations page
└── show_system_configuration # Settings page
```

## 🔄 Updates and Maintenance

### Regular Updates
- Monitor Streamlit releases
- Update dependency versions
- Refresh UI components
- Add new features

### Data Maintenance
- Regular backup procedures
- Performance monitoring
- Error log analysis
- User feedback integration

---

**📧 Contact**: For questions or support, refer to the main project documentation.

**🔗 Related**: This frontend works with the AI-Powered Procurement Automation System notebook and backend components.
