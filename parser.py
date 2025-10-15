import pdfplumber
import re
import io
import json
import os
import requests
from typing import Dict, Any, List
from regex_patterns import REGEX_TEMPLATES

GEMINI_MODEL = "gemini-2.5-flash-preview-05-20"
API_URL_TEMPLATE = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent?key="

def extract_text_from_pdf(pdf_file: io.BytesIO) -> str:
    """Extracts text from all pages of the PDF file."""
    try:
        with pdfplumber.open(pdf_file) as pdf:
            full_text = ""
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    cleaned_text = re.sub(r'[\r\n]+', '\n', text)
                    full_text += cleaned_text + "\n"
            return full_text
    except Exception as e:
        print(f"Error during PDF text extraction: {e}")
        return ""

def identify_bank(text: str) -> str:
    """Identifies the bank based on keywords found in the text."""
    clean_text = text.upper().replace('\n', ' ')
    for bank_key, template in REGEX_TEMPLATES.items():
        identifiers_to_check = [i.upper() for i in template.get("identifier", [])]
        for identifier in identifiers_to_check:
            if identifier in clean_text:
                return bank_key
    return "unknown"

def extract_with_llm(full_text: str, api_key: str) -> Dict[str, Any]:
    """Uses Gemini LLM to extract structured data as a fallback."""
    if not api_key or api_key == "YOUR_GEMINI_API_KEY":
        return {"llm_status": "SKIPPED", "reason": "Gemini API Key is missing or placeholder."}

    response_schema = {
        "type": "OBJECT",
        "properties": {
            "statement_date": {"type": "STRING"},
            "payment_due_date": {"type": "STRING"},
            "total_due": {"type": "STRING"},
            "min_payment": {"type": "STRING"},
            "card_last_4_digits": {"type": "STRING"},
        },
    }

    system_prompt = (
        "You are an expert financial data extractor. Extract five specific fields "
        "into strict JSON. Use only data from the text; if missing, return 'NOT_FOUND'."
    )
    user_query = f"Extract data from the statement text:\n---\n{full_text}\n---"

    payload = {
        "contents": [{"parts": [{"text": user_query}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "generationConfig": {
            "responseMimeType": "application/json",
            "responseSchema": response_schema,
            "temperature": 0.0
        },
    }

    try:
        api_url = API_URL_TEMPLATE + api_key
        response = requests.post(api_url, headers={'Content-Type': 'application/json'}, json=payload)
        response.raise_for_status()
        result = response.json()

        if result.get('candidates'):
            json_text = result['candidates'][0]['content']['parts'][0]['text']
            llm_extracted_data = json.loads(json_text)
            llm_extracted_data["llm_status"] = "SUCCESS"
            return llm_extracted_data

        return {"llm_status": "FAILED", "reason": "Empty or malformed LLM response."}

    except requests.exceptions.HTTPError as err:
        return {"llm_status": "FAILED", "reason": f"HTTP Error: {err}"}
    except Exception as e:
        return {"llm_status": "FAILED", "reason": f"Error processing LLM response: {e}"}

def parse_statement(pdf_file: io.BytesIO, api_key: str = None) -> Dict[str, Any]:
    """Main function: parses PDF with RegEx, falls back to LLM if needed."""
    full_text = extract_text_from_pdf(pdf_file)
    if not full_text:
        return {"status": "FAILED", "reason": "Could not extract text from PDF."}

    bank_key = identify_bank(full_text)
    if bank_key == "unknown":
        supported = ', '.join(k.replace('_', ' ').title() for k in REGEX_TEMPLATES.keys())
        return {"status": "FAILED", "reason": f"Unknown issuer. Supported banks: {supported}"}

    template = REGEX_TEMPLATES.get(bank_key)
    patterns = template["patterns"]
    bank_display_name = template["identifier"][0]

    extracted_data = {
        "bank_name": bank_display_name,
        "status": "SUCCESS",
        "extraction_method": "RegEx",
        "raw_text": full_text
    }

    keys_to_search = ["statement_date", "payment_due_date", "total_due", "min_payment", "card_last_4_digits"]

    # RegEx Extraction
    for key in keys_to_search:
        extracted_data[key] = "NOT_FOUND"
        for pattern_str in patterns.get(key, []):
            try:
                pattern = re.compile(pattern_str, re.IGNORECASE | re.MULTILINE | re.DOTALL)
                match = pattern.search(full_text)
                if match:
                    value = match.group(1).replace('$', '').replace('£', '').replace('₹', '').strip()
                    if key in ["total_due", "min_payment"]:
                        if value.count(',') > 0 and '.' not in value:
                            value = value.replace(',', '')
                        elif value.count('.') > 1:
                            value = value.replace('.', '', value.count('.') - 1)
                        value = re.sub(r'[^\d.]', '', value)
                    value = re.sub(r'[\s\n]+', ' ', value).strip()
                    extracted_data[key] = value
                    break
            except re.error as e:
                print(f"Regex error for key '{key}': {e}")
                continue

    # LLM Fallback
    needs_fallback = any(extracted_data[key] == "NOT_FOUND" for key in ["total_due", "payment_due_date", "min_payment"])
    is_key_valid = api_key and api_key != "YOUR_GEMINI_API_KEY"

    if needs_fallback and is_key_valid:
        llm_results = extract_with_llm(full_text, api_key)
        extracted_data["llm_status"] = llm_results.get("llm_status", "SKIPPED")

        if llm_results.get("llm_status") == "SUCCESS":
            extracted_data["extraction_method"] = "RegEx/LLM Fallback"
            for key in keys_to_search:
                if extracted_data[key] == "NOT_FOUND" and llm_results.get(key) not in ["NOT_FOUND", None]:
                    extracted_data[key] = llm_results[key]
        elif llm_results.get("llm_status") == "FAILED":
            extracted_data["llm_error"] = llm_results.get("reason", "Unknown LLM error.")
    elif not is_key_valid:
        extracted_data["llm_status"] = "SKIPPED"
        extracted_data["llm_error"] = "Gemini API Key missing or placeholder."

    return extracted_data
