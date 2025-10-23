# How the Template Variable System Works

## Complete Data Flow Diagram

```
┌──────────────────────────────────────────────────────────────────────┐
│                         LAWYER (Frontend)                             │
│                                                                       │
│  Fills out intake form:                                              │
│  • Trust name: "Kenya Education Trust"                               │
│  • Settlor: "John Kamau"                                            │
│  • Trustees: ["Sarah Wanjiru", "Peter Mwangi"]                      │
│  • Assets: [{description: "Land...", value: 5000000}, ...]          │
└───────────────────────────┬──────────────────────────────────────────┘
                            │
                            │ HTTP POST request
                            ▼
┌──────────────────────────────────────────────────────────────────────┐
│                    BACKEND API (FastAPI)                              │
│  Endpoint: POST /api/documents/generate                              │
│                                                                       │
│  Receives JSON:                                                       │
│  {                                                                    │
│    "template_id": 5,                                                 │
│    "case_data": {                                                    │
│      "trust_name": "Kenya Education Trust",                          │
│      "settlor_name": "John Kamau",                                   │
│      "settlor_id": "12345678",                                       │
│      "trustees": [                                                   │
│        {"name": "Sarah Wanjiru", "id_number": "87654321"},          │
│        {"name": "Peter Mwangi", "id_number": "11223344"}            │
│      ],                                                              │
│      "assets": [...]                                                 │
│    }                                                                 │
│  }                                                                   │
└───────────────────────────┬──────────────────────────────────────────┘
                            │
                            │ Data validation
                            ▼
┌──────────────────────────────────────────────────────────────────────┐
│              VALIDATION LAYER (Pydantic Schema)                       │
│  File: app/validation/trust_deed_schema.py                           │
│                                                                       │
│  Validates:                                                          │
│  ✓ Trust name is not empty                                          │
│  ✓ Settlor name has at least 2 words                                │
│  ✓ ID numbers are 6-15 digits                                       │
│  ✓ Assets have descriptions > 10 chars                              │
│  ✓ Asset values > 0                                                 │
│  ✓ All required fields present                                      │
│                                                                       │
│  If validation fails → Return error to lawyer                        │
│  If validation passes → Continue to template engine                  │
└───────────────────────────┬──────────────────────────────────────────┘
                            │
                            │ Validated data
                            ▼
┌──────────────────────────────────────────────────────────────────────┐
│                  TEMPLATE ENGINE SERVICE                              │
│  Uses: docxtpl library (Jinja2 templating)                          │
│                                                                       │
│  1. Load template from database:                                     │
│     Template.query.get(template_id)                                  │
│     → Gets file path: "app/template_files/Charitable_Trust.docx"    │
│                                                                       │
│  2. Load .docx file:                                                 │
│     doc = DocxTemplate("Charitable_Trust.docx")                      │
│                                                                       │
│  3. Prepare context (data dictionary):                               │
│     context = {                                                      │
│       "trust_name": "Kenya Education Trust",                         │
│       "day": "15",                                                   │
│       "month": "January",                                            │
│       "year": "2025",                                                │
│       "trustees": [                                                  │
│         {"name": "Sarah Wanjiru", "id_number": "87654321"},         │
│         {"name": "Peter Mwangi", "id_number": "11223344"}           │
│       ]                                                              │
│     }                                                                │
│                                                                       │
│  4. Render template:                                                 │
│     doc.render(context)  ← THIS IS WHERE THE MAGIC HAPPENS!          │
│                                                                       │
│     The docxtpl library:                                             │
│     • Reads the .docx file                                           │
│     • Finds all {{variables}} in the document                        │
│     • Replaces {{trust_name}} with "Kenya Education Trust"           │
│     • Processes loops: {% for trustee in trustees %}...{% endfor %}  │
│     • Handles conditionals: {% if asset.lr_number %}...{% endif %}   │
│                                                                       │
│  5. Save generated document:                                         │
│     doc.save("Generated_Trust_Deed.docx")                            │
└───────────────────────────┬──────────────────────────────────────────┘
                            │
                            │ Generated .docx file
                            ▼
┌──────────────────────────────────────────────────────────────────────┐
│                     FINAL DOCUMENT                                    │
│                                                                       │
│  THE KENYA EDUCATION TRUST                                           │
│                                                                       │
│  THIS DEED is made this 15 day of January 2025                       │
│                                                                       │
│  TRUSTEES:                                                           │
│  Sarah Wanjiru, ID: 87654321                                        │
│  Peter Mwangi, ID: 11223344                                         │
│                                                                       │
│  (All variables replaced with actual data!)                          │
└───────────────────────────┬──────────────────────────────────────────┘
                            │
                            │ Send to lawyer
                            ▼
┌──────────────────────────────────────────────────────────────────────┐
│                    LAWYER DOWNLOADS FILE                              │
│                      Ready to sign!                                   │
└──────────────────────────────────────────────────────────────────────┘
```

## The Key Component: docxtpl (Jinja2)

### What is docxtpl?
docxtpl is a Python library that uses **Jinja2 templating** inside Microsoft Word documents.

### How does it know what to replace?

**1. Variable Matching by Name**
```
Template:     {{trust_name}}
Data:         {"trust_name": "Kenya Education Trust"}
Result:       Kenya Education Trust
```

