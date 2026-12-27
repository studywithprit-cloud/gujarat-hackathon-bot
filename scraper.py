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
    terms = query.casefold().split()
    seen = set()
    for item in events:
        if not isinstance(item, dict):
            continue
        name, link = item.get("name"), item.get("link")
        if not isinstance(name, str) or not name.strip() or not isinstance(link, str):
            continue
        link = link.strip()
        try:
            parsed = urlsplit(link)
            if (parsed.scheme != "https" or not parsed.hostname or parsed.username is not None
                    or parsed.port == 0 or any(c.isspace() for c in link)):
                continue
        except ValueError:
            continue
        if link not in seen and all(term in name.casefold() for term in terms):
            seen.add(link)
            yield name, link


if __name__ == "__main__":
    import sys
    print("Archived examples. Verify dates and eligibility directly with organizers.")
    for name, link in find_events(" ".join(sys.argv[1:])):
        print(name, link)
