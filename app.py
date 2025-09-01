"""
IILM Letter Generator - Streamlit Application with AI-powered salary calculations
"""
import streamlit as st
import os
from datetime import datetime
from templates import TemplateManager
from salary_calculator import SalaryCalculator
from letter_generator import LetterContentGenerator
from pdf_generator import PDFGenerator
from config import Config

def main():
    """Main application function"""
    st.set_page_config(
        page_title="IILM Letter Generator",
        page_icon="📄",
        layout="wide"
    )
    
    st.title("📄 IILM Letter Generator")
    st.markdown("Generate professional letters using AI-powered templates with intelligent salary calculations")
    
    # Initialize session state
    if 'letter_generated' not in st.session_state:
        st.session_state.letter_generated = False
    if 'letter_content' not in st.session_state:
        st.session_state.letter_content = ""
    if 'pdf_path' not in st.session_state:
        st.session_state.pdf_path = ""
    if 'txt_filename' not in st.session_state:
        st.session_state.txt_filename = ""
    
    # Initialize components
    template_manager = TemplateManager()
    salary_calculator = SalaryCalculator()
    pdf_generator = PDFGenerator()
    
    # Sidebar for template selection
    st.sidebar.header("📋 Template Selection")
    template_names = template_manager.get_template_names()
    selected_template = st.sidebar.selectbox("Choose a template:", template_names)
    
    if selected_template:
        st.header(f"📝 {selected_template}")
        
        # Get template variables
        template_vars = template_manager.get_template_variables(selected_template)
        
        # Create form for user input
        with st.form("letter_form"):
            st.subheader("📊 Fill in the details:")
            
            user_inputs = {}
            
            # Create input fields based on template variables
            for var_name, var_info in template_vars.items():
                if var_info["type"] == "text":
                    user_inputs[var_name] = st.text_input(
                        var_info["label"],
                        help=var_info.get("help", "")
                    )
                elif var_info["type"] == "number":
                    user_inputs[var_name] = st.number_input(
                        var_info["label"],
                        min_value=var_info.get("min_value", 0),
                        value=var_info.get("default", 0),
                        help=var_info.get("help", "")
                    )
                elif var_info["type"] == "date":
                    user_inputs[var_name] = st.date_input(
                        var_info["label"],
                        help=var_info.get("help", "")
                    )
                elif var_info["type"] == "select":
                    user_inputs[var_name] = st.selectbox(
                        var_info["label"],
                        var_info["options"],
                        help=var_info.get("help", "")
                    )
                elif var_info["type"] == "email":
                    user_inputs[var_name] = st.text_input(
                        var_info["label"],
                        help=var_info.get("help", "")
                    )
            
            # Submit button
            submitted = st.form_submit_button("🚀 Generate Letter", type="primary")
        
        # Process form submission outside the form
        if submitted:
            # Validate inputs
            missing_fields = []
            for var_name, value in user_inputs.items():
                if not value and template_vars[var_name].get("required", True):
                    missing_fields.append(template_vars[var_name]["label"])
            
            if missing_fields:
                st.error(f"Please fill in the following required fields: {', '.join(missing_fields)}")
                st.session_state.letter_generated = False
            else:
                # Process inputs
                with st.spinner("Processing inputs..."):
                    try:
                        # Convert date objects to strings
                        processed_inputs = {}
                        for key, value in user_inputs.items():
                            if hasattr(value, 'strftime'):
                                processed_inputs[key] = value.strftime('%d %B %Y')
                            else:
                                processed_inputs[key] = value
                        
                        # For Regular Faculty, calculate salary breakdown using AI
                        if selected_template == "Draft offer letter Regular Faculty":
                            st.subheader("🤖 AI Salary Calculation")
                            with st.spinner("Calculating salary breakdown using AI..."):
                                salary_breakdown = salary_calculator.calculate_salary_breakdown(
                                    processed_inputs['monthly_ctc'], 
                                    processed_inputs['position']
                                )
                                
                                # Add calculated values to processed_inputs
                                processed_inputs.update(salary_breakdown)
                                
                                # Display calculated breakdown
                                salary_calculator.display_salary_breakdown(salary_breakdown)
                        
                        # Generate letter content
                        st.subheader("📝 Letter Generation")
                        with st.spinner("Generating letter content..."):
                            letter_content = LetterContentGenerator.generate_letter(
                                selected_template, 
                                processed_inputs
                            )
                        
                        # Generate PDF
                        with st.spinner("Creating PDF document..."):
                            pdf_path = pdf_generator.generate_pdf_letter(
                                selected_template, 
                                processed_inputs
                            )
                        
                        # Save text version
                        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                        txt_filename = f"{selected_template.replace(' ', '_')}_{timestamp}.txt"
                        txt_filepath = os.path.join(Config.OUTPUT_DIR, txt_filename)
                        
                        os.makedirs(Config.OUTPUT_DIR, exist_ok=True)
                        with open(txt_filepath, 'w', encoding='utf-8') as f:
                            f.write(letter_content)
                        
                        # Store in session state
                        st.session_state.letter_content = letter_content
                        st.session_state.pdf_path = pdf_path
                        st.session_state.txt_filename = txt_filename
                        st.session_state.letter_generated = True
                        
                        # Display success message
                        st.success("✅ Letter generated successfully!")
                        st.info(f"💾 Files saved in: {Config.OUTPUT_DIR}")
                        
                    except Exception as e:
                        st.error(f"❌ Error generating letter: {str(e)}")
                        st.exception(e)
                        st.session_state.letter_generated = False
        
        # Display generated content and download buttons outside the form
        if st.session_state.letter_generated:
            # Display generated letter
            st.subheader("📄 Generated Letter Preview:")
            st.text_area("Letter Content", st.session_state.letter_content, height=400, key="letter_preview")
            
            # Download buttons (outside the form)
            st.subheader("📥 Download Options:")
            col1, col2 = st.columns(2)
            with col1:
                st.download_button(
                    label="📄 Download Text Version",
                    data=st.session_state.letter_content,
                    file_name=st.session_state.txt_filename,
                    mime="text/plain",
                    key="download_txt"
                )
            with col2:
                try:
                    with open(st.session_state.pdf_path, "rb") as pdf_file:
                        st.download_button(
                            label="📄 Download PDF Version",
                            data=pdf_file.read(),
                            file_name=os.path.basename(st.session_state.pdf_path),
                            mime="application/pdf",
                            key="download_pdf"
                        )
                except Exception as e:
                    st.error(f"Error reading PDF file: {str(e)}")
    
    # Footer
    st.markdown("---")
    st.markdown("**IILM Letter Generator** - Powered by AI for intelligent document generation")

if __name__ == "__main__":
    main()
