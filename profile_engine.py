import re

def extract_profile(question, profile):

    q = question.lower()

    # occupation
    if "farmer" in q:
        profile["occupation"] = "farmer"

    if "student" in q:
        profile["occupation"] = "student"

    # state
    if "tamil nadu" in q:
        profile["state"] = "tamil nadu"

    # income detection
    income = re.search(r'\d+', q)

    if income:
        profile["income"] = int(income.group()) * 1000

    return profile