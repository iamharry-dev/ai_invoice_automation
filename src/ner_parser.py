import re
from datetime import datetime

class InvoiceNERParser:
    def __init__(self):
        self.entity_rules = {
            'VENDOR': ['vendor', 'supplier', 'from', 'bill from', 'company'],
            'INVOICE_NO': ['invoice', 'inv', 'bill no', 'invoice number'],
            'DATE': ['date', 'invoice date', 'bill date'],
            'DUE_DATE': ['due date', 'payment due', 'pay by'],
            'AMOUNT': ['total', 'amount', 'sum', 'grand total'],
            'TAX': ['tax', 'gst', 'vat', 'sales tax']
        }
        
    def extract_entities(self, text):
        entities = {}
        
        for entity_type, keywords in self.entity_rules.items():
            for keyword in keywords:
                pattern = rf'{keyword}[:\s]*([^\n]+)'
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    entities[entity_type] = match.group(1).strip()
                    break
        
        return entities
    
    def validate_invoice(self, parsed_data):
        validations = []
        
        if parsed_data.get('invoice_number') != "Not Found":
            validations.append(('Invoice Number Format', '✅ Valid'))
        else:
            validations.append(('Invoice Number Format', '❌ Invalid'))
        
        if parsed_data.get('date') != "Not Found":
            validations.append(('Date Format', '✅ Valid'))
        else:
            validations.append(('Date Format', '❌ Invalid'))
        
        if parsed_data.get('amount', 0) > 0:
            validations.append(('Amount', '✅ Valid'))
        else:
            validations.append(('Amount', '❌ Invalid'))
        
        if parsed_data.get('vendor') != "Not Found":
            validations.append(('Vendor', '✅ Valid'))
        else:
            validations.append(('Vendor', '⚠️ Not Found'))
        
        return validations
    
    def calculate_tax(self, subtotal, tax_rate=0.18):
        tax = subtotal * tax_rate
        total = subtotal + tax
        return {
            'subtotal': subtotal,
            'tax_rate': tax_rate,
            'tax_amount': tax,
            'total': total
        }
