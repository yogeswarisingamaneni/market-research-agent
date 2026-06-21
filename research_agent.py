from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from search import google_search
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Hugging Face client
client = InferenceClient(
    api_key=os.getenv("HF_TOKEN")
)

# Get user input
company = input("What would you like to research? ")

# Create multiple research queries
queries = [
    f"{company} competitors",
    f"{company} market trends",
    f"{company} opportunities"
]

# Store all search results
all_results = []

# Perform searches
for query in queries:

    result = google_search(query)

    results = result["organic_results"][:3]

    for item in results:

        item["search_type"] = query

    all_results.extend(results)

# Build context for LLM
search_context = ""

for item in all_results:

    search_context += f"""
Source: {item['search_type']}

Title: {item['title']}

Snippet: {item['snippet']}

"""

# Create prompt
prompt = f"""
You are an expert market research analyst.

Based on the search results below, create a professional market research report.

Include:

1. Market Overview
2. Key Competitors
3. Emerging Trends
4. Opportunities
5. Risks and Threats
6. Recommendations

Search Results:

{search_context}
"""

# Send to LLM
response = client.chat_completion(
    model="Qwen/Qwen2.5-7B-Instruct",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)


report = response.choices[0].message.content

print("\n" + "=" * 60)
print("MARKET RESEARCH REPORT")
print("=" * 60 + "\n")

print(report)

filename = company.replace(" ", "_") + "_report.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write(report)

print(f"\nReport saved successfully as {filename}")

pdf_filename = company.replace(" ", "_") + "_report.pdf"

doc = SimpleDocTemplate(pdf_filename)

styles = getSampleStyleSheet()

content = [
    Paragraph("Market Research Report", styles["Title"]),
    Paragraph(report.replace("\n", "<br/>"), styles["BodyText"])
]

doc.build(content)

print(f"PDF report saved successfully as {pdf_filename}")