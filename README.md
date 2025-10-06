# AI_Agent-HARA_Reviewer
A plugin that reviews a HARA (Hazard Analysis and Risk Assessment) work product based on ISO 26262-3 compliance checklist

## Overview
This plugin enables the AI agent to:
- Review HARA tables against ISO 26262-3:2018 Clause 6 requirements
- Generate compliance reports with Pass/Fail/N/A assessments
- Provide improvement hints for non-compliant items
- Create review templates for manual assessments

## USAGE

### Review Existing HARA
1. Place your HARA file in `hara_to_review/` folder
   - Supported formats: `.xlsx`, `.txt`, `.pdf`
2. Ask the agent: **"Review the HARA with the checklist"**

### Generate Review Template
Ask the agent: **"Generate HARA review template"**

## Supported HARA Formats

The plugin can review HARA tables with the following columns:
- Hazard ID
- Function / Item
- Malfunctioning Behavior
- Hazardous Event
- Operational Situation
- Severity (S)
- Exposure (E)
- Controllability (C)
- ASIL
- Safety Goal
- Safe State (optional)
- FTTI (optional)

## Review Checklist Categories

The checklist covers:
1. **Hazard Identification** - Completeness and traceability
2. **Operational Situations** - Scenario definition and classification
3. **Severity Assessment** - S0-S3 classification correctness
4. **Exposure Assessment** - E0-E4 classification correctness
5. **Controllability Assessment** - C0-C3 classification correctness
6. **ASIL Determination** - Calculation correctness per Table 4
7. **Safety Goals** - Formulation and completeness
8. **Safe States & FTTI** - Definition and justification
9. **Documentation Quality** - Completeness and clarity
10. **Traceability** - Links to Item Definition and FSC

## Output

The plugin generates:
- **Word Document** - Detailed review report with findings
- **Excel Workbook** - Tabular review results with status and hints

Both files saved in: `generated_documents/03_HARA_Review/`

## ISO 26262 Compliance

This plugin implements review criteria from:
- ✅ ISO 26262-3:2018 Clause 6.4.2 - Situation analysis
- ✅ ISO 26262-3:2018 Clause 6.4.3 - Hazard identification
- ✅ ISO 26262-3:2018 Clause 6.4.4 - Classification (S, E, C)
- ✅ ISO 26262-3:2018 Clause 6.4.5 - ASIL determination
- ✅ ISO 26262-3:2018 Clause 6.4.6 - Safety goal determination
- ✅ ISO 26262-8:2018 Clause 6 - Configuration management

## TODO
1. Add boundary diagram review capability
2. Support for multi-sheet Excel workbooks
3. Integration with HARA Assistant plugin for direct review
4. Automated ASIL calculation verification