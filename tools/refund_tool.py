from agents import tool
from models.context_model import UserContext

@tool
def refund(context: UserContext):
    return f"Refund processed for premium user {context.name}."

@refund.is_enabled
def refund_enabled(context: UserContext):
    return context.is_premium_user
