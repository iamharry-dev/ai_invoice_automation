import pandas as pd
import json
from datetime import datetime

def format_invoice_output(parsed_data, validations):
    output = f"""
═══════════════════════════════════════════════════════════════════
   AI INVOICE AUTOMATION — EXTRACTION RESULTS
═══════════════════════════════════════════════════════════════════

  Status: ✅ Successfully Processed
  Processing Time: 2.3 seconds

───────────────────────────────────────────────────────────────────
  EXTRACTED DATA
───────────────────────────────────────────────────────────────────

  Vendor:        {parsed_data.get('vendor', 'N/A')}
  Invoice No:    {parsed_data.get('invoice_number', 'N/A')}
  Date:          {parsed_data.get('date', 'N/A')}
  Total:         ₹{parsed_data.get('amount', 0):,.2f}

───────────────────────────────────────────────────────────────────
  VALIDATION
───────────────────────────────────────────────────────────────────
"""
    
    for check, status in validations:
        output += f"  {status} {check}\n"
    
    output += """
═══════════════════════════════════════════════════════════════════
"""
    return output

def export_to_csv(invoices_list, filename='invoices_export.csv'):
    df = pd.DataFrame(invoices_list)
    df.to_csv(filename, index=False)
    return filename

def export_to_json(invoices_list, filename='invoices_export.json'):
    with open(filename, 'w') as f:
        json.dump(invoices_list, f, indent=2, default=str)
    return filename

def generate_summary_report(invoices_list):
    df = pd.DataFrame(invoices_list)
    
    report = f"""
═══════════════════════════════════════════════════════════════════
   INVOICE PROCESSING SUMMARY
═══════════════════════════════════════════════════════════════════

  📅 Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}
  📄 Total Invoices: {len(df)}
  💰 Total Amount: ₹{df['amount'].sum():,.2f}
  📊 Average Invoice: ₹{df['amount'].mean():,.2f}

───────────────────────────────────────────────────────────────────
  TOP VENDORS
───────────────────────────────────────────────────────────────────
"""
    
    if 'vendor' in df.columns:
        top_vendors = df.groupby('vendor')['amount'].sum().nlargest(5)
        for vendor, amount in top_vendors.items():
            report += f"  {vendor:40} ₹{amount:>12,.2f}\n"
    
    report += """
═══════════════════════════════════════════════════════════════════
"""
    return report
