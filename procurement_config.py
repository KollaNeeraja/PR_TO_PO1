# AI-Powered Procurement Automation System
# Main Configuration and Utility Functions

import os
import json
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

class ProcurementConfig:
    """Central configuration for the procurement automation system"""
    
    def __init__(self):
        self.project_name = "AI_Procurement_Automation"
        self.version = "1.0.0"
        
        # Paths
        self.base_path = r"c:\Learnings_2025\PR_TO_PO"
        self.data_path = self.base_path
        self.output_path = os.path.join(self.base_path, "outputs")
        self.logs_path = os.path.join(self.base_path, "logs")
        self.templates_path = os.path.join(self.base_path, "templates")
        
        # Email Configuration
        self.email_config = {
            'smtp_server': 'smtp.company.com',
            'smtp_port': 587,
            'from_email': 'procurement@company.com',
            'from_name': 'Procurement Team'
        }
        
        # Approval Workflow Configuration
        self.approval_limits = {
            'level1': 50000,    # Purchase Officer limit
            'level2': 200000,   # Purchase Manager limit
            'level3': float('inf')  # Finance Head limit
        }
        
        # AI Configuration
        self.ai_config = {
            'parsing_confidence_threshold': 0.8,
            'compliance_score_threshold': 75,
            'negotiation_savings_threshold': 5  # percentage
        }
        
        # Create directories if they don't exist
        for path in [self.output_path, self.logs_path, self.templates_path]:
            os.makedirs(path, exist_ok=True)

class LogManager:
    """Centralized logging for all automation activities"""
    
    def __init__(self, config):
        self.config = config
        self.log_file = os.path.join(config.logs_path, f"procurement_automation_{datetime.now().strftime('%Y%m%d')}.log")
    
    def log_activity(self, agent_name, activity, details, level="INFO"):
        """Log system activities"""
        timestamp = datetime.now().isoformat()
        log_entry = {
            'timestamp': timestamp,
            'agent': agent_name,
            'activity': activity,
            'details': details,
            'level': level
        }
        
        # Write to log file
        try:
            with open(self.log_file, 'a') as f:
                f.write(f"{timestamp} | {level} | {agent_name} | {activity} | {details}\n")
        except Exception as e:
            print(f"Logging error: {e}")
        
        return log_entry

class DataValidator:
    """Data validation utilities for procurement data"""
    
    @staticmethod
    def validate_pr_data(pr_data):
        """Validate PR data structure"""
        required_fields = ['PR_Number', 'Items', 'Creation_Date', 'Status']
        
        for field in required_fields:
            if field not in pr_data:
                return False, f"Missing required field: {field}"
        
        if not isinstance(pr_data['Items'], list) or len(pr_data['Items']) == 0:
            return False, "PR must have at least one item"
        
        return True, "Valid"
    
    @staticmethod
    def validate_quotation_data(quotation_data):
        """Validate quotation data structure"""
        required_fields = ['Quotation_ID', 'Vendor_ID', 'Quote_Items', 'Total_Value']
        
        for field in required_fields:
            if field not in quotation_data:
                return False, f"Missing required field: {field}"
        
        if quotation_data['Total_Value'] <= 0:
            return False, "Total value must be positive"
        
        return True, "Valid"

class EmailTemplates:
    """Email templates for various procurement communications"""
    
    @staticmethod
    def rfq_email_template():
        return """
Subject: Request for Quotation - {rfq_id}

Dear {vendor_name},

We invite you to submit your quotation for the following requirements:

RFQ Details:
- RFQ Number: {rfq_id}
- Submission Deadline: {deadline}
- Items: {item_count} items

Please find the detailed RFQ document attached.

Best regards,
Procurement Team
        """
    
    @staticmethod
    def negotiation_email_template():
        return """
Subject: Price Negotiation - {rfq_id}

Dear {vendor_name},

Thank you for your quotation. We appreciate your comprehensive proposal.

Current Quotation: ₹{current_price:,.2f}
Market Range: ₹{target_price:,.2f}

We would like to discuss optimization opportunities to establish a long-term partnership.

Best regards,
Procurement Team
        """
    
    @staticmethod
    def po_notification_template():
        return """
Subject: Purchase Order - {po_number}

Dear {vendor_name},

Please find attached Purchase Order {po_number} for your reference.

PO Value: ₹{po_value:,.2f}
Delivery Schedule: As per attached schedule

Thank you for your continued partnership.

Best regards,
Procurement Team
        """

# Export configuration instance
config = ProcurementConfig()
logger = LogManager(config)

if __name__ == "__main__":
    print("Procurement Automation System Configuration")
    print(f"Project: {config.project_name} v{config.version}")
    print(f"Base Path: {config.base_path}")
    print(f"Output Path: {config.output_path}")
    print("✅ Configuration loaded successfully!")
