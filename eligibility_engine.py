from scheme_data import SCHEMES

def check_eligibility(profile):

    eligible_schemes = []

    for scheme in SCHEMES:

        match = True

        # occupation check
        if "occupation" in scheme:
            if profile.get("occupation") != scheme["occupation"]:
                match = False

        # income check
        if "income_limit" in scheme:
            if profile.get("income",0) > scheme["income_limit"]:
                match = False

        # state check
        if scheme["state"] != "india":

            if profile.get("state") != scheme["state"]:
                match = False

        if match:
            eligible_schemes.append(scheme)

    return eligible_schemes