import re


def clean_sql(text):

    text = text.replace("```sql", "")
    text = text.replace("```", "")
    text = text.strip()

    match = re.search(
        r"(SELECT[\s\S]*?;)",
        text,
        re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return text.strip()