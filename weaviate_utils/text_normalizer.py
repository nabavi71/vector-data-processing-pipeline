import re
from datetime import datetime, timezone



class TextNormalizer:

    def __init__(self):
        pass


    def normalize_keywords(self, keywords_str: str) -> str:

        text = re.sub(r"[\u200c\u200f\u202a-\u202e]", " ", keywords_str)
        text = text.replace("ك", "ک").replace("ي", "ی").replace("ة", "ه")
        items = [item.strip() for item in text.split(",")]

        clean_items = []
        for item in items:
            item = re.sub(r"\s+", " ", item)
            text = re.sub(r"[^\w\s\u0600-\u06FFa-zA-Z0-9.,:/?=_\-@،٫٬‌]", " ", text)
            item = item.strip()
            if item:
                clean_items.append(item)

        cleaned_keywords = ", ".join(clean_items)

        return cleaned_keywords


    def normalize_content(self, text: str) -> str:

        text = text.replace("\n\n", "###PARA###")

        text = text.replace("ك", "ک").replace("ي", "ی").replace("ة", "ه")
        text = re.sub(r"[\u200f\u202a-\u202e]", "", text)
        # text = re.sub(r"[^\w\s\u0600-\u06FFa-zA-Z0-9،٫٬‌]", " ", text)
        text = re.sub(r"[^\w\s\u0600-\u06FFa-zA-Z0-9.,:/?=_\-@،٫٬‌]", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        # text = text.lower()
        text = text.replace("###PARA###", "\n\n")
        cleaned_text = text.replace("###para###", "\n\n")

        return cleaned_text


    def to_rfc3339(self, date_str):
        try:

            if isinstance(date_str, str) and "T" in date_str:
                dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
            elif isinstance(date_str, str) and "-" in date_str and ":" in date_str:
                dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
            elif isinstance(date_str, str):
                dt = datetime.strptime(date_str, "%b %d, %Y @ %H:%M:%S.%f")
            else:
                raise ValueError("Unknown datetime format")

            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            else:
                dt = dt.astimezone(timezone.utc)
            formated_date = dt.isoformat(timespec='seconds').replace('+00:00', 'Z')
            return formated_date
        except Exception as e:
            print(f"Error parsing date: {e}")
            return None