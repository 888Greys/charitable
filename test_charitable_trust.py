#!/usr/bin/env python3
"""
Test Script for Charitable Trust Deed Template
===============================================

This script tests if all variables in the Charitable Trust Deed template
are properly replaced with actual data.

Usage:
    python3 test_charitable_trust.py

Requirements:
    pip install docxtpl python-docx
"""

from docxtpl import DocxTemplate
from datetime import datetime
import os

# Path configuration
TEMPLATE_PATH = "../hnc-legal-ai/backend/app/TRUST DEED TEMPLATES/Charitable_Trust_Deed.docx"
OUTPUT_PATH = "./output/Generated_Charitable_Trust_Deed_TEST.docx"

def create_test_data():
    """
    Complete test data structure for Charitable Trust Deed.
    Update this data as needed to test different scenarios.
    """
    test_data = {
        # ============================================
        # BASIC INFORMATION
        # ============================================
        "trust_name": "Kenya Education and Healthcare Trust",
        "day": "15",
        "month": "January",
        "year": "2025",
        
        # ============================================
        # TRUSTEES (Multiple people)
        # ============================================
        "trustees": [
            {
                "name": "Dr. Sarah Wanjiru Kamau",
                "pobox": "12345-00100",
                "county": "Nairobi",
                "id_number": "12345678"
            },
            {
                "name": "Prof. John Mwangi Kariuki",
                "pobox": "54321-00200",
                "county": "Kiambu",
                "id_number": "87654321"
            },
            {
                "name": "Ms. Grace Akinyi Odhiambo",
                "pobox": "98765-00300",
                "county": "Kisumu",
                "id_number": "11223344"
            },
            {
                "name": "Mr. David Kipchoge Rotich",
                "pobox": "45678-20100",
                "county": "Nakuru",
                "id_number": "55667788"
            }
        ],
        
        # ============================================
        # HOLDING COMPANY INFORMATION
        # ============================================
        "holding_company_name": "Kenya Education Holdings Limited",
        "holding_company_registration": "CPR/2024/123456",
        
        # ============================================
        # SETTLOR/ENTITY INFORMATION
        # ============================================
        "settlor_entity_name": "Kenya Education and Healthcare Foundation",
        "settlor_registration": "NG/2023/45678",
        
        # ============================================
        # AFFILIATED ENTITIES
        # ============================================
        "affiliated_entities": [
            {
                "name": "Kenya Scholarship Fund",
                "description": "NGO providing educational scholarships",
                "registration": "NG/2023/11111"
            },
            {
                "name": "Community Health Initiative",
                "description": "Healthcare services in rural areas",
                "registration": "NG/2023/22222"
            },
            {
                "name": "Education Resource Center Ltd",
                "description": "Educational materials distribution",
                "registration": "CPR/2023/33333"
            }
        ],
        
        # ============================================
        # BENEFICIARY INFORMATION
        # ============================================
        "beneficiary_description": "underprivileged children and youth in Kenya seeking access to quality education and healthcare services",
        "beneficiary_category": "Educational and Healthcare Recipients",
        
        # ============================================
        # TRUST ECOSYSTEM
        # ============================================
        "trust_ecosystem_name": "Kenya Education and Healthcare Network",
        "affiliated_trust_names": "Kenya Scholarship Fund, Community Health Initiative, and Education Resource Center",
        
        # ============================================
        # CHARITABLE PURPOSES
        # ============================================
        "charitable_purposes": [
            "Provision of educational scholarships to underprivileged students",
            "Construction and maintenance of educational facilities",
            "Healthcare service delivery in underserved communities",
            "Training and capacity building for teachers and healthcare workers",
            "Research and development in education and healthcare sectors"
        ],
        
        # ============================================
        # TRUST ASSETS (Schedule 1)
        # ============================================
        "assets": [
            {
                "description": "Land parcel in Nairobi for future school construction",
                "type": "Land",
                "value": 25000000.00,
                "lr_number": "LR No. 209/45678",
                "location": "Nairobi, Westlands"
            },
            {
                "description": "Initial endowment fund from founding donors",
                "type": "Cash",
                "value": 50000000.00,
                "lr_number": "",
                "location": "Kenya Commercial Bank - Account No. 1234567890"
            },
            {
                "description": "Medical equipment for community health centers",
                "type": "Equipment",
                "value": 15000000.00,
                "lr_number": "",
                "location": "Various locations"
            },
            {
                "description": "Investment portfolio - Government bonds",
                "type": "Securities",
                "value": 30000000.00,
                "lr_number": "",
                "location": "Central Bank of Kenya"
            }
        ],
        
        # ============================================
        # GOVERNANCE INFORMATION
        # ============================================
        "quorum_percentage": "51",
        "special_resolution_percentage": "75",
        "ordinary_resolution_percentage": "51",
        
        # ============================================
        # ADDITIONAL DETAILS
        # ============================================
        "trust_registration_number": "TRUST/2025/001234",
        "trust_certificate_date": "January 10, 2025",
        "trust_duration": "perpetual succession",
        
        # Contact information
        "trust_email": "info@kehealthtrust.or.ke",
        "trust_phone": "+254 700 123456",
        "trust_address": "P.O. Box 12345-00100, Nairobi, Kenya",
        
        # Calculated total asset value
        "total_asset_value": 120000000.00,  # Sum of all assets
    }
    
    return test_data


