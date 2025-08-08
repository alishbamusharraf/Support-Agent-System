import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load Gemini Key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Create Model
model = genai.GenerativeModel('gemini-1.5-pro')

# Simulate Context
class UserContext:
    def __init__(self, name, is_premium_user, issue_type):
        self.name = name
        self.is_premium_user = is_premium_user
        self.issue_type = issue_type

# Tools
def refund_tool(context):
    if context.is_premium_user:
        return f"✅ Refund processed for premium user {context.name}."
    return "❌ Refund is only available for premium users."

def restart_service_tool(context):
    if context.issue_type == "technical":
        return "🔄 Service restarted successfully."
    return "⚠️ Restart not available for your issue type."

def faq_tool():
    return "📖 Visit our help page at: https://support.example.com"

# Agents
def billing_agent(query, context):
    if "refund" in query.lower():
        return refund_tool(context)
    return "💰 Billing agent couldn't find a matching tool."

def technical_agent(query, context):
    if "restart" in query.lower():
        return restart_service_tool(context)
    return "🛠️ Technical agent couldn't find a matching tool."

def general_agent(query, context):
    return faq_tool()

# Triage Agent (using Gemini model) hang                
def triage_agent(query):
    prompt = f"""
You are a triage agent. Classify the user's query into one of: billing, technical, general.
Query: "{query}" hang horaha hai screen stuck hogyi
Just answer with one word.
"""
    response = model.generate_content(prompt)
    category = response.text.strip().lower()
    return category

# Main
def main():
    print("🎓 Welcome to Console Support System with Gemini AI!")

    name = input("Enter your name: ")
    premium = input("Are you a premium user? (yes/no): ").lower() == "yes"
    issue_type = input("What's your issue type? (billing/technical/general): ").lower()

    context = UserContext(name, premium, issue_type)

    while True:
        query = input("\n💬 Your question (or type 'exit' to quit): ")
        if query.lower() == 'exit':
            break

        category = triage_agent(query)
        print(f"\n🧠 Triage routed your query to: {category.capitalize()} Agent")

        if category == "billing":
            reply = billing_agent(query, context)
        elif category == "technical":
            reply = technical_agent(query, context)
        else:
            reply = general_agent(query, context)

        print(f"\n🤖 Agent Reply: {reply}")

if __name__ == "__main__":
    main()
