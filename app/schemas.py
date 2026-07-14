from pydantic import BaseModel

class LoanData(BaseModel):
    AMT_INCOME_TOTAL: float
    AMT_CREDIT: float
    AMT_ANNUITY: float
    AGE_YEARS: float
    EMPLOYMENT_YEARS: float
    DEBT_TO_INCOME: float
    ANNUITY_TO_INCOME: float
    INCOME_PER_FAMILY_MEMBER: float
    CREDIT_TO_GOODS_RATIO: float