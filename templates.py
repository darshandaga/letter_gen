"""
Template configurations and management for IILM Letter Generator
"""
from typing import Dict, List, Any

class TemplateManager:
    """Template manager for handling template configurations and variables"""
    
    def __init__(self):
        """Initialize template manager"""
        self.templates_config = TemplateConfig.get_templates_config()
    
    def get_template_names(self) -> List[str]:
        """Get list of available template names"""
        return list(self.templates_config.keys())
    
    def get_template_variables(self, template_name: str) -> Dict[str, Dict[str, Any]]:
        """
        Get template variables in the format expected by the UI
        
        Args:
            template_name (str): Name of the template
            
        Returns:
            Dict[str, Dict[str, Any]]: Variables formatted for UI
        """
        if template_name not in self.templates_config:
            raise ValueError(f"Template '{template_name}' not found")
        
        variables = self.templates_config[template_name]["variables"]
        
        # Convert list format to dict format expected by UI
        formatted_vars = {}
        for var in variables:
            formatted_vars[var["name"]] = {
                "label": var["label"],
                "type": var["type"],
                "required": var["required"],
                "options": var.get("options", []),
                "help": var.get("help", ""),
                "min_value": var.get("min_value", 0),
                "default": var.get("default", 0 if var["type"] == "number" else "")
            }
        
        return formatted_vars

class TemplateConfig:
    """Template configuration manager"""
    
    @staticmethod
    def get_templates_config():
        """Load template configurations with variables"""
        return {
            "Draft offer letter Regular Faculty": {
                "file": "Draft offer letter Regular Faculty.pdf",
                "variables": [
                    {"name": "date", "label": "Date", "type": "date", "required": True},
                    {"name": "employee_code", "label": "Employee Code", "type": "text", "required": True},
                    {"name": "candidate_name", "label": "Candidate Name", "type": "text", "required": True},
                    {"name": "title", "label": "Title (Ms./Mr./Dr.)", "type": "select", "options": ["Ms.", "Mr.", "Dr."], "required": True},
                    {"name": "address_line1", "label": "Address Line 1", "type": "text", "required": True},
                    {"name": "address_line2", "label": "Address Line 2", "type": "text", "required": False},
                    {"name": "position", "label": "Position", "type": "text", "required": True},
                    {"name": "campus", "label": "Campus", "type": "select", "options": ["Greater Noida", "Gurugram"], "required": True},
                    {"name": "joining_date", "label": "Joining Date", "type": "date", "required": True},
                    {"name": "monthly_ctc", "label": "Monthly CTC (₹)", "type": "number", "required": True},
                    {"name": "signatory_name", "label": "Authorized Signatory Name", "type": "text", "required": True},
                    {"name": "signatory_designation", "label": "Authorized Signatory Designation", "type": "text", "required": True}
                ]
            },
            "Offer Letter Format for Visiting Faculty": {
                "file": "Offer Letter Format for Visiting Faculty.pdf",
                "variables": [
                    {"name": "date", "label": "Date", "type": "date", "required": True},
                    {"name": "faculty_name", "label": "Faculty Name", "type": "text", "required": True},
                    {"name": "title", "label": "Title (Dr./Mr./Ms.)", "type": "select", "options": ["Dr.", "Mr.", "Ms."], "required": True},
                    {"name": "address_line1", "label": "Address Line 1", "type": "text", "required": True},
                    {"name": "address_line2", "label": "Address Line 2", "type": "text", "required": False},
                    {"name": "address_line3", "label": "Address Line 3", "type": "text", "required": False},
                    {"name": "phone", "label": "Phone Number", "type": "text", "required": True},
                    {"name": "start_period", "label": "Start Period", "type": "text", "required": True},
                    {"name": "end_period", "label": "End Period", "type": "text", "required": True},
                    {"name": "course_title", "label": "Course Title", "type": "text", "required": False},
                    {"name": "programme", "label": "Programme", "type": "text", "required": False},
                    {"name": "total_hours", "label": "Total Hours", "type": "number", "required": False},
                    {"name": "no_of_sessions", "label": "Number of Sessions", "type": "number", "required": False},
                    {"name": "fee_per_session", "label": "Fee per Session (₹)", "type": "number", "required": True},
                    {"name": "director_name", "label": "Director Name", "type": "text", "required": True},
                    {"name": "hr_contact_name", "label": "HR Contact Name", "type": "text", "required": True},
                    {"name": "hr_mobile", "label": "HR Mobile", "type": "text", "required": True},
                    {"name": "hr_email", "label": "HR Email", "type": "email", "required": True}
                ]
            },
            "Show Cause Notice_Day 1": {
                "file": "Show Cause Notice_Day 1.pdf",
                "variables": [
                    {"name": "date", "label": "Date", "type": "date", "required": True},
                    {"name": "employee_code", "label": "Employee Code", "type": "text", "required": True},
                    {"name": "employee_name", "label": "Employee Name", "type": "text", "required": True},
                    {"name": "designation", "label": "Designation", "type": "text", "required": True},
                    {"name": "department", "label": "Department", "type": "text", "required": True},
                    {"name": "absence_start_date", "label": "Absence Start Date", "type": "date", "required": True},
                    {"name": "absence_end_date", "label": "Absence End Date", "type": "date", "required": True}
                ]
            },
            "Show Cause Notice_Day 7": {
                "file": "Show Cause Notice_Day 7.pdf",
                "variables": [
                    {"name": "date", "label": "Date", "type": "date", "required": True},
                    {"name": "employee_name", "label": "Employee Name", "type": "text", "required": True},
                    {"name": "designation", "label": "Designation", "type": "text", "required": True},
                    {"name": "department", "label": "Department", "type": "text", "required": True},
                    {"name": "previous_notice_date", "label": "Previous Notice Date", "type": "date", "required": True},
                    {"name": "absence_start_date", "label": "Absence Start Date", "type": "date", "required": True}
                ]
            },
            "Termination_Letter": {
                "file": "Termination_Letter.pdf",
                "variables": [
                    {"name": "date", "label": "Date", "type": "date", "required": True},
                    {"name": "employee_code", "label": "Employee Code", "type": "text", "required": True},
                    {"name": "employee_name", "label": "Employee Name", "type": "text", "required": True},
                    {"name": "designation", "label": "Designation", "type": "text", "required": True},
                    {"name": "department", "label": "Department", "type": "text", "required": True},
                    {"name": "absence_start_date", "label": "Absence Start Date", "type": "date", "required": True},
                    {"name": "first_notice_date", "label": "First Notice Date", "type": "date", "required": True},
                    {"name": "final_notice_date", "label": "Final Notice Date", "type": "date", "required": True},
                    {"name": "settlement_days", "label": "Settlement Days", "type": "number", "required": True}
                ]
            }
        }
