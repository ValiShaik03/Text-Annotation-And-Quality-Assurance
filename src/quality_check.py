import pandas as pd

# Load labeled data
df = pd.read_csv("output/labeled_text.csv")

# Calculate label counts
total_records = len(df)
positive_count = (df["sentiment"] == "Positive").sum()
negative_count = (df["sentiment"] == "Negative").sum()
neutral_count = (df["sentiment"] == "Neutral").sum()

# Create quality report dataframe
quality_report = pd.DataFrame({
    "Metric": ["Total Records", "Positive", "Negative", "Neutral"],
    "Count": [total_records, positive_count, negative_count, neutral_count]
})

# Save report as CSV
quality_report.to_csv("output/quality_report.csv", index=False)

print("✅ Quality report generated successfully.")
