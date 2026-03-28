import google.generativeai as genai

# Configure API
genai.configure(api_key="AIzaSyCAafyXjJui58qSUAUVXz3aEJ4KfbkOakw")

# Use correct model (IMPORTANT ⚠️)
model = genai.GenerativeModel("gemini-1.5-flash")

def generate_rooms(prompt):
    response = model.generate_content(
        f"Suggest house rooms for: {prompt}. Give comma separated."
    )
    
    rooms = response.text.split(",")
    return [r.strip() for r in rooms]


# Test
if __name__ == "__main__":
    print(generate_rooms("3BHK modern house"))