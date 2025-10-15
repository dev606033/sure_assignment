Financial Data Harvester: The Credit Card Statement Parser
Dealing with credit card statements from different banks can be a headache. This tool solves that by automatically extracting the few key pieces of data you actually need—like the Total Due and Payment Due Date—no matter the bank's format.

Built with Streamlit for a simple web interface, this app combines the speed of classic RegEx with the intelligence of Google's Gemini LLM to give you reliable results every time.

✨ Why This Parser Is So Reliable
This application uses a powerful two-step approach to guarantee data capture:

RegEx Precision (First Attempt): We first try to match the data using bank-specific regular expressions. This is extremely fast and accurate when the statement format is known.

LLM Fallback (If Needed): If the RegEx fails to find critical fields (maybe due to a slight change in the bank's PDF layout), the application seamlessly hands the raw text over to the Gemini API. The LLM then analyzes the document and extracts the required data as a backup, ensuring you never miss a number.

🚀 Getting Started
Follow these steps to get the parser running on your local machine.

Prerequisites
You'll need Python installed and access to the Gemini API.

1. Set Up Your Environment
Create a simple project folder and place all four files (app.py, parser.py, regex_patterns.py, and this README.md) inside it.

You'll also need a .env file to store your Gemini API key:

GEMINI_API_KEY="YOUR_API_KEY_HERE"

2. Install Dependencies
Install the necessary Python packages, including pdfplumber for text extraction and requests for the API calls:

pip install streamlit pdfplumber pandas requests python-dotenv

3. Run the App
Launch the application directly using Streamlit:

streamlit run app.py

Your browser should open automatically, ready for you to upload your first statement!
