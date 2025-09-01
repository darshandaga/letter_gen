# IILM Letter Generator

An AI-powered letter generation system for IILM University that creates professional letters from templates with intelligent variable substitution and automated salary calculations.

## 🌟 Features

- **AI-Powered Salary Calculations**: Uses OpenAI GPT to intelligently calculate salary breakdowns for faculty positions
- **Template-Based Generation**: Supports multiple letter templates including offer letters, show cause notices, and termination letters
- **Professional PDF Output**: Generates formatted PDF documents with tables and proper styling
- **Interactive Web Interface**: User-friendly Streamlit interface for easy letter generation
- **Variable Substitution**: Dynamic content generation based on user inputs
- **Multiple Output Formats**: Both text and PDF versions of generated letters

## 📋 Supported Templates

1. **Draft Offer Letter Regular Faculty** - Complete offer letters with AI-calculated salary breakdowns
2. **Offer Letter Format for Visiting Faculty** - Visiting faculty appointment letters
3. **Show Cause Notice Day 1** - Initial disciplinary notices
4. **Show Cause Notice Day 7** - Follow-up disciplinary notices
5. **Termination Letter** - Employment termination letters

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. Clone the repository:
```bash
git clone https://github.com/darshandaga/offer_letter_generator.git
cd offer_letter_generator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

4. Run the application:
```bash
streamlit run app.py
```

5. Open your browser and navigate to `http://localhost:8501`

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root with the following variables:

```env
OPENAI_API_KEY=your_openai_api_key_here
MODEL_NAME=gpt-3.5-turbo
TEMPERATURE=0.3
OUTPUT_DIR=generated_letters
```

### Template Configuration

Templates are configured in `templates.py` with the following structure:

```python
{
    "template_name": {
        "variables": {
            "variable_name": {
                "label": "Display Label",
                "type": "text|number|date|select|email",
                "required": True|False,
                "options": [...],  # for select type
                "help": "Help text"
            }
        }
    }
}
```

## 🏗️ Architecture

The application follows a modular architecture:

```
├── app.py                 # Main Streamlit application
├── config.py             # Configuration management
├── templates.py          # Template definitions and management
├── salary_calculator.py  # AI-powered salary calculations
├── letter_generator.py   # Letter content generation
├── pdf_generator.py      # PDF document creation
├── data/                 # Template PDF files
└── generated_letters/    # Output directory
```

### Key Components

- **TemplateManager**: Manages template configurations and variable definitions
- **SalaryCalculator**: Uses OpenAI API to calculate realistic salary breakdowns
- **LetterContentGenerator**: Generates letter content from templates and variables
- **PDFGenerator**: Creates professionally formatted PDF documents

## 💡 Usage Examples

### Generating a Regular Faculty Offer Letter

1. Select "Draft offer letter Regular Faculty" from the template dropdown
2. Fill in the required information:
   - Employee details (name, code, address)
   - Position and campus information
   - Monthly CTC amount
   - Joining date and signatory details
3. Click "Generate Letter"
4. The AI will automatically calculate the salary breakdown
5. Download both text and PDF versions

### AI Salary Calculation

The system uses OpenAI's GPT model to calculate realistic salary breakdowns based on:
- Position type (Professor, Associate Professor, etc.)
- Monthly CTC amount
- Indian university salary standards

The AI considers standard components like:
- Basic Salary (40-50% of CTC)
- HRA (House Rent Allowance)
- Academic Allowance
- Provident Fund contributions
- Medical and Transport allowances
- Additional pay to balance the total

## 🔒 Security

- API keys are stored in environment variables
- Generated files are saved locally
- No sensitive data is transmitted except to OpenAI for salary calculations

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 Adding New Templates

To add a new template:

1. Add the template configuration to `templates.py`
2. Create the letter generation logic in `letter_generator.py`
3. Add PDF formatting logic in `pdf_generator.py` (if needed)
4. Test the template through the web interface

## 🐛 Troubleshooting

### Common Issues

1. **OpenAI API Error**: Ensure your API key is valid and has sufficient credits
2. **PDF Generation Error**: Check that all required fields are filled
3. **Template Not Found**: Verify template name matches exactly in configuration

### Error Handling

The application includes comprehensive error handling:
- Fallback salary calculations if AI fails
- Input validation for required fields
- Graceful error messages for users

## 📊 Output Examples

Generated letters include:
- Professional formatting
- University letterhead information
- Proper date formatting
- Salary breakdown tables (for offer letters)
- Signature sections
- Terms and conditions

## 🔄 Updates

- **v1.0**: Initial release with basic template support
- **v2.0**: Added AI-powered salary calculations
- **v2.1**: Enhanced PDF generation with tables and styling

## 📞 Support

For support or questions:
- Create an issue on GitHub
- Contact the development team
- Check the documentation for common solutions

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- IILM University for template requirements
- OpenAI for AI-powered calculations
- Streamlit for the web interface framework
- ReportLab for PDF generation capabilities
