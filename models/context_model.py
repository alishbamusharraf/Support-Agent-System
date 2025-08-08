from pydantic import BaseModel

class UserContext(BaseModel):
    name: str
    is_premium_user: bool
    issue_type: str
