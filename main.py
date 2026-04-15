import requests
from fastapi import FastAPI, Request
import os 
from dotenv import load_dotenv
load_dotenv()
app = FastAPI()

# તમારું GitHub Token અહીં " " ની વચ્ચે પેસ્ટ કરો
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

@app.post("/webhook")
async def github_webhook(request: Request):
    data = await request.json()
    
    # જ્યારે નવી કોમેન્ટ બને ત્યારે જ આ કોડ ચાલશે
    if "comment" in data and data.get("action") == "created":
        comment_body = data["comment"]["body"]
        
        # ચેક કરો કે આપણો કીવર્ડ કોમેન્ટમાં છે
        if "@ayush-review-this" in comment_body:
            # ૧. એનાલિસિસ કરો
            analysis_report = analyze_text(comment_body)
            
            # ૨. GitHub ની કોમેન્ટ URL મેળવો
            # Issue અને PR બંને માટે 'issue_url' કામ કરશે
            comments_url = data["issue"]["comments_url"]
            
            # ૩. GitHub પર રિપ્લાય મોકલો
            status = send_github_comment(comments_url, analysis_report)
            print(f"Comment sent! Status code: {status}")
            
    return {"status": "success"}

def analyze_text(text):
    # કીવર્ડ કાઢી નાખો જેથી માત્ર બાકીના ટેક્સ્ટનું એનાલિસિસ થાય
    clean_text = text.replace("@ayush-review-this", "").strip()
    
    vowels = "aeiouAEIOU"
    v_count = sum(1 for char in clean_text if char in vowels)
    d_count = sum(1 for char in clean_text if char.isdigit())
    s_count = sum(1 for char in clean_text if not char.isalnum() and not char.isspace())
    c_count = len(clean_text)
    
    # GitHub પર સુંદર દેખાય તે માટે Markdown format
    report = (
        f"### 🤖 Ayush Bot Analysis\n"
        f"તમારી કોમેન્ટનું એનાલિસિસ અહીં છે:\n\n"
        f"| Category | Count |\n"
        f"| :--- | :--- |\n"
        f"| **Total Characters** | {c_count} |\n"
        f"| **Vowels** | {v_count} |\n"
        f"| **Numbers** | {d_count} |\n"
        f"| **Special Characters** | {s_count} |\n\n"
        f"*Processed by FastAPI Webhook*"
    )
    return report

def send_github_comment(url, message):
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    payload = {"body": message}
    response = requests.post(url, json=payload, headers=headers)
    return response.status_code