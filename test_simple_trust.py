#!/usr/bin/env python3
"""
Test Script for Simple Trust Deed Template
===========================================

This script tests if all variables in the Simple Trust Deed Template Updated
are properly replaced with actual data.

Usage:
    python3 test_simple_trust.py

Requirements:
    pip install docxtpl python-docx
"""

from docxtpl import DocxTemplate
from datetime import datetime
import os

# Path configuration
TEMPLATE_PATH = "../hnc-legal-ai/backend/app/TRUST DEED TEMPLATES/Simple Trust Deed Template Updated.docx"
OUTPUT_PATH = "./output/Generated_Simple_Trust_Deed_TEST.docx"

def create_test_data():
    """
    Complete test data structure for Simple Trust Deed.
    This matches the variables you manually updated in the template.
    """
    test_data = {
        # ============================================
        # BASIC TRUST INFORMATION
        # ============================================
        "trust_name": "KAMAU FAMILY TRUST",
        "day": "15",
        "month": "January",
        "year": "2025",
        
        # ============================================
        # SETTLOR INFORMATION
        # ============================================
        "settlor_name": "PETER KAMAU MWANGI",
        "settlor_id": "12345678",
        "settlor_pobox": "54321-00100",
        "settlor_county": "Nairobi",
        "settlor_email": "peter.kamau@example.com",
        "settlor_phone": "+254 700 123456",
        
        # ============================================
        # TRUSTEES (Multiple people - LOOP)
        # ============================================
        "trustees": [
            {
                "name": "SARAH WANJIRU KAMAU",
                "id_number": "87654321",
                "email": "sarah.kamau@example.com",
                "phone": "+254 722 111222"
            },
            {
                "name": "JOHN MWANGI KARIUKI",
                "id_number": "11223344",
                "email": "john.kariuki@example.com",
                "phone": "+254 733 333444"
            },
            {
                "name": "GRACE AKINYI ODHIAMBO",
                "id_number": "55667788",
                "email": "grace.odhiambo@example.com",
                "phone": "+254 744 555666"
            }
        ],
        
        # ============================================
        # BENEFICIARIES (Multiple people - LOOP)
        # ============================================
        "beneficiaries": [
            {
                "name": "JAMES KAMAU PETER",
                "relationship": "son",
                "id_number": "33445566",
                "age": 25,
                "dob": "15/03/1999"
            },
            {
                "name": "MARY WANJIRU KAMAU",
                "relationship": "daughter",
                "id_number": "77889900",
                "age": 22,
                "dob": "22/07/2002"
            },
            {
                "name": "DAVID MWANGI KAMAU",
                "relationship": "son",
                "id_number": "11122233",
                "age": 18,
                "dob": "10/11/2006"
            }
        ],
        
        # ============================================
        # TRUST ASSETS (Schedule 1 - LOOP)
        # ============================================
        "assets": [
            {
                "description": "Residential property located in Kilimani, Nairobi consisting of a 4-bedroom house with servants quarters on 0.5 acres",
                "type": "Land",
                "value": 45000000.00,
                "location": "Kilimani, Nairobi",
                "lr_number": "LR No. 209/12345"
            },
            {
                "description": "Commercial building in Westlands with ground floor shops and upper floor offices",
                "type": "Property",
                "value": 85000000.00,
                "location": "Westlands, Nairobi",
                "lr_number": "LR No. 209/67890"
            },
            {
                "description": "Agricultural land in Kiambu County, 10 acres with coffee plantation",
                "type": "Land",
                "value": 25000000.00,
                "location": "Kiambu County",
                "lr_number": "LR No. 456/78901"
            },
            {
                "description": "Motor vehicle Toyota Land Cruiser V8, Registration KCB 123X",
                "type": "Vehicle",
                "value": 8500000.00,
                "location": "Nairobi",
                "lr_number": ""
            },
            {
                "description": "Investment portfolio with Equity Bank Kenya Limited including fixed deposits and treasury bonds",
                "type": "Financial",
                "value": 15000000.00,
                "location": "Equity Bank, Upperhill Branch",
                "lr_number": ""
            },
            {
                "description": "Shares in Safaricom PLC - 50,000 ordinary shares",
                "type": "Shares",
                "value": 2500000.00,
                "location": "Nairobi Securities Exchange",
                "lr_number": ""
            }
        ],
        
        # ============================================
        # CALCULATED VALUES
        # ============================================
        "total_asset_value": 181000000.00,  # Sum of all asset values
        "number_of_trustees": 3,
        "number_of_beneficiaries": 3,
        "number_of_assets": 6,
        
        # ============================================
        # TRUST MANAGEMENT DETAILS
        # ============================================
        "quorum": "2",  # Minimum trustees for meeting
        "quorum_percentage": "51",
        "trust_duration": "80 years from the date of this Deed",
        "trust_purpose": "upkeep of the Settlor, their children, grandchildren, and remoter issue",
        
        # ============================================
        # ADDITIONAL INFORMATION
        # ============================================
        "witness_1_name": "DAVID KIPCHOGE ROTICH",
        "witness_1_id": "99887766",
        "witness_1_address": "P.O. Box 11111-00100, Nairobi",
        
        "witness_2_name": "ESTHER NJERI MAINA",
        "witness_2_id": "44556677",
        "witness_2_address": "P.O. Box 22222-00200, Kiambu",
        
        # Date of signing
        "signing_date": "15th January 2025",
        "signing_location": "Nairobi",
    }
    
    return test_data