def format_currency(amount):
    """Format amount as Kenyan Shillings"""
    return f"KES {amount:,.2f}"


def test_template():
    """
    Load the template and generate a test document with sample data.
    """
    print("=" * 60)
    print("CHARITABLE TRUST DEED - TEMPLATE TEST")
    print("=" * 60)
    
    # Check if template exists
    if not os.path.exists(TEMPLATE_PATH):
        print(f"❌ ERROR: Template not found at: {TEMPLATE_PATH}")
        print("\nPlease ensure the template file exists in the correct location.")
        return False
    
    print(f"✓ Template found: {TEMPLATE_PATH}")
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    
    try:
        # Load the template
        print("\n📄 Loading template...")
        doc = DocxTemplate(TEMPLATE_PATH)
        
        # Get test data
        print("📊 Preparing test data...")
        context = create_test_data()
        
        # Display test data summary
        print("\n" + "=" * 60)
        print("TEST DATA SUMMARY")
        print("=" * 60)
        print(f"Trust Name: {context['trust_name']}")
        print(f"Date: {context['day']} {context['month']} {context['year']}")
        print(f"Number of Trustees: {len(context['trustees'])}")
        print(f"Holding Company: {context['holding_company_name']}")
        print(f"Number of Affiliated Entities: {len(context['affiliated_entities'])}")
        print(f"Number of Assets: {len(context['assets'])}")
        print(f"Total Asset Value: {format_currency(context['total_asset_value'])}")
        print("\nTrustees:")
        for i, trustee in enumerate(context['trustees'], 1):
            print(f"  {i}. {trustee['name']} (ID: {trustee['id_number']})")
        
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
        print("   1. Open the generated document")
        print("   2. Check if all {{variables}} are replaced with actual data")
        print("   3. Verify loops (trustees, entities, assets) display correctly")
        print("   4. Look for any remaining dots (………) or {{variables}}")
        print("\n✨ If you see any unreplaced variables, update them in the template!")
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR during template rendering:")
        print(f"   {str(e)}")
        print("\n💡 Common issues:")
        print("   - Make sure all {{variables}} in the template match the variable names above")
        print("   - Check for typos in variable names")
        print("   - Ensure loops use proper syntax: {% for item in items %}")
        return False


if __name__ == "__main__":
    print("\n🚀 Starting Charitable Trust Deed Template Test...\n")
    
    success = test_template()
    
    if success:
        print("\n🎉 Test completed successfully!")
    else:
        print("\n⚠️  Test failed. Please review the errors above.")
    
    print("\n" + "=" * 60)
