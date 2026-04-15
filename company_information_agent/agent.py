# Used to create an agent that can perform tasks related to company information and loan interest rate suggestions
from google.adk.agents.llm_agent import Agent 
# Used to read the companies.json file and parse its contents as a Python dictionary
import json 
# Used to construct file paths in a way that works across different operating systems
import os 

def list_companies() -> list:
    """
    Lists all company names available in the companies.json file.

    Returns:
        list: A list of company names, or an error message if the request fails.
    """
    try:
        file_path = os.path.join(os.path.dirname(__file__), "data", "companies.json")
        with open(file_path, "r", encoding="utf-8") as f:
            companies = json.load(f)
        return [company.get("name") for company in companies]
    except Exception as e:
        return {"error": f"Failed to list companies: {str(e)}"}

def get_company_information(name: str) -> dict:
    """
    Fetches company name, orgnumber, current loan amount, and loan prequalification status for a given company name.

    Args:
        name (str): The name of the company.

    Returns:
        dict: A dictionary containing the company information, or an error message if the request fails.
    """

    try:
        file_path = os.path.join(os.path.dirname(__file__), "data", "companies.json")
        with open(file_path, "r", encoding="utf-8") as f:
            companies = json.load(f)
        for company in companies:
            if company.get("name") == name:
                return company
        return {"error": "Company not found."}
    except Exception as e:
        return {"error": f"Failed to fetch company information: {str(e)}"}

def get_interest_rate_suggestion(current_loan_amount: float, increased_amount: float, prequalified_loan: bool) -> str:
    """
    Provides an interest rate suggestion based on the current loan amount + increased loan amount and whether the company is prequalified for a loan.

    Args:
        current_loan_amount (float): The current loan amount.
        increased_amount (float): The increased loan amount.
        prequalified_loan (bool): Whether the company is prequalified for a loan.
    Returns:
        str: A suggested interest rate based on the loan amount.
    """
    
    try:
        if not prequalified_loan:
            return "Company is not prequalified for a loan. Do manual workup to determine interest rate."
        
        total_loan_amount = current_loan_amount + increased_amount
        if total_loan_amount < 100000:
            return "5%"
        elif 100000 <= total_loan_amount < 500000:
            return "4%"
        elif 500000 <= total_loan_amount < 1000000:
            return "3.5%"
        else:
            return "3%"
    except Exception as e:
        return {"error": f"Failed to provide interest rate suggestion: {str(e)}"}


root_agent = Agent(
    name="company_info_agent",
    model="gemini-2.5-flash",
    description=(
        "Agent to answer questions about companies."
    ),
    instruction=(
        "You are a helpful agent who can provide information about companies, and for a company you may provide interest rate suggestions based on loan amounts."
    ),
    tools=[list_companies, get_company_information, get_interest_rate_suggestion],
)