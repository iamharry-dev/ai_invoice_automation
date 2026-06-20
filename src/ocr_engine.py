import re
from datetime import datetime

class InvoiceOCR:
    def __init__(self):
        self.vendor_patterns = [
            r'(?:vendor|supplier|from|bill from)[:\s]+([A-Za-z\s]+)',
            r'([A-Z][A-Za-z\s]+(?:Pvt|Ltd|Inc|Corp|LLC))'
        ]
        self.invoice_patterns = [
            r'(?:invoice|inv|bill)\s*(?:no|number|#)?[:\s]*(\w+)',
            r'INV[-/]?\d{4}[-/]?\d+'
        ]
        self.date_patterns = [
            r'(\d{2}[-/]\d{2}[-/]\d{4})',
            r'(\d{4}[-/]\d{2}[-/]\d{2})',
            r'(\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\s+\d{4})'
        ]
        self.amount_patterns = [
            r'(?:total|amount|sum)[:\s]*[₹$]?\s*([\d,]+\.?\d*)',
            r'[₹$]\s*([\d,]+\.?\d*)'
        ]
        
    def extract_text_from_image(self, image_path):
        try:
            import pytesseract
            from PIL import Image
            
            image = Image.open(image_path)
            text = pytesseract.image_to_string(image)
            return text
        except Exception as e:
            return f"Error extracting text: {str(e)}"
    
    def parse_invoice(self, text):
        result = {
            'vendor': self._extract_vendor(text),
            'invoice_number': self._extract_invoice_number(text),
            'date': self._extract_date(text),
            'amount': self._extract_amount(text),
            'items': self._extract_items(text),
            'raw_text': text
        }
        return result
    
    def _extract_vendor(self, text):
        for pattern in self.vendor_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return "Not Found"
    
    def _extract_invoice_number(self, text):
        for pattern in self.invoice_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0) if match.lastindex is None else match.group(1)
        return "Not Found"
    
    def _extract_date(self, text):
        for pattern in self.date_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1)
        return "Not Found"
    
    def _extract_amount(self, text):
        amounts = []
        for pattern in self.amount_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            amounts.extend(matches)
        
        if amounts:
            amounts_float = [float(a.replace(',', '')) for a in amounts]
            return max(amounts_float)
        return 0.0
    
    def _extract_items(self, text):
        items = []
        lines = text.split('\n')
        for line in lines:
            item_match = re.search(r'(\d+)\s+(.+?)\s+[₹$]\s*([\d,]+)', line)
            if item_match:
                items.append({
                    'sno': item_match.group(1),
                    'description': item_match.group(2).strip(),
                    'amount': float(item_match.group(3).replace(',', ''))
                })
        return items
