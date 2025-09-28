# Agent Framework for AI-Powered Procurement Automation
# This module contains all the agent classes used in the system

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
from procurement_config import config, logger

class BaseAgent:
    """Base class for all procurement automation agents"""
    
    def __init__(self, name, role, capabilities):
        self.name = name
        self.role = role
        self.capabilities = capabilities
        self.memory = []
        self.performance_metrics = {}
        
    def log_action(self, action, result, details=None):
        """Log agent actions"""
        timestamp = datetime.now()
        log_entry = {
            'timestamp': timestamp,
            'action': action,
            'result': result,
            'details': details
        }
        self.memory.append(log_entry)
        logger.log_activity(self.name, action, str(result))
        return log_entry
    
    def get_performance_summary(self):
        """Get agent performance summary"""
        return {
            'name': self.name,
            'role': self.role,
            'actions_performed': len(self.memory),
            'last_activity': self.memory[-1]['timestamp'] if self.memory else None,
            'capabilities': self.capabilities
        }

class BOMAnalysisAgent(BaseAgent):
    """Agent for analyzing BOM releases and creating PRs"""
    
    def __init__(self):
        super().__init__("BOM Analyzer", "Design Release Monitor", 
                        ["BOM Analysis", "PR Creation", "Notification"])
    
    def monitor_bom_releases(self, bom_data):
        """Monitor for new BOM releases requiring procurement"""
        new_releases = []
        
        for _, bom_item in bom_data.iterrows():
            if (bom_item['Make_Buy_Flag'] == 'Buy' and 
                bom_item['Release_Date'] <= datetime.now()):
                
                new_releases.append(bom_item)
        
        self.log_action("BOM Monitoring", f"Found {len(new_releases)} items for procurement")
        return new_releases
    
    def create_pr_from_bom(self, bom_items, project_info=None):
        """Create PR from BOM items"""
        if not bom_items:
            return None
        
        pr_number = f"PR{datetime.now().strftime('%Y%m%d')}{len(self.memory)+1:04d}"
        
        pr_items = []
        for item in bom_items:
            pr_item = {
                'part_number': item.get('Part_Number', ''),
                'description': item.get('Part_Description', ''),
                'quantity': item.get('Quantity_Required', 1),
                'unit': item.get('Unit', 'PCS'),
                'required_date': item.get('Required_Date', datetime.now() + timedelta(days=30)),
                'specification': item.get('Material_Specification', ''),
                'drawing_ref': item.get('Drawing_Reference', ''),
                'priority': item.get('Priority', 'Medium')
            }
            pr_items.append(pr_item)
        
        pr_record = {
            'PR_Number': pr_number,
            'Creation_Date': datetime.now(),
            'Items': pr_items,
            'Total_Items': len(pr_items),
            'Status': 'Created',
            'Project_Code': project_info.get('project_code') if project_info else 'DEFAULT',
            'Requestor': 'BOM_Analysis_Agent',
            'Department': project_info.get('department') if project_info else 'Engineering'
        }
        
        self.log_action("PR Creation", f"Created {pr_number} with {len(pr_items)} items")
        return pr_record

class VendorManagementAgent(BaseAgent):
    """Agent for vendor selection and management"""
    
    def __init__(self):
        super().__init__("Vendor Manager", "Vendor Relations Specialist",
                        ["Vendor Selection", "Performance Analysis", "Relationship Management"])
    
    def select_vendors_by_category(self, vendor_db, material_category, max_vendors=5):
        """Select appropriate vendors for a material category"""
        
        # Filter vendors by category and active status
        suitable_vendors = vendor_db[
            (vendor_db['Category_Specialization'] == material_category) &
            (vendor_db['Active_Status'] == 'Active')
        ].copy()
        
        if len(suitable_vendors) == 0:
            self.log_action("Vendor Selection", f"No vendors found for category: {material_category}")
            return pd.DataFrame()
        
        # Score vendors based on multiple criteria
        suitable_vendors['Vendor_Score'] = (
            suitable_vendors['Rating'] * 0.3 +
            suitable_vendors['Quality_Rating'] * 0.25 +
            suitable_vendors['Delivery_Performance'] * 0.25 +
            suitable_vendors['Price_Competitiveness'] * 0.2
        )
        
        # Select top vendors
        selected_vendors = suitable_vendors.nlargest(min(max_vendors, len(suitable_vendors)), 'Vendor_Score')
        
        self.log_action("Vendor Selection", 
                       f"Selected {len(selected_vendors)} vendors for {material_category}")
        
        return selected_vendors
    
    def evaluate_vendor_performance(self, vendor_id, historical_data=None):
        """Evaluate vendor performance based on historical data"""
        
        # Simulate performance evaluation (in real implementation, use actual data)
        performance_score = {
            'delivery_performance': np.random.uniform(80, 98),
            'quality_score': np.random.uniform(85, 99),
            'cost_competitiveness': np.random.uniform(70, 95),
            'communication_rating': np.random.uniform(75, 95),
            'overall_score': 0
        }
        
        # Calculate weighted overall score
        performance_score['overall_score'] = (
            performance_score['delivery_performance'] * 0.3 +
            performance_score['quality_score'] * 0.3 +
            performance_score['cost_competitiveness'] * 0.25 +
            performance_score['communication_rating'] * 0.15
        )
        
        self.log_action("Performance Evaluation", f"Evaluated vendor {vendor_id}")
        return performance_score

