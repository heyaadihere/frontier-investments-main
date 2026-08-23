from typing import Dict, Any
import math

def calculate_sip_future_value(monthly_investment: float, annual_return_rate: float, years: int) -> Dict[str, Any]:
    """
    Calculate SIP future value with monthly compounding
    """
    monthly_rate = annual_return_rate / 12 / 100
    months = years * 12
    
    if monthly_rate == 0:
        future_value = monthly_investment * months
    else:
        # FV = P × [(1 + r)^n - 1] / r × (1 + r)
        future_value = monthly_investment * (((1 + monthly_rate) ** months - 1) / monthly_rate) * (1 + monthly_rate)
    
    total_invested = monthly_investment * months
    wealth_gained = future_value - total_invested
    
    return {
        "future_value": round(future_value, 2),
        "total_invested": round(total_invested, 2),
        "wealth_gained": round(wealth_gained, 2),
        "monthly_investment": monthly_investment,
        "years": years,
        "annual_return_rate": annual_return_rate
    }

def calculate_lumpsum_future_value(principal: float, annual_return_rate: float, years: int) -> Dict[str, Any]:
    """
    Calculate lumpsum investment future value
    """
    future_value = principal * ((1 + annual_return_rate / 100) ** years)
    wealth_gained = future_value - principal
    
    return {
        "future_value": round(future_value, 2),
        "principal": principal,
        "wealth_gained": round(wealth_gained, 2),
        "years": years,
        "annual_return_rate": annual_return_rate
    }

def calculate_retirement_corpus(current_age: int, retirement_age: int, monthly_expenses: float, 
                               inflation_rate: float, post_retirement_return: float, life_expectancy: int = 85) -> Dict[str, Any]:
    """
    Calculate required retirement corpus
    """
    years_to_retirement = retirement_age - current_age
    years_in_retirement = life_expectancy - retirement_age
    
    # Future monthly expenses at retirement
    future_monthly_expenses = monthly_expenses * ((1 + inflation_rate / 100) ** years_to_retirement)
    
    # Annual expenses at retirement
    future_annual_expenses = future_monthly_expenses * 12
    
    # Required corpus using present value of annuity formula
    monthly_return = post_retirement_return / 12 / 100
    months_in_retirement = years_in_retirement * 12
    
    if monthly_return == 0:
        required_corpus = future_annual_expenses * years_in_retirement
    else:
        # PV = PMT × [(1 - (1 + r)^-n) / r]
        required_corpus = future_monthly_expenses * ((1 - (1 + monthly_return) ** -months_in_retirement) / monthly_return)
    
    return {
        "required_corpus": round(required_corpus, 2),
        "future_monthly_expenses": round(future_monthly_expenses, 2),
        "future_annual_expenses": round(future_annual_expenses, 2),
        "years_to_retirement": years_to_retirement,
        "years_in_retirement": years_in_retirement,
        "current_age": current_age,
        "retirement_age": retirement_age
    }

def calculate_sip_for_goal(target_amount: float, years: int, annual_return_rate: float) -> Dict[str, Any]:
    """
    Calculate required monthly SIP to reach a target amount
    """
    monthly_rate = annual_return_rate / 12 / 100
    months = years * 12
    
    if monthly_rate == 0:
        monthly_sip = target_amount / months
    else:
        # P = FV × r / [((1 + r)^n - 1) × (1 + r)]
        monthly_sip = target_amount * monthly_rate / (((1 + monthly_rate) ** months - 1) * (1 + monthly_rate))
    
    total_investment = monthly_sip * months
    wealth_gained = target_amount - total_investment
    
    return {
        "monthly_sip_required": round(monthly_sip, 2),
        "total_investment": round(total_investment, 2),
        "wealth_gained": round(wealth_gained, 2),
        "target_amount": target_amount,
        "years": years,
        "annual_return_rate": annual_return_rate
    }

def calculate_emergency_fund(monthly_expenses: float, months_coverage: int = 6) -> Dict[str, Any]:
    """
    Calculate emergency fund requirement
    """
    total_required = monthly_expenses * months_coverage
    
    return {
        "emergency_fund_required": round(total_required, 2),
        "monthly_expenses": monthly_expenses,
        "months_coverage": months_coverage,
        "breakdown": {
            "housing": round(monthly_expenses * 0.30 * months_coverage, 2),
            "food_groceries": round(monthly_expenses * 0.20 * months_coverage, 2),
            "utilities": round(monthly_expenses * 0.10 * months_coverage, 2),
            "insurance": round(monthly_expenses * 0.15 * months_coverage, 2),
            "transportation": round(monthly_expenses * 0.10 * months_coverage, 2),
            "miscellaneous": round(monthly_expenses * 0.15 * months_coverage, 2)
        }
    }

def calculate_sip_vs_emi(amount: float, years: int, interest_rate: float, sip_return_rate: float) -> Dict[str, Any]:
    """
    Compare SIP investment vs EMI loan
    """
    months = years * 12
    
    # EMI Calculation
    monthly_interest = interest_rate / 12 / 100
    if monthly_interest == 0:
        emi = amount / months
    else:
        emi = amount * monthly_interest * ((1 + monthly_interest) ** months) / (((1 + monthly_interest) ** months) - 1)
    
    total_emi_paid = emi * months
    total_interest_paid = total_emi_paid - amount
    
    # SIP Calculation (investing same EMI amount)
    sip_result = calculate_sip_future_value(emi, sip_return_rate, years)
    
    # Difference
    net_difference = sip_result['future_value'] - amount
    
    return {
        "emi": {
            "monthly_emi": round(emi, 2),
            "total_paid": round(total_emi_paid, 2),
            "total_interest": round(total_interest_paid, 2),
            "principal": amount
        },
        "sip": {
            "monthly_investment": round(emi, 2),
            "future_value": sip_result['future_value'],
            "total_invested": sip_result['total_invested'],
            "wealth_gained": sip_result['wealth_gained']
        },
        "comparison": {
            "amount_available": amount,
            "sip_advantage": round(net_difference, 2),
            "emi_total_cost": round(total_interest_paid, 2)
        }
    }
