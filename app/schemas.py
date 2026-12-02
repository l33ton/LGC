from pydantic import BaseModel, ConfigDict, model_validator, ValidationError
from enum import StrEnum

class Priority(StrEnum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    
class Category(StrEnum):
    DELIVERY = "delivery"
    ДОСТАВКА = "доставка"
    REFUND = "refund"
    ВЪЗСТАНОВЯВАНЕ_НА_СУМА = "възстановяване-на-сума"
    BUSINESS_RELATED = "business-related"
    БИЗНЕС_ЗАПИТВАНИЯ = "бизнес-запитвания"
    PRAISE = "praise"
    ПОХВАЛА = "похвала"
    CLAIMS = "claims"
    РЕКЛАМАЦИИ = "рекламации"
    INVOICES = "invoices"
    ФАКТУРИ = "фактури"
    INSUFFICIENT_INFORMATION = "insufficient-information"
    НЕДОСТАТЪЧНА_ИНФОРМАЦИЯ = "недостатъчна-информация"
    WARRANTS = "warrants"
    ГАРАНЦИИ = "гаранции"
    SITE_PROBLEMS = "site-problems"
    ПРОБЛЕМ_СЪС_САЙТА = "проблем-със-сайта"
    RETURNS = "returns"
    ВРЪЩАНЕ = "връщане"
    OTHER = "other"
    ДРУГИ = "други"

class ModelResponseBase(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    priority: Priority
    category: Category
    safety_risk: bool
    needs_clarification: bool

    @model_validator(mode='after')
    def check_safety_risk(self):
        if self.safety_risk:
            raise ValueError("Testing")
        return self

    # @model_validator(mode='after')
    # def check_safety_risk_and_priority(self):
    #     if self.safety_risk == True and self.priority != Priority.HIGH:
    #         raise ValueError("Safety risk must be with HIGH priority")
    #     return self