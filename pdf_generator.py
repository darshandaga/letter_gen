"""
PDF generation module for IILM Letter Generator
"""
import os
from datetime import datetime
from typing import Dict, Any
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from config import Config
from letter_generator import LetterContentGenerator

class PDFGenerator:
    """Generate PDF documents from letter templates"""
    
    def __init__(self):
        """Initialize PDF generator"""
        self.output_dir = Config.OUTPUT_DIR
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_pdf_letter(self, template_name: str, variables: Dict[str, Any]) -> str:
        """
        Generate PDF version of the letter with proper formatting and tables
        
        Args:
            template_name (str): Name of the template
            variables (Dict[str, Any]): Template variables
            
        Returns:
            str: Path to generated PDF file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        pdf_filename = f"{template_name.replace(' ', '_')}_{timestamp}.pdf"
        pdf_path = os.path.join(self.output_dir, pdf_filename)
        
        # Create PDF document
        doc = SimpleDocTemplate(pdf_path, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Custom styles
        title_style, header_style, body_style = self._create_custom_styles(styles)
        
        if template_name == "Draft offer letter Regular Faculty":
            return self._generate_regular_faculty_pdf(variables, doc, story, styles, title_style, header_style, body_style)
        elif template_name == "Offer Letter Format for Visiting Faculty":
            return self._generate_visiting_faculty_pdf(variables, doc, story, styles, title_style, header_style, body_style)
        else:
            return self._generate_simple_pdf(template_name, variables, doc, story, styles, title_style, header_style, body_style)
    
    def _create_custom_styles(self, styles):
        """Create custom paragraph styles"""
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        header_style = ParagraphStyle(
            'CustomHeader',
            parent=styles['Normal'],
            fontSize=12,
            spaceAfter=12,
            alignment=TA_LEFT
        )
        
        body_style = ParagraphStyle(
            'CustomBody',
            parent=styles['Normal'],
            fontSize=11,
            spaceAfter=12,
            alignment=TA_LEFT,
            leftIndent=0,
            rightIndent=0
        )
        
        return title_style, header_style, body_style
    
    def _generate_regular_faculty_pdf(self, vars, doc, story, styles, title_style, header_style, body_style):
        """Generate PDF for Regular Faculty Offer Letter with salary table"""
        
        # Header information
        story.append(Paragraph(f"Date: {vars['date']}", header_style))
        story.append(Paragraph(f"Employee code: {vars['employee_code']}", header_style))
        story.append(Paragraph(f"Candidate Name: {vars['candidate_name']}", header_style))
        story.append(Paragraph(f"Address Line 1: {vars['address_line1']}", header_style))
        if vars.get('address_line2'):
            story.append(Paragraph(f"Address Line 2: {vars['address_line2']}", header_style))
        story.append(Spacer(1, 20))
        
        # Subject
        story.append(Paragraph("<b>Subject: Offer letter</b>", header_style))
        story.append(Spacer(1, 12))
        
        # Main content
        story.append(Paragraph(f"Dear {vars['title']} {vars['candidate_name']},", body_style))
        story.append(Spacer(1, 12))
        
        content_paragraphs = [
            f"We are pleased to offer you the position of {vars['position']} at IILM University {vars['campus']}. Your appointment is scheduled to commence on {vars['joining_date']} (Joining Date). Your total monthly remuneration/CTC will be ₹{vars['monthly_ctc']:,} as detailed in the enclosed remuneration/CTC structure.",
            
            "Your appointment will be subject to the rules, regulations, and policies of IILM University, as amended from time to time.",
            
            "In addition to your teaching responsibilities, you are expected to actively engage in research and publish at least one research paper annually in your area of specialization in reputable journals indexed in SCOPUS, ABDC, Web of Science, or other publications of equivalent standing.",
            
            "Kindly confirm your acceptance of this offer by replying via email or by returning a signed copy of this letter within seven (7) days from the date of issuance. Please note that the offer will expire if confirmation is not received within the specified timeframe.",
            
            "We look forward to your contribution to our academic community."
        ]
        
        for para in content_paragraphs:
            story.append(Paragraph(para, body_style))
            story.append(Spacer(1, 12))
        
        # Signature section
        story.append(Spacer(1, 20))
        story.append(Paragraph("Sincerely,", body_style))
        story.append(Paragraph(f"For IILM University, {vars['campus']}", body_style))
        story.append(Spacer(1, 30))
        story.append(Paragraph("Authorized Signatory", body_style))
        story.append(Paragraph(f"{vars['signatory_name']}", body_style))
        story.append(Paragraph(f"{vars['signatory_designation']}", body_style))
        story.append(Spacer(1, 30))
        
        # Acceptance section
        story.append(Paragraph(f"I hereby accept the above offer at IILM University, {vars['campus']}", body_style))
        story.append(Spacer(1, 20))
        story.append(Paragraph("Signature: ____________________", body_style))
        story.append(Spacer(1, 12))
        story.append(Paragraph("Date: _____________________", body_style))
        story.append(Spacer(1, 30))
        
        # Salary Breakdown Table
        story.append(Paragraph("<b>SALARY BREAKUP</b>", title_style))
        story.append(Spacer(1, 20))
        
        # Employee name and total salary
        story.append(Paragraph(f"<b>{vars['candidate_name']}</b>", header_style))
        story.append(Paragraph(f"<b>Salary: ₹{vars['monthly_ctc']:,}</b>", header_style))
        story.append(Spacer(1, 12))
        
        # Create salary breakdown table
        salary_table = self._create_salary_table(vars)
        story.append(salary_table)
        story.append(Spacer(1, 20))
        
        # Footer notes
        notes = [
            "1. Provident Fund contribution will be made in accordance with statutory provisions.",
            "2. Allowances (Transport, Communication, Academic, Medical) are subject to the policies of IILM University and may vary as per applicable norms.",
            "3. Taxes, where applicable, will be deducted at source as per the Income Tax Act."
        ]
        
        for note in notes:
            story.append(Paragraph(note, body_style))
        
        # Build PDF
        doc.build(story)
        return doc.filename
    
    def _create_salary_table(self, vars):
        """Create formatted salary breakdown table"""
        total_allowances = (vars['basic_salary'] + vars['hra'] + vars['telephone_internet'] + 
                           vars['academic_allowance'] + vars['pf_contribution'] + vars['lta'] + 
                           vars['medical'] + vars['transport_allowance'])
        
        salary_data = [
            ['Component', 'Amount (₹)'],
            ['Basic', f"{vars['basic_salary']:,}"],
            ['HRA', f"{vars['hra']:,}"],
            ['Telephone & Internet', f"{vars['telephone_internet']:,}"],
            ['Academic Allowance', f"{vars['academic_allowance']:,}"],
            ['Provident Fund (Employer\'s Contribution)', f"{vars['pf_contribution']:,}"],
            ['LTA', f"{vars['lta']:,}"],
            ['Medical', f"{vars['medical']:,}"],
            ['Transport Allowance', f"{vars['transport_allowance']:,}"],
            ['', ''],
            ['Total', f"{total_allowances:,}"],
            ['Additional Pay', f"{vars['additional_pay']:,}"],
            ['Gross Salary/CTC', f"{vars['monthly_ctc']:,}"]
        ]
        
        salary_table = Table(salary_data, colWidths=[4*inch, 2*inch])
        salary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('FONTNAME', (0, -3), (-1, -1), 'Helvetica-Bold'),
            ('LINEBELOW', (0, -4), (-1, -4), 1, colors.black),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        return salary_table
    
    def _generate_visiting_faculty_pdf(self, vars, doc, story, styles, title_style, header_style, body_style):
        """Generate PDF for Visiting Faculty Offer Letter"""
        # Header with date
        story.append(Paragraph(f"{vars['date']}", header_style))
        story.append(Spacer(1, 20))
        
        # Address
        story.append(Paragraph(f"{vars['title']} {vars['faculty_name']},", body_style))
        story.append(Paragraph(f"{vars['address_line1']}", body_style))
        if vars.get('address_line2'):
            story.append(Paragraph(f"{vars['address_line2']}", body_style))
        if vars.get('address_line3'):
            story.append(Paragraph(f"{vars['address_line3']}", body_style))
        story.append(Paragraph(f"Phone: {vars['phone']}", body_style))
        story.append(Spacer(1, 20))
        
        # Main content
        story.append(Paragraph(f"Dear {vars['title']} {vars['faculty_name']},", body_style))
        story.append(Spacer(1, 12))
        
        content_paragraphs = [
            f"We are delighted to offer you the position of Visiting Faculty and invite you to teach a course for the programs in the School of Management, IILM University Gurugram, for the period beginning {vars['start_period']} till {vars['end_period']}.",
            
            "Course allocation would be subject to mutual agreement and as per the needs of the School of Management. Please find enclosed (Annexure -1) the details of the course along with the terms and conditions of the engagement. We kindly request you to indicate your acceptance of these terms and conditions by signing and returning a copy of this letter.",
            
            "For all matters related to your course, the Manager from the Program Office/ Program Coordinator/ Dean / Director - School of Management, IILM University Gurugram, will be your point of contact.",
            
            "We look forward to a long-term and mutually beneficial association with you. Please note that the other formalities to be complied with & documents to be provided will be as per the enclosed Annexure – 2."
        ]
        
        for para in content_paragraphs:
            story.append(Paragraph(para, body_style))
            story.append(Spacer(1, 12))
        
        # Signature
        story.append(Spacer(1, 20))
        story.append(Paragraph("Yours Sincerely,", body_style))
        story.append(Paragraph("For the School of Management, IILM University, Gurugram.", body_style))
        story.append(Spacer(1, 30))
        story.append(Paragraph(f"{vars['director_name']}", body_style))
        story.append(Paragraph("Director – School of Management", body_style))
        story.append(Spacer(1, 30))
        story.append(Paragraph("I hereby accept the above offer.", body_style))
        
        # Build PDF
        doc.build(story)
        return doc.filename
    
    def _generate_simple_pdf(self, template_name, vars, doc, story, styles, title_style, header_style, body_style):
        """Generate PDF for simple templates (Show Cause, Termination)"""
        # University header
        story.append(Paragraph("16-18, Knowledge Park II,", header_style))
        story.append(Paragraph("Greater Noida", header_style))
        story.append(Paragraph("Uttar Pradesh 201306", header_style))
        story.append(Paragraph("www.iilm.ac.in", header_style))
        story.append(Spacer(1, 30))
        
        # Generate content based on template
        letter_content = LetterContentGenerator.generate_letter(template_name, vars)
        
        # Split content into paragraphs and add to story
        paragraphs = letter_content.strip().split('\n\n')
        for para in paragraphs[1:]:  # Skip the first paragraph (header info)
            if para.strip():
                story.append(Paragraph(para.strip(), body_style))
                story.append(Spacer(1, 12))
        
        # Build PDF
        doc.build(story)
        return doc.filename
