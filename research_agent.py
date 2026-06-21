from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from search import google_search
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os

load_dotenv()

client = InferenceClient(
    api_key=os.getenv("HF_TOKEN")
)


def generate_report(company):

    queries = [
        f"{company} competitors",
        f"{company} market trends",
        f"{company} opportunities"
    ]

    all_results = []

    for query in queries:

        result = google_search(query)

        results = result["organic_results"][:3]

        for item in results:

            item["search_type"] = query

        all_results.extend(results)

    search_context = ""

    for item in all_results:

        search_context += f"""
Source: {item['search_type']}

Title: {item['title']}

Snippet: {item['snippet']}

"""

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

    filename = company.replace(" ", "_") + "_report.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(report)

    pdf_filename = company.replace(" ", "_") + "_report.pdf"

    doc = SimpleDocTemplate(pdf_filename)

    styles = getSampleStyleSheet()

    content = [
        Paragraph("Market Research Report", styles["Title"]),
        Paragraph(report.replace("\n", "<br/>"), styles["BodyText"])
    ]

    doc.build(content)

    return report