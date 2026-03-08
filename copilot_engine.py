def copilot_step(question, session):

    q = question.lower()

    # Step 1 ask occupation
    if "occupation" not in session:

        if "farmer" in q:
            session["occupation"] = "farmer"
        else:
            return "What is your occupation? (example: farmer, student, worker)"

    # Step 2 ask income
    if "income" not in session:

        if any(char.isdigit() for char in q):

            income = int(''.join(filter(str.isdigit, q)))

            session["income"] = income
        else:
            return "What is your yearly income?"

    return "profile_complete"