The library **matches the variable name exactly**. It:
- Scans the .docx file for `{{variable_name}}`
- Looks in the `context` dictionary for `"variable_name"`
- Replaces `{{variable_name}}` with the value from the dictionary

**2. Loops for Multiple Items**
```
Template:
{% for trustee in trustees %}
  {{trustee.name}} - ID: {{trustee.id_number}}
{% endfor %}

Data:
{
  "trustees": [
    {"name": "Sarah", "id_number": "123"},
    {"name": "John", "id_number": "456"}
  ]
}

Result:
Sarah - ID: 123
John - ID: 456
```

**3. Conditional Display**
```
Template:
{% if asset.lr_number %}
  LR Number: {{asset.lr_number}}
{% endif %}

Data:
{"asset": {"lr_number": "LR 209/123"}}

Result:
LR Number: LR 209/123

---

Data (no LR number):
{"asset": {"lr_number": ""}}

Result:
(Nothing displayed - condition false)
```

## The Mapping Process

### Step 1: Lawyer Input Form (Frontend)
```javascript
// Form fields
<input name="trust_name" value="Kenya Education Trust" />
<input name="settlor_name" value="John Kamau" />
<input name="settlor_id" value="12345678" />
```

### Step 2: Frontend Sends Data to Backend
```javascript
const formData = {
  template_id: 5,
  case_data: {
    trust_name: "Kenya Education Trust",
    settlor_name: "John Kamau",
    settlor_id: "12345678",
    // ... more data
  }
}

fetch('/api/documents/generate', {
  method: 'POST',
  body: JSON.stringify(formData)
})
```

### Step 3: Backend Creates Context Dictionary
```python
# File: app/services/document_service.py

def generate_document(template_id, case_data):
    # Extract data from request
    context = {
        "trust_name": case_data["trust_name"],
        "settlor_name": case_data["settlor_name"],
        "settlor_id": case_data["settlor_id"],
        "day": "15",
        "month": "January",
        "year": "2025",
        # ... etc
    }
    
    # Load template
    template = DocxTemplate("Charitable_Trust.docx")
    
    # Render (replace variables)
    template.render(context)
    
    # Save result
    template.save("output.docx")
    
    return "output.docx"
```

### Step 4: docxtpl Does the Replacement
Internally, docxtpl:
1. Opens the .docx file (which is actually a ZIP file)
2. Extracts the XML content
3. Finds patterns like `{{trust_name}}`
4. Looks up `context["trust_name"]`
5. Replaces the text
6. Rebuilds the .docx file with new content
7. **Preserves ALL formatting** (fonts, colors, tables, etc.)

## Why Variable Names Must Match EXACTLY

```python
# Template has:
{{trust_name}}

# Context must have:
context = {
    "trust_name": "Kenya Education Trust"  ✅ WORKS
}

# These WON'T work:
context = {
    "trustName": "..."      ❌ Wrong - camelCase
    "Trust_Name": "..."     ❌ Wrong - capital T
    "trustname": "..."      ❌ Wrong - no underscore
    "name": "..."           ❌ Wrong - different variable
}
```

## Example: Complete Flow for Charitable Trust

### 1. You manually update the template in Word:
```
Replace:  ………………………………
With:     {{trust_name}}

Replace:  …………, P.O. BOX ………, ……………
With:     {% for trustee in trustees %}
          {{trustee.name}}, P.O. BOX {{trustee.pobox}}, {{trustee.county}}
          {% endfor %}
```

### 2. Lawyer fills form in frontend:
```
Trust Name: Kenya Education Trust
Trustee 1: Sarah Wanjiru, Box: 12345-00100, County: Nairobi
Trustee 2: John Mwangi, Box: 54321-00200, County: Kiambu
```

### 3. Frontend sends to backend:
```json
{
  "trust_name": "Kenya Education Trust",
  "trustees": [
    {
      "name": "Sarah Wanjiru",
      "pobox": "12345-00100",
      "county": "Nairobi"
    },
    {
      "name": "John Mwangi",
      "pobox": "54321-00200",
      "county": "Kiambu"
    }
  ]
}
```

### 4. Backend renders template:
```python
context = request_data  # The JSON above

template = DocxTemplate("Charitable_Trust.docx")
template.render(context)
template.save("output.docx")
```

### 5. Final document shows:
```
THE KENYA EDUCATION TRUST

Sarah Wanjiru, P.O. BOX 12345-00100, Nairobi
John Mwangi, P.O. BOX 54321-00200, Kiambu
```

## Summary

**The system knows what to replace because:**

1. **You** manually add `{{variable_name}}` in the Word template
2. **The lawyer** fills out a form with matching field names
3. **The frontend** sends data with those exact variable names
4. **The backend** creates a context dictionary with those exact keys
5. **docxtpl** matches `{{variable_name}}` to `context["variable_name"]`
6. **Magic happens** - variables are replaced, loops execute, document is generated!

**The mapping is done by EXACT NAME MATCHING** - that's why it's critical that:
- Template variables: `{{trust_name}}`
- Form field names: `trust_name`
- JSON keys: `"trust_name"`
- Context keys: `"trust_name"`

**ALL MUST MATCH EXACTLY!**
