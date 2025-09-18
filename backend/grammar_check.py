from textblob import TextBlob
import textstat

def grammar_report(text):
    """
    Returns grammar suggestions + readability score.
    """
    if not text:
        return {"issues": [], "readability": 0}

    # Simple grammar & spelling correction
    blob = TextBlob(text)
    corrected = str(blob.correct())

    issues = []
    if corrected != text:
        issues.append(f"Suggested correction: {corrected}")

    # Readability score
    readability = textstat.flesch_reading_ease(text)

    return {
        "issues": issues if issues else ["No major grammar issues found."],
        "readability": readability
    }
