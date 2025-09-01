"""
Salary calculation module using LLM for IILM Letter Generator
"""
import json
import streamlit as st
import openai
from typing import Dict
from config import Config

class SalaryCalculator:
    """LLM-based salary calculator for Indian university faculty"""
    
    def __init__(self):
        """Initialize the salary calculator with OpenAI client"""
        self.client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)
    
    def calculate_salary_breakdown(self, ctc: float, position: str) -> Dict[str, int]:
        """
        Use LLM to calculate salary breakdown based on CTC and position
        
        Args:
            ctc (float): Monthly CTC amount
            position (str): Faculty position
            
        Returns:
            Dict[str, int]: Salary breakdown components
        """
        prompt = self._create_salary_prompt(ctc, position)
        
        try:
            response = self.client.chat.completions.create(
                model=Config.MODEL_NAME,
                messages=[
                    {"role": "system", "content": "You are a salary calculation expert for Indian universities. Always respond with valid JSON only."},
                    {"role": "user", "content": prompt}
                ],
                temperature=Config.TEMPERATURE
            )
            
            # Parse the JSON response
            salary_breakdown = json.loads(response.choices[0].message.content)
            
            # Ensure all values are integers
            for key in salary_breakdown:
                salary_breakdown[key] = int(salary_breakdown[key])
            
            return salary_breakdown
            
        except Exception as e:
            st.error(f"Error calculating salary breakdown: {str(e)}")
            # Fallback calculation
            return self._fallback_salary_calculation(ctc)
    
    def _create_salary_prompt(self, ctc: float, position: str) -> str:
        """Create prompt for LLM salary calculation"""
        return f"""
        You are a salary calculation expert for an Indian university. Calculate the salary breakdown for a faculty position with the following details:
        
        Position: {position}
        Monthly CTC: ₹{ctc:,.2f}
        
        Please provide a realistic salary breakdown following Indian university standards. The breakdown should include:
        - Basic Salary (typically 40-50% of CTC)
        - HRA (House Rent Allowance, typically 20-25% of basic)
        - Telephone & Internet allowance
        - Academic Allowance
        - Provident Fund contribution (employer's part)
        - LTA (Leave Travel Allowance)
        - Medical allowance
        - Transport Allowance
        - Additional Pay (to balance the total)
        
        The sum of all components should equal the given CTC.
        
        Return the response in this exact JSON format:
        {{
            "basic_salary": amount,
            "hra": amount,
            "telephone_internet": amount,
            "academic_allowance": amount,
            "pf_contribution": amount,
            "lta": amount,
            "medical": amount,
            "transport_allowance": amount,
            "additional_pay": amount
        }}
        
        All amounts should be whole numbers (no decimals).
        """
    
    def _fallback_salary_calculation(self, ctc: float) -> Dict[str, int]:
        """
        Fallback salary calculation if LLM fails
        
        Args:
            ctc (float): Monthly CTC amount
            
        Returns:
            Dict[str, int]: Salary breakdown components
        """
        basic = int(ctc * 0.4)  # 40% of CTC
        hra = int(basic * 0.5)  # 50% of basic
        telephone_internet = 2000
        academic_allowance = 4000
        pf_contribution = int(basic * 0.12)  # 12% of basic
        lta = 1800
        medical = 5100
        transport_allowance = 5100
        
        total_calculated = (basic + hra + telephone_internet + academic_allowance + 
                          pf_contribution + lta + medical + transport_allowance)
        additional_pay = int(ctc - total_calculated)
        
        return {
            "basic_salary": basic,
            "hra": hra,
            "telephone_internet": telephone_internet,
            "academic_allowance": academic_allowance,
            "pf_contribution": pf_contribution,
            "lta": lta,
            "medical": medical,
            "transport_allowance": transport_allowance,
            "additional_pay": additional_pay
        }
    
    def display_salary_breakdown(self, salary_breakdown: Dict[str, int]) -> None:
        """
        Display salary breakdown in Streamlit UI
        
        Args:
            salary_breakdown (Dict[str, int]): Salary components
        """
        st.subheader("📊 AI-Calculated Salary Breakdown:")
        col1, col2 = st.columns(2)
        
        with col1:
            st.write(f"**Basic Salary:** ₹{salary_breakdown['basic_salary']:,}")
            st.write(f"**HRA:** ₹{salary_breakdown['hra']:,}")
            st.write(f"**Telephone & Internet:** ₹{salary_breakdown['telephone_internet']:,}")
            st.write(f"**Academic Allowance:** ₹{salary_breakdown['academic_allowance']:,}")
            
        with col2:
            st.write(f"**PF Contribution:** ₹{salary_breakdown['pf_contribution']:,}")
            st.write(f"**LTA:** ₹{salary_breakdown['lta']:,}")
            st.write(f"**Medical:** ₹{salary_breakdown['medical']:,}")
            st.write(f"**Transport Allowance:** ₹{salary_breakdown['transport_allowance']:,}")
            st.write(f"**Additional Pay:** ₹{salary_breakdown['additional_pay']:,}")
