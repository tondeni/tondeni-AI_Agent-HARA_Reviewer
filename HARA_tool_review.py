# tool_review.py - HARA Review Tool
from cat.mad_hatter.decorators import tool
import os
import json
from datetime import datetime
from cat.log import log
import re

try:
    import openpyxl
    EXCEL_AVAILABLE = True
except ImportError:
    EXCEL_AVAILABLE = False
    log.warning("openpyxl not available - Excel file reading will be disabled")

try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    log.warning("PyPDF2 not available - PDF file reading will be disabled")


@tool(return_direct=True)
def generate_hara_review_template(tool_input, cat):
    """
    Generate a blank ISO 26262 HARA Review template with all checklist items.
    Creates both Word (.docx) and Excel (.xlsx) templates with empty status/comment/hint fields.
    
    Use this tool when user asks:
    - "Generate HARA review template"
    - "Create HARA review checklist"
    - "Make empty HARA review"
    
    Args:
        tool_input: Not used
        cat: Cheshire Cat instance
    
    Returns:
        Template review content (formatter will create files)
    """
    
    print("✅ TOOL CALLED: generate_hara_review_template")
    
    # Load complete checklist structure
    plugin_folder = os.path.dirname(__file__)
    checklist = load_hara_checklist(plugin_folder)
    
    # Create template entries for ALL checklist items with empty fields
    template_reviews = []
    
    for item in checklist.get("items", []):
        template_reviews.append({
            'id': item['id'],
            'category': item['category'],
            'requirement': item['requirement'],
            'description': item['description'],
            'status': '',  # Empty - to be filled by reviewer
            'comment': '',  # Empty - to be filled by reviewer
            'hint_for_improvement': ''  # Empty - to be filled by reviewer
        })
    
    # Format as the parser expects
    template_content = "ISO 26262-3 - HARA Review Template\n\n"
    template_content += f"Total checklist items: {len(template_reviews)}\n\n"
    
    for review in template_reviews:
        template_content += f"""**ID:** {review['id']}
**Category:** {review['category']}
**Requirement:** {review['requirement']}
**Description:** {review['description']}
**Status:** {review['status']}
**Comment:** {review['comment']}
**Hint for improvement:** {review['hint_for_improvement']}

"""
    
    # Set working memory flags for formatter
    cat.working_memory["document_type"] = "hara_review"
    cat.working_memory["reviewed_item"] = "Template - HARA Review"
    cat.working_memory["is_template"] = True
    
    return template_content


@tool(return_direct=True)
def review_hara(tool_input, cat):
    """
    Review the HARA (Hazard Analysis and Risk Assessment) against ISO 26262-3 compliance checklist.
    
    This tool loads the HARA from the plugin folder and provides assessment results 
    with specific suggestions for improvement.
    
    Use this tool when user asks:
    - "Review the HARA"
    - "Check HARA compliance"
    - "Review HARA with checklist"
    
    Args:
        tool_input: Input from the user (not used in this tool)
        cat: Cheshire Cat instance
    
    Returns:
        Assessment results with compliance score and improvement suggestions
    """

    print("✅ TOOL CALLED: review_hara")
 
    # Get the plugin's root folder path
    plugin_folder = os.path.dirname(__file__)
    hara_folder = os.path.join(plugin_folder, "hara_to_review")
    
    # Check if hara_to_review folder exists
    if not os.path.exists(hara_folder):
        return "❌ Error: hara_to_review folder not found."
    
    # Step 1: Load checklist from JSON file
    checklist = load_hara_checklist(plugin_folder)

    # Step 2: Load the actual HARA content
    hara_content = load_hara_content(plugin_folder)
    
    if not hara_content:
        return """❌ No HARA file found.

**Please:**
1. Place your HARA file in the `hara_to_review/` folder
2. Supported formats: `.xlsx`, `.txt`, `.pdf`
3. Try again with: "Review the HARA with the checklist"

**HARA File Requirements:**
The HARA table should contain columns:
- Hazard ID
- Function/Item
- Malfunctioning Behavior
- Hazardous Event
- Operational Situation
- Severity (S), Exposure (E), Controllability (C)
- ASIL
- Safety Goal
- Safe State, FTTI (optional)
"""
    
    # Step 3: Generate the review
    response = generate_hara_review(hara_content, checklist, cat)

    cat.working_memory["document_type"] = "hara_review"
    cat.working_memory["reviewed_item"] = "HARA under review"
    return response 


