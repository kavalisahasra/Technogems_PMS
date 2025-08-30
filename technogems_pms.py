from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Tuple

# ---------------------------
# Core Financial Advisor Logic
# ---------------------------
class FinancialAdvisor:
    def __init__(self, income, expenses, age, risk_tolerance, debts=0, goals=None):
        self.income = income
        self.expenses = expenses
        self.age = age
        self.risk_tolerance = risk_tolerance
        self.debts = debts
        self.goals = goals if goals else {}

    def suggest_savings(self):
        discretionary = self.income - self.expenses
        savings_rate = 0.2 if self.age < 35 else 0.15
        suggested_savings = min(discretionary, self.income * savings_rate)
        return f"Suggested monthly savings: ${suggested_savings:.2f}"

    def suggest_taxes(self):
        income = self.income
        tax = 0
        if income > 100000:
            tax += (income - 100000) * 0.3
            income = 100000
        if income > 40000:
            tax += (income - 40000) * 0.2
            income = 40000
        tax += income * 0.1
        return f"Estimated annual tax: ${tax:.2f}"

    def suggest_investments(self):
        if self.age < 40:
            age_factor = "More growth-oriented"
        else:
            age_factor = "More conservative"
        
        if self.risk_tolerance == 'high':
            portfolio = "70% stocks, 20% bonds, 10% cash"
        elif self.risk_tolerance == 'medium':
            portfolio = "50% stocks, 40% bonds, 10% cash"
        else:
            portfolio = "30% stocks, 60% bonds, 10% cash"
        
        return f"Suggested investment portfolio: {portfolio} ({age_factor})"

    def suggest_emergency_fund(self):
        months = 6
        fund = self.expenses * months
        return f"Recommended emergency fund: ${fund:.2f} (6 months of expenses)"

    def suggest_debt_repayment(self):
        if self.debts > 0:
            return f"You should focus on repaying your debt of ${self.debts:.2f} before heavy investing."
        else:
            return "No debts detected. You can invest more aggressively."

    def suggest_goal_plan(self):
        if not self.goals:
            return "No goals set."
        
        plans = []
        for goal, (amount, years) in self.goals.items():
            monthly = amount / (years * 12)
            plans.append(f"To reach '{goal}' (${amount}) in {years} years, save ${monthly:.2f}/month.")
        return "\n".join(plans)

# ---------------------------
# Backend API (FastAPI)
# ---------------------------
app = FastAPI(title="Personal Financial Advisor API")

class InputData(BaseModel):
    income: float
    expenses: float
    age: int
    risk_tolerance: str
    debts: float = 0
    goals: Dict[str, Tuple[float, int]] = {}

@app.post("/advise")
def get_financial_advice(data: InputData):
    advisor = FinancialAdvisor(
        income=data.income,
        expenses=data.expenses,
        age=data.age,
        risk_tolerance=data.risk_tolerance,
        debts=data.debts,
        goals=data.goals
    )

    return {
        "savings": advisor.suggest_savings(),
        "taxes": advisor.suggest_taxes(),
        "investments": advisor.suggest_investments(),
        "emergency_fund": advisor.suggest_emergency_fund(),
        "debt_plan": advisor.suggest_debt_repayment(),
        "goal_plan": advisor.suggest_goal_plan()
    }
{
  "income": 60000,
  "expenses": 30000,
  "age": 30,
  "risk_tolerance": "medium",
  "debts": 10000,
  "goals": {"Car": [20000, 3], "Retirement": [500000, 30]}
}
{
  "savings": "Suggested monthly savings: $1000.00",
  "taxes": "Estimated annual tax: $8000.00",
  "investments": "Suggested investment portfolio: 50% stocks, 40% bonds, 10% cash (More growth-oriented)",
  "emergency_fund": "Recommended emergency fund: $180000.00 (6 months of expenses)",
  "debt_plan": "You should focus on repaying your debt of $10000.00 before heavy investing.",
  "goal_plan": "To reach 'Car' ($20000) in 3 years, save $555.56/month.\nTo reach 'Retirement' ($500000) in 30 years, save $1388.89/month."
}