def format_currency(amount):
    """Format amount as Kenyan Shillings"""
    return f"KES {amount:,.2f}"


def analyze_template(template_path):
    """
    Analyze the template to find all variables used.
    This helps verify we have test data for all variables.
    """
    from docx import Document
    import re
    
    doc = Document(template_path)
    variables = set()
    loops = set()
    
    # Pattern to find {{variables}}
    var_pattern = r'\{\{([^}]+)\}\}'
    # Pattern to find {% for ... in ... %}
    loop_pattern = r'\{%\s*for\s+\w+\s+in\s+(\w+)\s*%\}'
    
    print("\n" + "=" * 60)
    print("TEMPLATE ANALYSIS")
    print("=" * 60)
    
    for para in doc.paragraphs:
        text = para.text
        # Find variables
        found_vars = re.findall(var_pattern, text)
        variables.update(found_vars)
        # Find loops
        found_loops = re.findall(loop_pattern, text)
        loops.update(found_loops)
    
    # Check tables too
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    text = para.text
                    found_vars = re.findall(var_pattern, text)
                    variables.update(found_vars)
                    found_loops = re.findall(loop_pattern, text)
                    loops.update(found_loops)
    
    print(f"\n📋 Found {len(variables)} unique variables:")
    for var in sorted(variables):
        print(f"   • {{{{{var}}}}}")
    
    print(f"\n🔄 Found {len(loops)} loops:")
    for loop in sorted(loops):
        print(f"   • {{% for item in {loop} %}}")
    
    return variables, loops


def validate_test_data(test_data, variables, loops):
    """
    Validate that test data covers all template variables.
    """
    print("\n" + "=" * 60)
    print("TEST DATA VALIDATION")
    print("=" * 60)
    
    missing_vars = []
    covered_vars = []
    
    # Check single variables
    for var in variables:
        # Remove any filters or formatting
        clean_var = var.split('|')[0].split('.')[0].strip()
        
        if clean_var in test_data:
            covered_vars.append(clean_var)
        else:
            # Check if it's a loop item (e.g., trustee.name)
            if '.' not in var or var.split('.')[0] not in loops:
                missing_vars.append(var)
    
    # Check loops
    for loop in loops:
        if loop in test_data:
            print(f"✓ Loop '{loop}' found in test data with {len(test_data[loop])} items")
        else:
            missing_vars.append(f"Loop: {loop}")
    
    print(f"\n✓ Covered variables: {len(covered_vars)}")
    
    if missing_vars:
        print(f"\n⚠️  Missing variables: {len(missing_vars)}")
        for var in missing_vars:
            print(f"   ❌ {var}")
        print("\n💡 Add these to test_data dictionary!")
        return False
    else:
        print("\n✅ All template variables are covered by test data!")
        return True


