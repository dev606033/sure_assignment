

# Base patterns 
DATE_PATTERNS = [
    r"\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4}",  # 12/03/2023, 12-03-23, 12.03.2023
    r"\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{2,4}",  # 12 Mar 2023
    r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{2,4}",  # Mar 12, 2023
]

AMOUNT_PATTERNS = [
    r"(?:Rs\.?\s*|INR\s*|₹\s*)?([\d,]+\.?\d{0,2})",
    r"([\d,]+\.\d{2})",
    r"([\d,]+)",
]

REGEX_TEMPLATES = {
    
    "hdfc": {
        "identifier": ["HDFC BANK", "HDFC"],
        "patterns": {
            "statement_date": [
                r"Statement\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Statement\s+Dt\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Date\s+of\s+Statement\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Statement\s+Period.*?to\s+(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Stmt\.?\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Billing\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
            ],
            "payment_due_date": [
                r"Payment\s+Due\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Due\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Pay\s+by\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Payment\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Last\s+Date\s+(?:of|for)\s+Payment\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"(?:Payment\s+)?Due\s+on\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
            ],
            "total_due": [
                r"Total\s+Amount\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Amount\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Outstanding\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Payable\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"(?:Total\s+)?Payment\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Current\s+(?:Amount\s+)?Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Balance\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
            ],
            "min_payment": [
                r"Minimum\s+Amount\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Minimum\s+Payment\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Minimum\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Min\.?\s+Amount\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Min\.?\s+Payment\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"MAD\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Minimum\s+Amt\.?\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
            ],
            "card_last_4_digits": [
                r"Card\s+(?:No|Number|Account)\s*:?\s*.*?[\*Xx]{4,}(\d{4})",
                r"Credit\s+Card\s+(?:No|Number)\s*:?\s*.*?[\*Xx]{4,}(\d{4})",
                r"Card\s+ending\s+(?:in|with)\s*:?\s*(\d{4})",
                r"[\*Xx]{4,}\s*(\d{4})",
                r"XXXX[\s\-]*(\d{4})",
                r"Card:\s*[\*Xx]+(\d{4})",
                r"A\/c\s+No\.?\s*:?\s*.*?(\d{4})",
            ],
        },
    },

    
    "axis": {
        "identifier": ["AXIS BANK", "FLIPKART AXIS"],
        "patterns": {
            "statement_date": [
                r"Statement\s+(?:Generation\s+)?Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Statement\s+Dt\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Billing\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Statement\s+Period.*?to\s+(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Date\s+of\s+Statement\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
            ],
            "payment_due_date": [
                r"Payment\s+Due\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Due\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Pay\s+by\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Payment\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Last\s+Payment\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
            ],
            "total_due": [
                r"Total\s+(?:Amount\s+)?(?:Payment\s+)?Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Outstanding\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Amount\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Closing\s+Balance\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Payable\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Current\s+Dues\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
            ],
            "min_payment": [
                r"Minimum\s+(?:Amount\s+)?Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"MAD\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Min\.?\s+Payment\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Minimum\s+Payment\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Minimum\s+Amt\.?\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
            ],
            "card_last_4_digits": [
                r"Credit\s+Card\s+Number\s*:?\s*.*?[\*Xx]{4,}(\d{4})",
                r"Card\s+Number\s*:?\s*.*?[\*Xx]{4,}(\d{4})",
                r"[\*Xx]{4,}[\s\-]*(\d{4})",
                r"Card\s+No\.?\s*:?\s*.*?(\d{4})",
                r"XXXX[\s\-]*(\d{4})",
            ],
        },
    },

    "icici": {
        "identifier": ["ICICI BANK", "ICICI"],
        "patterns": {
            "statement_date": [
                r"Statement\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Date\s+of\s+Statement\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Statement\s+Period.*?to\s+(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Billing\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Statement\s+as\s+on\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
            ],
            "payment_due_date": [
                r"(?:Payment\s+)?Due\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Pay\s+by\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Payment\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Due\s+on\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
            ],
            "total_due": [
                r"(?:Your\s+)?Total\s+Amount\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Outstanding\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Amount\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Payment\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Current\s+(?:Amount\s+)?Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
            ],
            "min_payment": [
                r"Minimum\s+(?:Amount\s+)?Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"MAD\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Minimum\s+Payment\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Min\.?\s+(?:Amt|Amount)\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
            ],
            "card_last_4_digits": [
                r"Card\s+Account\s+No\.?\s*:?\s*.*?(\d{4})",
                r"Card\s+Number\s*:?\s*.*?[\*Xx]+(\d{4})",
                r"[\*Xx]{4,}[\s\-]*(\d{4})",
                r"Credit\s+Card\s+No\.?\s*:?\s*.*?(\d{4})",
                r"XXXX[\s\-]*(\d{4})",
            ],
        },
    },

    "bob": {
        "identifier": ["BANK OF BARODA", "BOBCARD", "BOB CARD"],
        "patterns": {
            "statement_date": [
                r"Statement\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Billing\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Date\s+of\s+Statement\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Statement\s+Period.*?to\s+(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
            ],
            "payment_due_date": [
                r"(?:Payment\s+)?Due\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Pay\s+by\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Payment\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Last\s+Date\s+(?:of|for)\s+Payment\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
            ],
            "total_due": [
                r"Total\s+(?:Amount\s+)?Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Outstanding\s+(?:Amount|Balance)\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Outstanding\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Amount\s+Payable\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Payment\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
            ],
            "min_payment": [
                r"Minimum\s+(?:Amount\s+)?Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"MAD\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Minimum\s+Payment\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Min\.?\s+(?:Amt|Amount)\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
            ],
            "card_last_4_digits": [
                r"Card\s+(?:No|Number)\s*:?\s*.*?[\*Xx]+(\d{4})",
                r"BOBCARD.*?(\d{4})",
                r"[\*Xx]{4,}[\s\-]*(\d{4})",
                r"Credit\s+Card\s+No\.?\s*:?\s*.*?(\d{4})",
            ],
        },
    },

   
    "yes": {
        "identifier": ["YES BANK", "YES FIRST", "YES CREDIT"],
        "patterns": {
            "statement_date": [
                r"Statement\s+(?:Date|Period).*?to\s+(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Statement\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Billing\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Date\s+of\s+Statement\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
            ],
            "payment_due_date": [
                r"Payment\s+Due\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Due\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Pay\s+by\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
                r"Payment\s+Date\s*:?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})",
            ],
            "total_due": [
                r"Total\s+Dues?\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Closing\s+Balance\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Amount\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Outstanding\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Total\s+Payment\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
            ],
            "min_payment": [
                r"Minimum\s+Amount\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"MAD\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Minimum\s+Payment\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
                r"Min\.?\s+(?:Amt|Amount)\s+Due\s*:?\s*(?:Rs\.?\s*|₹\s*)?([\d,]+\.?\d{0,2})",
            ],
            "card_last_4_digits": [
                r"Card\s+Number\s*:?\s*.*?[\*Xx]+(\d{4})",
                r"[\*Xx]{4,}[\s\-]*(\d{4})",
                r"Credit\s+Card\s+No\.?\s*:?\s*.*?(\d{4})",
                r"XXXX[\s\-]*(\d{4})",
            ],
        },
    },
}