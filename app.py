from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import json
import os

load_dotenv()

# Load knowledge base
with open("knowledge_base.json", "r") as f:
    kb = json.load(f)

# Initialize LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Memory (state)
state = {
    "intent": None,
    "name": None,
    "email": None,
    "platform": None,
    "lead_stage": 0  # 0=none, 1=name, 2=email, 3=platform
}

# -------- Intent Detection --------
def detect_intent(user_input):
    user_input = user_input.lower()

    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return "greeting"
    elif any(word in user_input for word in ["price", "cost", "plan"]):
        return "inquiry"
    elif any(word in user_input for word in ["buy", "subscribe", "start", "pro plan", "sign up"]):
        return "high_intent"
    else:
        return "general"

# -------- RAG Retrieval --------
def retrieve_info(query):
    query = query.lower()

    if "basic" in query:
        return kb["pricing"]["basic"]
    elif "pro" in query:
        return kb["pricing"]["pro"]
    elif "refund" in query:
        return kb["policies"]["refund"]
    elif "support" in query:
        return kb["policies"]["support"]
    else:
        return kb["pricing"]

# -------- Tool (Lead Capture) --------
def mock_lead_capture(name, email, platform):
    print(f"\n✅ Lead captured successfully: {name}, {email}, {platform}\n")

# -------- Chat Loop --------
def chat():
    print("🤖 AutoStream AI Agent (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        intent = detect_intent(user_input)

        # ---- Greeting ----
        if intent == "greeting":
            print("Bot: Hello! 👋 How can I help you with AutoStream today?")

        # ---- Inquiry (RAG) ----
        elif intent == "inquiry":
            data = retrieve_info(user_input)

            if isinstance(data, dict) and "price" in data:
                response = f"Plan costs {data['price']} with features: {', '.join(data['features'])}"
            else:
                response = str(data)

            print(f"Bot: {response}")

        # ---- High Intent ----
        elif intent == "high_intent" or state["lead_stage"] > 0:
            state["intent"] = "high_intent"

            # Step 1: Ask Name
            if state["lead_stage"] == 0:
                print("Bot: Great! Let's get you started. What's your name?")
                state["lead_stage"] = 1

            # Step 2: Capture Name
            elif state["lead_stage"] == 1:
                state["name"] = user_input
                print("Bot: Please provide your email address.")
                state["lead_stage"] = 2

            # Step 3: Capture Email
            elif state["lead_stage"] == 2:
                state["email"] = user_input
                print("Bot: Which platform do you create content on? (YouTube/Instagram/etc.)")
                state["lead_stage"] = 3

            # Step 4: Capture Platform + Call Tool
            elif state["lead_stage"] == 3:
                state["platform"] = user_input

                mock_lead_capture(
                    state["name"],
                    state["email"],
                    state["platform"]
                )

                print("Bot: 🎉 You're all set! Our team will contact you soon.")

                # Reset state
                state["lead_stage"] = 0

        else:
            print("Bot: I'm here to help! Ask me about pricing or plans.")

# Run app
if __name__ == "__main__":
    chat()