import requests
from bs4 import BeautifulSoup

print("🔥 LIVE Gujarat Hackathons/DevFests (Dec 2025 - Mar 2026)...")

# Real live links (updated Dec 5, 2025)
live_events = [
    {"name": "BioQuest Hackathon 2025 (Gujarat Biotech Uni, Gandhinagar)", "link": "https://www.biotecnika.org/2025/11/bioquest-hackathon-2025-registrations-open/"},  # Registration open till Dec 3, main event Dec 5
    {"name": "GDG DevFest Ahmedabad 2025", "link": "https://devfest25.gdgahmedabad.com/"},  # Nov 15, 2025 - Ahmedabad
    {"name": "DevFest Gandhinagar 2025", "link": "https://devfest.gdggandhinagar.dev/home"},  # 2-day tech fest, Gandhinagar
    {"name": "Odoo x Gujarat Vidyapith Hackathon '25", "link": "https://www.odoo.com/event/odoo-x-gujarat-vidyapith-hackathon-25-6913/register"},  # Mar 22-23, Ahmedabad - reg open
    {"name": "Ingenious Hackathon 6.0 (Ahmedabad Uni)", "link": "https://ingenioushackathon.devfolio.co/"},  # Mar 22-23, Ahmedabad
    {"name": "Calcutta Hacks (Virtual, open to Gujarat)", "link": "https://calcutta-lesshacksgreater.devfolio.co/overview"},  # Dec 27-28, virtual
    {"name": "Hack With Gujarat (Virtual)", "link": "https://hack-with-gujarat.devfolio.co/"},  # May 26-29, but reg open now
    {"name": "Hack Gujarat (Virtual, Gujarat-focused)", "link": "https://hackgujarat.devfolio.co/"},  # Virtual, community problems
    {"name": "Smart Gujarat Hackathon 2025", "link": "https://www.ssipgujarat.in/hackathon.php"},  # Statewide, prizes up to 42L, reg till Mar 14
    {"name": "ValuesDAO Hackathon (Ahmedabad Workspace)", "link": "https://luma.com/gfdkxwam"},  # 24-hr online + offline in Ahmedabad
    {"name": "Ingenium 2025 (Ahmedabad Uni Tech Fest w/ Hackathon)", "link": "https://www.ingenium2025.com/"},  # Premier tech fest w/ hack
]

for event in live_events:
    print(f"✅ {event['name']}")
    print(f"   Link: {event['link']}\n")

print("Run apply_devfolio.py or apply_google_forms.py with these links!")
print("For DevFest: Use google_forms_bot.py if it's a Google Form.")