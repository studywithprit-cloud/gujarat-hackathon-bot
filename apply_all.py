"""Local registration checklist. No personal file or website access."""
import argparse
from scraper import find_events


def checklist(platform):
    common = ["Verify the organizer, registration URL and closing date.",
              "Check team size, eligibility and time zone.",
              "Review each requested field and document before sharing."]
    if platform == "Devfolio":
        common.append("Check the team invitation and project description.")
    else:
        common.append("Verify the form owner and the selected account.")
    return common


def main(platform=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--search", default="")
    args = parser.parse_args()
    print("Archived examples only. No submissions are made.")
    matches = list(find_events(args.search))
    if not matches:
        print("No matches. Try a shorter phrase.")
    for name, link in matches:
        print(name, link)
    for target in ([platform] if platform else ["Devfolio", "Google Forms"]):
        print(target)
        for step in checklist(target):
            print("[ ]", step)


if __name__ == "__main__":
    main()
