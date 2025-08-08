from agents import tool
from models.context_model import UserContext

@tool
def restart_service(context: UserContext):
    return "Service has been restarted successfully."

@restart_service.is_enabled
def restart_service_enabled(context: UserContext):
    return context.issue_type == "technical"