def generate_hara_review(hara_content, checklist, cat):
    """
    Generate individual review for HARA content using LLM.
    
    Args:
        hara_content (str): The HARA document content
        checklist (dict): Review checklist
        cat: Cheshire Cat instance
        
    Returns:
        str: Formatted review results
    """
    
    checklist_json = json.dumps(checklist, indent=2)
    
    prompt = f"""You are a Functional Safety expert reviewing a HARA (Hazard Analysis and Risk Assessment) according to ISO 26262-3:2018 Clause 6.

**HARA Content:**
{hara_content[:15000]}

**Review Checklist:**
{checklist_json}

**Your Task:**
Use the checklist to evaluate the provided HARA. For each checklist item, determine if it was met or not.

**Review Criteria:**
- **Pass**: Requirement fully satisfied with clear evidence
- **Fail**: Requirement not met or insufficient evidence
- **Partial Pass**: Requirement partially met but needs improvement
- **Not Applicable**: Requirement does not apply to this HARA

**CRITICAL Instructions:**
1. Be **specific** - cite exact evidence from the HARA (e.g., "Hazard HAZ-001 shows S3, E2, C3")
2. Be **constructive** - provide actionable improvement hints for Fail/Partial Pass
3. Check **calculations** - verify ASIL determination matches ISO 26262-3 Table 4
4. Check **completeness** - verify all required fields are populated
5. Check **consistency** - verify S/E/C ratings align with descriptions

**Output Format:**
For each checklist item, provide:

**ID:** [ID]  
**Category:** [Category Name]  
**Requirement:** [Requirement text]  
**Description:** [Description from checklist]  
**Status:** Pass / Fail / Partial Pass / Not Applicable  
**Comment:** [Your detailed assessment with specific evidence]  
**Hint for improvement:** [Actionable suggestion for Fail/Partial Pass, or "N/A" for Pass]

After each item, insert a blank line or separator.

**Begin your review now:**
"""
    
    return cat.llm(prompt)


def load_hara_checklist(plugin_folder):
    """
    Load the ISO 26262-3 HARA compliance checklist from JSON file.
    
    Args:
        plugin_folder (str): Path to plugin root folder
        
    Returns:
        dict: Parsed checklist data
    """
    checklist_path = os.path.join(plugin_folder, "checklists", "hara_review_checklist.json")

    try:
        with open(checklist_path, "r", encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError(f"Checklist file not found at {checklist_path}")
    except Exception as e:
        log.error(f"Error loading checklist: {e}")
        raise


def load_hara_content(plugin_folder):
    """
    Load HARA content from file in hara_to_review folder.
    Supports .xlsx, .txt, .pdf formats.
    
    Args:
        plugin_folder (str): Path to plugin root folder
        
    Returns:
        str: HARA content as text
    """
    hara_folder = os.path.join(plugin_folder, "hara_to_review")
    
    if not os.path.exists(hara_folder):
        log.error("hara_to_review folder not found")
        return None
    
    supported_extensions = ['.xlsx', '.txt', '.pdf']
    
    for filename in os.listdir(hara_folder):
        file_path = os.path.join(hara_folder, filename)
        if os.path.isfile(file_path):
            _, ext = os.path.splitext(filename.lower())
            if ext in supported_extensions:
                log.info(f"📄 Processing HARA file: {filename}")
                content = extract_file_content(file_path, ext)
                
                if content and content.strip():
                    log.info(f"📝 Extracted {len(content)} characters from {filename}")
                    return content
                else:
                    log.warning(f"⚠️ File {filename} appears to be empty or unreadable")
    
    log.warning("❌ No supported HARA file found")
    return None


def extract_file_content(file_path, file_extension):
    """
    Extract text content from different file formats.
    
    Args:
        file_path (str): Path to the file
        file_extension (str): File extension (.xlsx, .txt, .pdf)
        
    Returns:
        str: Extracted text content
    """
    try:
        if file_extension == '.txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        
        elif file_extension == '.xlsx' and EXCEL_AVAILABLE:
            return extract_excel_content(file_path)
        
        elif file_extension == '.pdf' and PDF_AVAILABLE:
            content = ""
            with open(file_path, 'rb') as f:
                pdf_reader = PyPDF2.PdfReader(f)
                for page in pdf_reader.pages:
                    content += page.extract_text() + "\n"
            return content
        
        else:
            log.warning(f"Unsupported or unavailable format: {file_extension}")
            return ""
    
    except Exception as e:
        log.error(f"Error extracting content from {file_path}: {str(e)}")
        return ""


def extract_excel_content(file_path):
    """
    Extract HARA table content from Excel file.
    
    Args:
        file_path (str): Path to Excel file
        
    Returns:
        str: Formatted HARA content as text
    """
    try:
        wb = openpyxl.load_workbook(file_path, data_only=True)
        content = []
        
        # Process each sheet
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            content.append(f"\n=== Sheet: {sheet_name} ===\n")
            
            # Extract all rows
            for row in ws.iter_rows(values_only=True):
                # Skip empty rows
                if any(cell is not None for cell in row):
                    row_text = " | ".join([str(cell) if cell is not None else "" for cell in row])
                    content.append(row_text)
        
        return "\n".join(content)
    
    except Exception as e:
        log.error(f"Error reading Excel file: {e}")
        return ""