class QuotationAnalysisAgent(BaseAgent):
    """Agent for analyzing and comparing vendor quotations"""
    
    def __init__(self):
        super().__init__("Quotation Analyzer", "Market Intelligence Specialist",
                        ["Price Analysis", "Technical Evaluation", "Risk Assessment"])
    
    def analyze_market_pricing(self, quotations):
        """Analyze market pricing trends"""
        
        if not quotations:
            return None
        
        prices = [q['Total_Value'] for q in quotations]
        
        market_analysis = {
            'min_price': min(prices),
            'max_price': max(prices),
            'avg_price': np.mean(prices),
            'median_price': np.median(prices),
            'price_std': np.std(prices),
            'price_variance': ((max(prices) - min(prices)) / min(prices)) * 100,
            'market_competitiveness': 'High' if np.std(prices) / np.mean(prices) > 0.2 else 'Moderate',
            'analysis_date': datetime.now()
        }
        
        self.log_action("Market Analysis", f"Analyzed {len(quotations)} quotations")
        return market_analysis
    
    def identify_outliers(self, quotations, threshold=2):
        """Identify pricing outliers in quotations"""
        
        prices = [q['Total_Value'] for q in quotations]
        mean_price = np.mean(prices)
        std_price = np.std(prices)
        
        outliers = []
        for quotation in quotations:
            z_score = abs((quotation['Total_Value'] - mean_price) / std_price)
            if z_score > threshold:
                outliers.append({
                    'quotation_id': quotation['Quotation_ID'],
                    'vendor_name': quotation['Vendor_Name'],
                    'price': quotation['Total_Value'],
                    'z_score': z_score,
                    'outlier_type': 'High' if quotation['Total_Value'] > mean_price else 'Low'
                })
        
        self.log_action("Outlier Detection", f"Found {len(outliers)} pricing outliers")
        return outliers
    
    def recommend_vendor_selection(self, analyzed_quotations, criteria_weights=None):
        """Recommend vendor selection based on multiple criteria"""
        
        if not criteria_weights:
            criteria_weights = {
                'price': 0.4,
                'compliance': 0.3,
                'delivery': 0.2,
                'quality': 0.1
            }
        
        recommendations = []
        
        for quotation in analyzed_quotations:
            # Calculate weighted score (normalize to 0-100 scale)
            price_score = (1 - quotation['price_rank'] / len(analyzed_quotations)) * 100
            compliance_score = quotation.get('compliance_score', 80)
            delivery_score = quotation.get('delivery_score', 80)
            quality_score = quotation.get('quality_score', 80)
            
            overall_score = (
                price_score * criteria_weights['price'] +
                compliance_score * criteria_weights['compliance'] +
                delivery_score * criteria_weights['delivery'] +
                quality_score * criteria_weights['quality']
            )
            
            recommendations.append({
                'vendor_id': quotation['Vendor_ID'],
                'vendor_name': quotation['Vendor_Name'],
                'quotation_id': quotation['Quotation_ID'],
                'total_value': quotation['Total_Value'],
                'overall_score': overall_score,
                'recommendation_rank': 0,  # Will be assigned after sorting
                'strengths': self._identify_vendor_strengths(quotation),
                'concerns': self._identify_vendor_concerns(quotation)
            })
        
        # Sort by overall score and assign ranks
        recommendations.sort(key=lambda x: x['overall_score'], reverse=True)
        for i, rec in enumerate(recommendations):
            rec['recommendation_rank'] = i + 1
        
        self.log_action("Vendor Recommendation", 
                       f"Recommended {len(recommendations)} vendors with rankings")
        
        return recommendations
    
    def _identify_vendor_strengths(self, quotation):
        """Identify vendor strengths"""
        strengths = []
        if quotation.get('compliance_score', 0) > 90:
            strengths.append("High Compliance")
        if quotation.get('delivery_score', 0) > 85:
            strengths.append("Excellent Delivery")
        if quotation.get('quality_score', 0) > 90:
            strengths.append("Superior Quality")
        return strengths
    
    def _identify_vendor_concerns(self, quotation):
        """Identify potential concerns"""
        concerns = []
        if quotation.get('compliance_score', 100) < 80:
            concerns.append("Compliance Issues")
        if quotation.get('delivery_score', 100) < 75:
            concerns.append("Delivery Concerns")
        return concerns

# Export agent classes
__all__ = ['BaseAgent', 'BOMAnalysisAgent', 'VendorManagementAgent', 'QuotationAnalysisAgent']

if __name__ == "__main__":
    print("Procurement Automation Agent Framework")
    print("Available Agents:")
    print("- BOMAnalysisAgent: BOM monitoring and PR creation")
    print("- VendorManagementAgent: Vendor selection and management")
    print("- QuotationAnalysisAgent: Quotation analysis and recommendations")
    print("✅ Agent framework loaded successfully!")
