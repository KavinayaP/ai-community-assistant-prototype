def simplify_text(text):

    simple = text

    replacements = {

        "financial assistance": "money help",
        "eligible": "allowed to apply",
        "application": "how to apply",
        "benefits": "what you get",
        "documents required": "papers needed",
        "subsidized": "low cost"
    }

    for key,value in replacements.items():
        simple = simple.replace(key,value)

    return simple