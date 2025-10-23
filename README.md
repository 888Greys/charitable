# Trust Deed Templates - Variable Testing

## Overview
This folder contains testing scripts for validating trust deed templates after manual variable updates.

## Available Tests
1. **test_simple_trust.py** - For Simple Trust Deed Template Updated
2. **test_charitable_trust.py** - For Charitable Trust Deed Template

## Workflow

### Step 1: Manual Variable Updates (You do this in Word)
1. Open: `hnc-legal-ai/backend/app/TRUST DEED TEMPLATES/Charitable_Trust_Deed.docx`
2. Replace all placeholders (`………`) with proper docxtpl variables
3. Use the variable names from the test script below
4. Save the document

### Step 2: Run the Test Script
```bash
cd /Users/keropi/Desktop/hnc/charitable_trust_testing
python3 test_charitable_trust.py
```

### Step 3: Review Output
1. Open: `output/Generated_Charitable_Trust_Deed_TEST.docx`
2. Check if all variables are replaced
3. Verify no `{{variables}}` or `………` remain
4. Confirm loops work correctly

## Complete Variable Reference

### Basic Information
```
{{trust_name}}                  - Trust name
{{day}}                         - Day of signing
{{month}}                       - Month of signing
{{year}}                        - Year of signing
```

### Trustees (LOOP)
```
{% for trustee in trustees %}
  {{trustee.name}}              - Trustee full name
  {{trustee.pobox}}             - P.O. Box
  {{trustee.county}}            - County
  {{trustee.id_number}}         - National ID number
{% endfor %}
```

### Holding Company
```
{{holding_company_name}}        - Company name
{{holding_company_registration}}- Registration number
```

### Settlor/Entity
```
{{settlor_entity_name}}         - Settlor organization name
{{settlor_registration}}        - Registration number
```

### Affiliated Entities (LOOP)
```
{% for entity in affiliated_entities %}
  {{entity.name}}               - Entity name
  {{entity.description}}        - What they do
  {{entity.registration}}       - Registration number
{% endfor %}
```

### Beneficiaries
```
{{beneficiary_description}}     - Who benefits (e.g., "underprivileged children")
{{beneficiary_category}}        - Category description
```

### Trust Ecosystem
```
{{trust_ecosystem_name}}        - Overall network name
{{affiliated_trust_names}}      - Comma-separated list of related trusts
```

### Charitable Purposes (LOOP)
```
{% for purpose in charitable_purposes %}
  {{loop.index}}. {{purpose}}
{% endfor %}
```

### Assets (LOOP - Schedule 1)
```
{% for asset in assets %}
  {{loop.index}}. {{asset.description}}
  Type: {{asset.type}}
  Value: KES {{"{:,.2f}".format(asset.value)}}
  {% if asset.lr_number %}LR Number: {{asset.lr_number}}{% endif %}
  {% if asset.location %}Location: {{asset.location}}{% endif %}
{% endfor %}

Total Value: KES {{"{:,.2f}".format(total_asset_value)}}
```

### Governance
```
{{quorum_percentage}}           - Quorum percentage (e.g., "51")
{{special_resolution_percentage}}- Special resolution % (e.g., "75")
{{ordinary_resolution_percentage}}- Ordinary resolution % (e.g., "51")
```

### Additional Details
```
{{trust_registration_number}}   - Registration number
{{trust_certificate_date}}      - Certificate date
{{trust_duration}}              - Duration (e.g., "perpetual succession")
{{trust_email}}                 - Contact email
{{trust_phone}}                 - Contact phone
{{trust_address}}               - Physical/postal address
```

## Common Variable Patterns

### Single Value
```
Replace: …………………………
With: {{variable_name}}
```

### Multiple Items (Loop)
```
Replace:
…………………………
…………………………
…………………………

With:
{% for item in items %}
{{item.property}}
{% endfor %}
```

### Conditional Display
```
{% if variable %}Display this: {{variable}}{% endif %}
```

### Number Formatting
```
KES {{"{:,.2f}".format(asset.value)}}
```
This formats 50000000 as KES 50,000,000.00

## Tips for Manual Updates

1. ✅ **Keep formatting** - Copy the original text style
2. ✅ **Match variable names** exactly as shown above
3. ✅ **Use loops** for multiple items (trustees, entities, assets)
4. ✅ **Test incrementally** - Update a section, then test
5. ✅ **Save frequently** - Keep backup copies

## Troubleshooting

### Issue: Variables not replaced
**Solution:** Check spelling of variable names in template vs test script

### Issue: Loop shows only one item
**Solution:** Verify loop syntax: `{% for item in items %}...{% endfor %}`

### Issue: Conditional not working
**Solution:** Check syntax: `{% if condition %}...{% endif %}`

### Issue: Number not formatted
**Solution:** Use: `{{"{:,.2f}".format(variable)}}`

## After Testing Successfully

Once your test shows all variables are replaced correctly:

1. ✅ Copy the updated template to: `hnc-legal-ai/backend/app/template_files/`
2. ✅ Update the database using the load script
3. ✅ Test with the full backend API
4. ✅ Update Mathew on completion

Good luck with the manual updates! 🚀
