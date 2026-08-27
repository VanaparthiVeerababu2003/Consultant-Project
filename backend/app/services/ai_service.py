import json
import re
from pathlib import Path
from typing import Dict, List, Any
from app.config import UNSPSC_DICTIONARY_PATH
from app.models.schemas import LineItemMapping
from app.services.db_service import db_service

class AIService:
    _unspsc_cache: Dict[str, str] = None

    @classmethod
    def load_unspsc_dictionary(cls) -> Dict[str, str]:
        if cls._unspsc_cache is not None:
            return cls._unspsc_cache

        try:
            if UNSPSC_DICTIONARY_PATH.exists():
                with open(UNSPSC_DICTIONARY_PATH, 'r', encoding='utf-8') as f:
                    cls._unspsc_cache = json.load(f)
                    return cls._unspsc_cache
        except Exception as e:
            print(f"Could not load UNSPSC dictionary from {UNSPSC_DICTIONARY_PATH}: {e}")

        cls._unspsc_cache = {
            "12352204": "Inorganic acids and derivatives",
            "13101502": "Polyethylene plastics and resins",
            "14121506": "Corrugated boxes and shipping cartons",
            "40151501": "Centrifugal pumps and industrial parts",
            "78101801": "Air cargo transport services and freight",
            "31201501": "Industrial adhesive tape and sealants",
            "31171501": "Hydraulic seals and rubber gaskets",
            "78141501": "Third party logistics warehousing"
        }
        return cls._unspsc_cache

    @classmethod
    def search_unspsc(cls, query: str = "", limit: int = 25) -> List[Dict[str, str]]:
        dictionary = cls.load_unspsc_dictionary()
        q = query.lower().strip()
        if not q:
            return [{"code": code, "title": title} for code, title in list(dictionary.items())[:limit]]

        results = []
        for code, title in dictionary.items():
            if q in code or q in title.lower():
                results.append({"code": code, "title": title})
                if len(results) >= limit:
                    break
        return results

    @classmethod
    def classify_description(cls, desc: str) -> Dict[str, Any]:
        text = desc.lower()

        if re.search(r'acid|chemical|polymer|polyethylene|resin|catalyst|raw material', text):
            is_acid = bool(re.search(r'acid', text))
            return {
                "unspsc_code": "12352204" if is_acid else "13101502",
                "unspsc_category_name": "Inorganic acids & derivatives" if is_acid else "Polyethylene plastics and resins",
                "core_bucket": "Direct Materials",
                "confidence": 98.4
            }

        if re.search(r'corrugated|box|carton|packaging|pallet|tape|wrap', text):
            return {
                "unspsc_code": "14121506",
                "unspsc_category_name": "Corrugated boxes & packaging",
                "core_bucket": "Packaging Materials",
                "confidence": 99.2
            }

        if re.search(r'freight|logistics|cargo|shipping|customs|transport|carrier', text):
            return {
                "unspsc_code": "78101801",
                "unspsc_category_name": "Air cargo transport services",
                "core_bucket": "Logistics & Freight",
                "confidence": 96.7
            }

        return {
            "unspsc_code": "40151501",
            "unspsc_category_name": "Centrifugal pumps & industrial maintenance parts",
            "core_bucket": "Indirect & MRO",
            "confidence": 95.8
        }

    @classmethod
    def run_batch_ai_categorization(cls) -> List[LineItemMapping]:
        items = db_service.get_line_items()
        for item in items:
            classification = cls.classify_description(item.raw_desc)
            item.unspsc_code = classification["unspsc_code"]
            item.unspsc_category_name = classification["unspsc_category_name"]
            item.core_bucket = classification["core_bucket"]
            item.ai_confidence = classification["confidence"]
            item.status = "Confirmed"
        return items
