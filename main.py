from fastapi import FastAPI, Request
#done
app = FastAPI()

@app.post("/webhook")
async def github_webhook(request: Request):
    # GitHub દ્વારા મોકલવામાં આવેલો ડેટા
    data = await request.json()
    
    # ચેક કરો કે આ 'comment' ઈવેન્ટ છે કે નહીં
    if "comment" in data:
        comment_body = data["comment"]["body"]
        
        # જો કોમેન્ટમાં આપણો કીવર્ડ હોય
        if "@ayush-review-this" in comment_body:
            analyze_text(comment_body)
            
    return {"status": "success"}

def analyze_text(text):
    vowels = "aeiouAEIOU"
    v_count = 0
    d_count = 0
    s_count = 0
    c_count = len(text)
    
    for char in text:
        if char.isalpha():
            if char in vowels:
                v_count += 1
        elif char.isdigit():
            d_count += 1
        else:
            s_count += 1
            
    print(f"\n--- Analysis for: {text} ---")
    print(f"Total Characters: {c_count}")
    print(f"Vowels: {v_count}")
    print(f"Integers: {d_count}")
    print(f"Special Chars: {s_count}")