# 🤖 Gemini AI Powered Multi-Agent Support System

A console-based AI assistant system using **Gemini 1.5 Pro API**, built to triage and route customer queries intelligently across multiple specialized agents (Billing, Technical, General). This simulates a real-world multi-agent AI support structure with input context and dynamic responses.

---

## 🚀 Features

- ✅ Triage system powered by **Gemini AI**
- 🧠 Context-aware responses based on user profile (premium or not, issue type)
- 🧾 Billing, 🔧 Technical, and 📚 General support agents
- 🔄 Agent routing logic using Gemini’s classification
- 🛠️ Modular and expandable tool-based system
- 👤 Maintains user-specific context

---

## 🧠 Agents Involved

1. **Triage Agent (Gemini AI)**
   - Uses Gemini 1.5 Pro to classify user queries into `billing`, `technical`, or `general`

2. **Billing Agent**
   - Handles refund queries
   - Only allows refunds for premium users

3. **Technical Agent**
   - Restarts services for technical issues

4. **General Agent**
   - Answers FAQs or redirects to a support link

---

## 🔧 Tools

| Tool                  | Functionality                                                  |
|-----------------------|----------------------------------------------------------------|
| `refund_tool`         | Processes refunds for premium users only                      |
| `restart_service_tool`| Restarts services for technical issues                        |
| `faq_tool`            | Provides a help page link                                     |

---

## 🧰 Tech Stack

- Python 3.10+
- [Google Generative AI (Gemini 1.5 Pro)](https://ai.google.dev/)
- `python-dotenv` for API key management

---

## 📥 Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/gemini-multi-agent-support.git
cd gemini-multi-agent-support
