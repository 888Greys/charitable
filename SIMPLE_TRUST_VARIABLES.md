# Simple Trust Deed - Complete Variable Reference

## Quick Test Command
```bash
cd /Users/keropi/Desktop/hnc/charitable_trust_testing
python3 test_simple_trust.py
```

## All Variables Used in Simple Trust Deed

### Basic Information
```
{{trust_name}}              - Full trust name (e.g., "KAMAU FAMILY TRUST")
{{day}}                     - Day of signing (e.g., "15")
{{month}}                   - Month of signing (e.g., "January")
{{year}}                    - Year of signing (e.g., "2025")
```

### Settlor Information (Single Person)
```
{{settlor_name}}            - Full name in UPPERCASE
{{settlor_id}}              - National ID number
{{settlor_pobox}}           - P.O. Box (e.g., "54321-00100")
{{settlor_county}}          - County name
{{settlor_email}}           - Email address
{{settlor_phone}}           - Phone number
```

### Trustees (LOOP - Multiple People)
```
{% for trustee in trustees %}
  {{trustee.name}}          - Trustee full name
  {{trustee.id_number}}     - National ID number
  {{trustee.email}}         - Email (optional)
  {{trustee.phone}}         - Phone (optional)
{% endfor %}
```

**Example in template:**
```
{% for trustee in trustees %}
{{trustee.name}} holder of Kenyan National Identity Card Number {{trustee.id_number}};
{% endfor %}
```

### Beneficiaries (LOOP - Multiple People)
```
{% for beneficiary in beneficiaries %}
  {{beneficiary.name}}          - Beneficiary full name
  {{beneficiary.relationship}}  - Relationship (son, daughter, spouse, etc.)
  {{beneficiary.id_number}}     - National ID or Birth Certificate number
  {{beneficiary.age}}           - Age (optional)
  {{beneficiary.dob}}           - Date of birth (optional)
{% endfor %}
```

**Example in template:**
```
Beneficiaries – shall mean:
{% for beneficiary in beneficiaries %}
• {{beneficiary.name}} ({{beneficiary.relationship}}, {{beneficiary.id_number}})
{% endfor %}
```

### Assets (LOOP - Schedule 1)
```
{% for asset in assets %}
  {{loop.index}}                - Auto-numbering (1, 2, 3...)
  {{asset.description}}         - Detailed description
  {{asset.type}}                - Type (Land, Vehicle, Financial, etc.)
  {{asset.value}}               - Value in KES
  {{asset.location}}            - Location (optional)
  {{asset.lr_number}}           - LR Number for land (optional)
{% endfor %}
```

**Example in template:**
```
SCHEDULE 1 - TRUST ASSETS

{% for asset in assets %}
{{loop.index}}. {{asset.description}}
    Type: {{asset.type}}
    Value: KES {{"{:,.2f}".format(asset.value)}}
    {% if asset.lr_number %}LR Number: {{asset.lr_number}}{% endif %}
    {% if asset.location %}Location: {{asset.location}}{% endif %}

{% endfor %}

TOTAL VALUE: KES {{"{:,.2f}".format(total_asset_value)}}
```

### Calculated Values
```
{{total_asset_value}}       - Sum of all asset values
{{number_of_trustees}}      - Count of trustees
{{number_of_beneficiaries}} - Count of beneficiaries
{{number_of_assets}}        - Count of assets
```

### Trust Management
```
{{quorum}}                  - Minimum trustees for meeting (e.g., "2")
{{quorum_percentage}}       - Percentage for quorum (e.g., "51")
{{trust_duration}}          - Duration period (e.g., "80 years from the date of this Deed")
{{trust_purpose}}           - Purpose statement
```

### Witnesses (If needed)
```
{{witness_1_name}}          - First witness full name
{{witness_1_id}}            - First witness ID
{{witness_1_address}}       - First witness address

{{witness_2_name}}          - Second witness full name
{{witness_2_id}}            - Second witness ID
{{witness_2_address}}       - Second witness address
```

### Additional Details
```
{{signing_date}}            - Full date string (e.g., "15th January 2025")
{{signing_location}}        - Location of signing (e.g., "Nairobi")
```

## Common Patterns Used

### 1. Simple Replacement
Replace any dots or placeholder text with:
```
{{variable_name}}
```

### 2. Loop for Multiple Items
```
{% for item in items %}
  {{item.property}}
{% endfor %}
```

### 3. Conditional Display (Optional Fields)
```
{% if asset.lr_number %}
  LR Number: {{asset.lr_number}}
{% endif %}
```

### 4. Currency Formatting
```
KES {{"{:,.2f}".format(asset.value)}}
```
Formats: 45000000 → KES 45,000,000.00

### 5. Auto-numbering in Loops
```
{% for asset in assets %}
  {{loop.index}}. {{asset.description}}
{% endfor %}
```
Results in: 1., 2., 3., etc.

## Test Data Structure Example

```python
{
    "trust_name": "KAMAU FAMILY TRUST",
    "settlor_name": "PETER KAMAU MWANGI",
    "settlor_id": "12345678",
    
    "trustees": [
        {"name": "SARAH WANJIRU", "id_number": "87654321"},
        {"name": "JOHN MWANGI", "id_number": "11223344"}
    ],
    
    "beneficiaries": [
        {
            "name": "JAMES KAMAU",
            "relationship": "son",
            "id_number": "33445566"
        }
    ],
    
    "assets": [
        {
            "description": "Residential property in Kilimani",
            "type": "Land",
            "value": 45000000.00,
            "lr_number": "LR No. 209/12345"
        }
    ]
}
```

## Validation Checklist

After running the test, open the generated document and verify:

- [ ] Title shows trust name (not {{trust_name}})
- [ ] Date is filled (not {{day}} {{month}} {{year}})
- [ ] Settlor section complete with name, ID, P.O. Box, county
- [ ] All trustees listed (not just one)
- [ ] All beneficiaries listed with relationships
- [ ] Schedule 1 shows all assets with proper formatting
- [ ] Currency values formatted correctly (commas, 2 decimals)
- [ ] No {{variables}} remain anywhere
- [ ] No {% %} tags remain anywhere
- [ ] Formatting preserved (bold, underline, spacing)

## Troubleshooting

### Issue: Variable not replaced
**Check:** Variable name spelling matches exactly in template and test data

### Issue: Loop shows nothing
**Check:** Loop syntax correct and list name matches
```
{% for trustee in trustees %}  ← 'trustees' must match data key
...
{% endfor %}  ← Don't forget closing tag
```

### Issue: Only one item shows in loop
**Check:** Make sure you have multiple items in test data array

### Issue: Conditional not working
**Check:** Syntax is correct
```
{% if variable %}...{% endif %}  ← Needs closing tag
```

## Next Steps After Successful Test

1. ✅ Test passes with no errors
2. ✅ Generated document looks correct
3. ✅ Copy template to production location
4. ✅ Update database with new template
5. ✅ Test with real backend API
6. ✅ Document any custom variables for frontend
