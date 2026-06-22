import datetime
import time

# =================================================================
# Project 2 - AI Study Buddy (Rule-Based Chat Assistant)
# ------------------------------------------------------------------

# This is a simple rule-based chatbot that interacts with the user based on predefined responses.
user_name = input("Enter your name to start: ").strip()
if not user_name:
    user_name = "Buddy"  # Fallback name if left blank

# --- Step 1: Time-based greeting ---
hour = datetime.datetime.now().hour

if 5 <= hour < 12:
    print(f"Good morning, {user_name}! ☀️")
elif 12 <= hour < 17:
    print(f"Good afternoon, {user_name}! 🌤️")
elif 17 <= hour < 21:
    print(f"Good evening, {user_name}! 🌆")
else:
    print(f"Good night, {user_name}! 🌙")

# --------------------

print(f"\n🤖 Hello! I am {user_name}'s Study Buddy!")
print("You can talk to me. Type 'bye' anytime to exit.\n")


# --- Step 2: Chatbot memory (dictionary of responses) ---
# dynamic values reflect the input name instantly
responses = {
    "hello": f"Hi there! How can I help you today, {user_name}?",
    "who are you": f"I'm your friendly AI Study Buddy created for {user_name}.",
    "how are you": "I'm just code, but I feel great when you run me!",
    "motivate me": "Keep going! Every bug you fix makes you a better coder 💪",
    "python": "Python is powerful - it can do AI, automation, and much more!",
    "sad": "Don't worry! Even code breaks sometimes, but it always runs again 😊",
    "happy": "That's great to hear! Keep that positive energy going 🎉",
    "time": f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}",
    "bye": f"Goodbye {user_name}! Keep learning and keep smiling 😊"
}


# --- Step 3: Function to find matching response ---
def get_response(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return responses[key]
    return "Hmm... I'm not sure about that yet, but I'll learn soon!"


# --- Step 4: Main chat loop ---
while True:
    user = input(f"{user_name}: ")
    
    # If the user directly types nothing, just continue the loop
    if not user.strip():
        continue
        
    reply = get_response(user)
    time.sleep(0.7)  # slight delay for realistic feel
    print("Bot Answer:", reply)
    
    if "bye" in user.lower():
        break