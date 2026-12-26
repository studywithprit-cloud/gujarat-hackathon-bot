"""Search an archived event list without opening registration pages."""
from urllib.parse import urlsplit

EVENTS = [{'name': 'BioQuest Hackathon 2025 (Gujarat Biotech Uni, Gandhinagar)', 'link': 'https://www.biotecnika.org/2025/11/bioquest-hackathon-2025-registrations-open/'},
          {'name': 'GDG DevFest Ahmedabad 2025', 'link': 'https://devfest25.gdgahmedabad.com/'},
          {'name': 'DevFest Gandhinagar 2025', 'link': 'https://devfest.gdggandhinagar.dev/home'},
          {'name': "Odoo x Gujarat Vidyapith Hackathon '25", 'link': 'https://www.odoo.com/event/odoo-x-gujarat-vidyapith-hackathon-25-6913/register'},
          {'name': 'Ingenious Hackathon 6.0 (Ahmedabad Uni)', 'link': 'https://ingenioushackathon.devfolio.co/'},
          {'name': 'Calcutta Hacks (Virtual, open to Gujarat)', 'link': 'https://calcutta-lesshacksgreater.devfolio.co/overview'},
          {'name': 'Hack With Gujarat (Virtual)', 'link': 'https://hack-with-gujarat.devfolio.co/'},
          {'name': 'Hack Gujarat (Virtual, Gujarat-focused)', 'link': 'https://hackgujarat.devfolio.co/'},
          {'name': 'Smart Gujarat Hackathon 2025', 'link': 'https://www.ssipgujarat.in/hackathon.php'},
          {'name': 'ValuesDAO Hackathon (Ahmedabad Workspace)', 'link': 'https://luma.com/gfdkxwam'},
          {'name': 'Ingenium 2025 (Ahmedabad Uni Tech Fest w/ Hackathon)', 'link': 'https://www.ingenium2025.com/'}]


def find_events(query="", events=EVENTS):
    seen = set()
    for item in events:
        link = item["link"].strip()
        parsed = urlsplit(link)
        if parsed.scheme != "https" or not parsed.hostname or parsed.username or link in seen:
            continue
        if query.strip().casefold() in item["name"].casefold():
            seen.add(link)
            yield item["name"], link


if __name__ == "__main__":
    import sys
    print("Archived examples. Verify dates and eligibility directly with organizers.")
    for name, link in find_events(" ".join(sys.argv[1:])):
        print(name, link)
