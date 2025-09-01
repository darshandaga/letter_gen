"""
Letter generation module for IILM Letter Generator
"""
from typing import Dict, Any

class LetterContentGenerator:
    """Generate letter content based on templates and variables"""
    
    @staticmethod
    def generate_letter(template_name: str, variables: Dict[str, Any]) -> str:
        """
        Generate a letter based on template and variables
        
        Args:
            template_name (str): Name of the template
            variables (Dict[str, Any]): Template variables
            
        Returns:
            str: Generated letter content
        """
        if template_name == "Draft offer letter Regular Faculty":
            return LetterContentGenerator._generate_regular_faculty_offer(variables)
        elif template_name == "Offer Letter Format for Visiting Faculty":
            return LetterContentGenerator._generate_visiting_faculty_offer(variables)
        elif template_name == "Show Cause Notice_Day 1":
            return LetterContentGenerator._generate_show_cause_day1(variables)
        elif template_name == "Show Cause Notice_Day 7":
            return LetterContentGenerator._generate_show_cause_day7(variables)
        elif template_name == "Termination_Letter":
            return LetterContentGenerator._generate_termination_letter(variables)
        else:
            raise ValueError(f"Unknown template: {template_name}")
    
    @staticmethod
    def _generate_regular_faculty_offer(vars: Dict[str, Any]) -> str:
        """Generate Regular Faculty Offer Letter content"""
        total_allowances = (vars['basic_salary'] + vars['hra'] + vars['telephone_internet'] + 
                           vars['academic_allowance'] + vars['pf_contribution'] + vars['lta'] + 
                           vars['medical'] + vars['transport_allowance'])
        
        return f"""
Date: {vars['date']}
Employee code: {vars['employee_code']}
Candidate Name: {vars['candidate_name']}
Address Line 1: {vars['address_line1']}
Address Line 2: {vars.get('address_line2', '')}

Subject: Offer letter

Dear {vars['title']} {vars['candidate_name']},

We are pleased to offer you the position of {vars['position']} at IILM University {vars['campus']}. Your appointment is scheduled to commence on {vars['joining_date']} (Joining Date). Your total monthly remuneration/CTC will be ₹{vars['monthly_ctc']:,} as detailed in the enclosed remuneration/CTC structure.

Your appointment will be subject to the rules, regulations, and policies of IILM University, as amended from time to time.

In addition to your teaching responsibilities, you are expected to actively engage in research and publish at least one research paper annually in your area of specialization in reputable journals indexed in SCOPUS, ABDC, Web of Science, or other publications of equivalent standing.

Kindly confirm your acceptance of this offer by replying via email or by returning a signed copy of this letter within seven (7) days from the date of issuance. Please note that the offer will expire if confirmation is not received within the specified timeframe.

We look forward to your contribution to our academic community.

Sincerely,
For IILM University, {vars['campus']}

Authorized Signatory
{vars['signatory_name']}
{vars['signatory_designation']}

I hereby accept the above offer at IILM University, {vars['campus']}

Signature: ____________________

Date: _____________________

SALARY BREAKUP

{vars['candidate_name']}
Salary: {vars['monthly_ctc']:,}

Break-up:
Basic: {vars['basic_salary']:,}
HRA: {vars['hra']:,}
Telephone & Internet: {vars['telephone_internet']:,}
Academic Allowance: {vars['academic_allowance']:,}
Provident Fund (Employer's Contribution): {vars['pf_contribution']:,}
LTA: {vars['lta']:,}
Medical: {vars['medical']:,}
Transport Allowance: {vars['transport_allowance']:,}

Total: {total_allowances:,}
Additional Pay: {vars['additional_pay']:,}
Gross Salary/CTC: {vars['monthly_ctc']:,}

1. Provident Fund contribution will be made in accordance with statutory provisions.
2. Allowances (Transport, Communication, Academic, Medical) are subject to the policies of IILM University and may vary as per applicable norms.
3. Taxes, where applicable, will be deducted at source as per the Income Tax Act.
"""
    
    @staticmethod
    def _generate_visiting_faculty_offer(vars: Dict[str, Any]) -> str:
        """Generate Visiting Faculty Offer Letter content"""
        return f"""
{vars['date']}

{vars['title']} {vars['faculty_name']},
{vars['address_line1']}
{vars.get('address_line2', '')}
{vars.get('address_line3', '')}
Phone: {vars['phone']}

Dear {vars['title']} {vars['faculty_name']},

We are delighted to offer you the position of Visiting Faculty and invite you to teach a course for the programs in the School of Management, IILM University Gurugram, for the period beginning {vars['start_period']} till {vars['end_period']}.

Course allocation would be subject to mutual agreement and as per the needs of the School of Management. Please find enclosed (Annexure -1) the details of the course along with the terms and conditions of the engagement. We kindly request you to indicate your acceptance of these terms and conditions by signing and returning a copy of this letter.

For all matters related to your course, the Manager from the Program Office/ Program Coordinator/ Dean / Director - School of Management, IILM University Gurugram, will be your point of contact.

We look forward to a long-term and mutually beneficial association with you. Please note that the other formalities to be complied with & documents to be provided will be as per the enclosed Annexure – 2.

Yours Sincerely,
For the School of Management, IILM University, Gurugram.

{vars['director_name']}
Director – School of Management

I hereby accept the above offer.

Annexure - 1
Terms and Conditions for Teaching Engagement

Section A - Course Details
Title of the Course: {vars.get('course_title', 'Course allocation would be subject to mutual agreement and as per the needs of the School of Management.')}
Name of Visiting Faculty: {vars['faculty_name']}
Programme: {vars.get('programme', 'Shall be shared by the Program Coordinator/ Dean / Director, School of Management.')}
Total Hours: {vars.get('total_hours', 'TBD')}
No. of Session: {vars.get('no_of_sessions', 'TBD')}

Section C - Professional Fees
School of Management, IILM University, Gurugram will pay a professional fee of Rs. {vars['fee_per_session']:,}/- per session. You will raise an invoice for the total amount in the name of the School of Management, IILM University, Gurugram. The invoice should include clear details of your permanent account number (PAN). Payment, after deduction of applicable taxes (TDS), will be made within 30 days from the date of receipt of the final consolidated evaluated marks, following the successful conduct of the course.

Annexure – 2
List of Documents to be provided to the HR Dept.

1. Joining Report
2. School of Management Application forms 1 and 2 (if not already provided)
3. Brief Profile (300-400 words).
4. Self–attested photocopies of all the documents related to your qualification & work experience
5. 2 passport size photographs.
6. Self –Self-attested photocopy of Pan Card.
7. Self–attested Photocopy of Aadhaar Card.

In case of any query, please contact the undersigned.

{vars['hr_contact_name']}
Sr. Manager - HR
School of Management, IILM University, Gurugram
Mobile: {vars['hr_mobile']}
Email: {vars['hr_email']}
"""
    
    @staticmethod
    def _generate_show_cause_day1(vars: Dict[str, Any]) -> str:
        """Generate Show Cause Notice Day 1 content"""
        return f"""
16-18, Knowledge Park II,
Greater Noida
Uttar Pradesh 201306
www.iilm.ac.in

SHOW CAUSE NOTICE -1

Date: {vars['date']}

To,
{vars['employee_code']}
{vars['employee_name']}
{vars['designation']}
{vars['department']}
IILM University

Subject: Show Cause Notice for Unauthorised Absence from Duty

Dear {vars['employee_name']},

It has been observed that you have been absent from duty without any prior intimation or approval from your reporting authority for the past seven (7) consecutive working days, i.e., from {vars['absence_start_date']} to {vars['absence_end_date']}.

Your absence without authorization or information is in violation of the rules and code of conduct of the University and is viewed seriously. As a member of the academic/non-academic staff, you are expected to maintain regular attendance and follow due process for leave requests.

You are hereby called upon to submit a written explanation within 48 hours from the receipt of this notice, explaining the reason for your unauthorised absence and why disciplinary action should not be initiated against you for dereliction of duty and violation of service rules.

Failure to respond within the stipulated time will be presumed that you have no justification to offer, and further disciplinary action may be taken as deemed appropriate by the University.

Kindly treat this matter as urgent.

HR department
"""
    
    @staticmethod
    def _generate_show_cause_day7(vars: Dict[str, Any]) -> str:
        """Generate Show Cause Notice Day 7 content"""
        return f"""
16-18, Knowledge Park II,
Greater Noida
Uttar Pradesh 201306
www.iilm.ac.in

Final Show Cause Notice – After 7 Days of Continued Unauthorised Absence

Date: {vars['date']}

To,
{vars['employee_name']}
{vars['designation']}
{vars['department']}
IILM University

Subject: Final Show Cause Notice for Continued Absence from Duty

Dear {vars['employee_name']},

This is in continuation to our earlier communication dated {vars['previous_notice_date']}, wherein you were asked to explain your absence from duty without prior intimation or approval since {vars['absence_start_date']}.

Despite the issuance of the notice and lapse of more than seven (7) days, you have neither reported back to duty nor submitted any formal communication or justification for your continued absence. This conduct reflects a serious lapse in professional responsibility and a disregard for University norms.

You are hereby given a final opportunity to show cause, in writing, within 48 hours from receipt of this notice, explaining the reason for your continued absence and why strict disciplinary action, including termination of service, should not be initiated against you.

Please note that if you fail to respond within the stipulated time, it will be presumed that you have abandoned your duties, and the University shall proceed with disciplinary action in accordance with applicable rules and regulations without any further notice.

This may be treated as a final reminder in this regard.

HR department
"""
    
    @staticmethod
    def _generate_termination_letter(vars: Dict[str, Any]) -> str:
        """Generate Termination Letter content"""
        return f"""
16-18, Knowledge Park II,
Greater Noida
Uttar Pradesh 201306
www.iilm.ac.in

Termination of Employment – Continued Unauthorised Absence

Date: {vars['date']}

To,
{vars['employee_code']}
{vars['employee_name']}
{vars['designation']}
{vars['department']}
IILM University

Subject: Termination of Employment on Grounds of Continued Unauthorised Absence

Dear {vars['employee_name']},

This is with reference to the repeated unauthorised absence from your duties since {vars['absence_start_date']}, despite prior communications and opportunities provided to you to explain your absence.

You were issued a Show Cause Notice dated {vars['first_notice_date']} and a Final Show Cause Notice dated {vars['final_notice_date']}, asking you to report to work and provide a written explanation. However, you have failed to respond and have not resumed your duties.

Your continued absence from duty without prior approval or valid justification is in violation of IILM University's service rules, employee code of conduct, and the terms of your appointment letter. This conduct amounts to abandonment of service.

Accordingly, the University has decided to terminate your employment with immediate effect, in line with the applicable rules and regulations.

You are directed to return any University property, materials, or documents in your possession, and to settle all pending dues, if any, with the HR Department within {vars['settlement_days']} working days from the receipt of this letter. Your final settlement will be processed thereafter, subject to clearance of all liabilities.

We regret that this action has become necessary and wish you the best for your future endeavors.

Sincerely,
Authorized Signatory
"""
