# HARA Files to Review

Place your HARA files here for compliance review.

## Supported Formats
- `.xlsx` - Excel workbook (preferred)
- `.txt` - Plain text HARA table
- `.pdf` - PDF document

## HARA Table Structure

Your HARA should contain these columns (at minimum):
1. **Hazard ID** - Unique identifier (HAZ-001, HAZ-002, etc.)
2. **Function/Item** - System function or item
3. **Malfunctioning Behavior** - Specific malfunction
4. **Hazardous Event** - Resulting hazard at vehicle level
5. **Operational Situation** - Driving scenario
6. **Severity (S)** - S0, S1, S2, or S3
7. **Exposure (E)** - E0, E1, E2, E3, or E4
8. **Controllability (C)** - C0, C1, C2, or C3
9. **ASIL** - QM, A, B, C, or D
10. **Safety Goal** - Safety goal statement
11. **Safe State** (optional) - Safe state definition
12. **FTTI** (optional) - Fault-Tolerant Time Interval

## File Naming
Use descriptive names:
- `BMS_HARA_v1.0.xlsx`
- `Wiper_System_HARA.xlsx`

## Usage
After placing your file here:
1. Ask the agent: **"Review the HARA with the checklist"**
2. Wait for the comprehensive review
3. Review results saved in: `generated_documents/03_HARA_Review/`

## Example
See `demo_files/example_hara_structure.txt` for expected format.