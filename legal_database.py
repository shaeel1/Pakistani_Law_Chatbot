import json
from typing import List, Dict
import pandas as pd


class PakistaniLawDatabase:
    def __init__(self):
        self.load_laws()

    def load_laws(self):
        """Load Pakistani laws from JSON file"""
        self.laws = [
            {
                "id": 1,
                "category": "constitution",
                "title": "Article 9: Security of Person",
                "content": "No person shall be deprived of life or liberty save in accordance with law.",
                "source": "Constitution of Pakistan 1973, Article 9"
            },
            {
                "id": 2,
                "category": "constitution",
                "title": "Article 25: Equality of Citizens",
                "content": "All citizens are equal before law and are entitled to equal protection of law.",
                "source": "Constitution of Pakistan 1973, Article 25"
            },
            {
                "id": 3,
                "category": "criminal",
                "title": "Section 46 CrPC: Arrest How Made",
                "content": "In making an arrest the police officer or other person making the same shall actually touch or confine the body of the person to be arrested.",
                "source": "Code of Criminal Procedure 1898, Section 46"
            },
            {
                "id": 4,
                "category": "civil",
                "title": "Section 9 CPC: Courts to Try Civil Suits",
                "content": "The Courts shall have jurisdiction to try all suits of a civil nature excepting suits of which their cognizance is either expressly or impliedly barred.",
                "source": "Code of Civil Procedure 1908, Section 9"
            }
        ]

    def search(self, query: str, category: str = None) -> List[Dict]:
        """Simple search through laws"""
        results = []
        query = query.lower()

        for law in self.laws:
            if category and law['category'] != category:
                continue

            if (query in law['title'].lower() or
                    query in law['content'].lower() or
                    query in law['source'].lower()):
                results.append(law)

        return results

    def get_by_category(self, category: str) -> List[Dict]:
        """Get laws by category"""
        return [law for law in self.laws if law['category'] == category]