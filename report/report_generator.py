import json
from datetime import datetime

with open("output/comparison_results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

markdown = []

markdown.append("# Documentation Compliance Report\n")
markdown.append(f"Generated On: {datetime.now()}\n")
markdown.append("---\n")

summary = {
    "total": len(results),
    "compliant": 0,
    "non_compliant": 0
}

for item in results:

    result = item["result"]

    if "Non-Compliant" in result:
        summary["non_compliant"] += 1
    else:
        summary["compliant"] += 1

markdown.append(f"## Total Checks : {summary['total']}")
markdown.append(f"## Compliant : {summary['compliant']}")
markdown.append(f"## Non-Compliant : {summary['non_compliant']}")
markdown.append("\n---\n")

for i, item in enumerate(results, start=1):

    markdown.append(f"## Check {i}")

    markdown.append(f"**UI Text:** {item['ui_text']}")

    markdown.append("**AI Result:**")

    markdown.append("```")
    markdown.append(item["result"])
    markdown.append("```")

    markdown.append("\n---\n")

with open("report/report.md", "w", encoding="utf-8") as f:
    f.write("\n".join(markdown))

print("Markdown report generated successfully!")