def test_template():
    """
    Load the template and generate a test document with sample data.
    """
    print("=" * 60)
    print("SIMPLE TRUST DEED - TEMPLATE TEST")
    print("=" * 60)
    
    # Check if template exists
    if not os.path.exists(TEMPLATE_PATH):
        print(f"❌ ERROR: Template not found at: {TEMPLATE_PATH}")
        print("\nPlease ensure the template file exists in the correct location.")
        return False
    
    print(f"✓ Template found: {TEMPLATE_PATH}")
    
    # Analyze template first
    variables, loops = analyze_template(TEMPLATE_PATH)
    
    # Get test data
    print("\n📊 Preparing test data...")
    context = create_test_data()
    
    # Validate test data covers all variables
    if not validate_test_data(context, variables, loops):
        print("\n⚠️  Warning: Some variables may not be covered!")
        response = input("\nContinue anyway? (y/n): ")
        if response.lower() != 'y':
            return False
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    
    try:
        # Load the template
        print("\n📄 Loading template...")
        doc = DocxTemplate(TEMPLATE_PATH)
        
        # Display test data summary
        print("\n" + "=" * 60)
        print("TEST DATA SUMMARY")
        print("=" * 60)
        print(f"Trust Name: {context['trust_name']}")
        print(f"Date: {context['day']} {context['month']} {context['year']}")
        print(f"\nSettlor: {context['settlor_name']}")
        print(f"  ID: {context['settlor_id']}")
        print(f"  P.O. Box: {context['settlor_pobox']}")
        print(f"  County: {context['settlor_county']}")
        print(f"\nTrustees ({len(context['trustees'])}):")
        for i, trustee in enumerate(context['trustees'], 1):
            print(f"  {i}. {trustee['name']} (ID: {trustee['id_number']})")
        print(f"\nBeneficiaries ({len(context['beneficiaries'])}):")
        for i, ben in enumerate(context['beneficiaries'], 1):
            print(f"  {i}. {ben['name']} ({ben['relationship']}, ID: {ben['id_number']})")
        print(f"\nAssets ({len(context['assets'])}):")
        for i, asset in enumerate(context['assets'], 1):
            print(f"  {i}. {asset['type']}: {format_currency(asset['value'])}")
        print(f"\nTotal Asset Value: {format_currency(context['total_asset_value'])}")
        
        # Render the template
        print("\n⚙️  Rendering template with test data...")
        doc.render(context)
        
        # Save the output
        print(f"💾 Saving output to: {OUTPUT_PATH}")
        doc.save(OUTPUT_PATH)
        
        print("\n" + "=" * 60)
        print("✅ SUCCESS! Template rendered successfully!")
        print("=" * 60)
        print(f"\n📂 Output file: {OUTPUT_PATH}")
        print("\n📋 Next Steps:")
        print("   1. Open the generated document in Microsoft Word")
        print("   2. Search for '{{' to find any unreplaced variables")
        print("   3. Search for '{%' to find any unprocessed loops")
        print("   4. Check if all data appears correctly:")
        print("      • Trust name in title")
        print("      • Date is filled in")
        print("      • Settlor information complete")
        print("      • All trustees listed")
        print("      • All beneficiaries listed")
        print("      • All assets in Schedule 1")
        print("   5. Verify formatting is preserved")
        print("\n✨ If you see any unreplaced variables:")
        print("   • Check spelling in template matches variable names")
        print("   • Check loop syntax: {% for item in items %}...{% endfor %}")
        print("   • Add missing variables to test script")
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR during template rendering:")
        print(f"   {str(e)}")
        print("\n💡 Common issues:")
        print("   - Variable name mismatch (e.g., {{trust_name}} vs trustName)")
        print("   - Missing closing tags for loops: {% endfor %}")
        print("   - Typos in variable names")
        print("   - Loop variable not in test data")
        
        import traceback
        print("\n📜 Full error traceback:")
        traceback.print_exc()
        
        return False


if __name__ == "__main__":
    print("\n🚀 Starting Simple Trust Deed Template Test...\n")
    
    success = test_template()
    
    if success:
        print("\n🎉 Test completed successfully!")
        print("\n📖 Open the generated document and verify:")
        print("   ✓ No {{variables}} remain")
        print("   ✓ No {%...%} tags remain")
        print("   ✓ All loops display multiple items")
        print("   ✓ Formatting looks professional")
    else:
        print("\n⚠️  Test failed. Please review the errors above.")
    
    print("\n" + "=" * 60)
