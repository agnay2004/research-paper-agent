# Research Paper Agent

An automated agent that searches for research papers on arXiv, Semantic Scholar, and Google Scholar, downloads the PDFs, summarizes them using AI, and sends an email report.

## Features

- **Multi-source search**: Fetches papers from arXiv, Semantic Scholar, and Google Scholar (via SerpAPI).
- **PDF Processing**: Downloads and extracts text from the first few pages of the PDF.
- **AI-Powered Summarization**: Uses Groq (Llama-3 models) to generate concise summaries of research papers.
- **Email Notifications**: Sends an organized report of new papers to your inbox.
- **Database Tracking**: Keeps track of processed papers to avoid duplicates.

## Prerequisites

- Python 3.8+
- [Groq API Key](https://console.groq.com/)
- [SerpAPI Key](https://serpapi.com/) (Optional, for Google Scholar)
- Gmail App Password (if using Gmail for notifications)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/research-paper-agent.git
   cd research-paper-agent
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # On Windows
   .\venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:
   - Copy `.env.example` to `.env`.
   - Fill in your API keys and email credentials.
   ```bash
   cp .env.example .env
   ```

## Usage

Run the main agent:
```bash
python main.py
```
Enter the research topic when prompted.

## Project Structure

- `main.py`: Entry point of the application.
- `paper_fetcher.py`: Logic for fetching papers from various APIs.
- `summarizer.py`: AI summarization using Groq and PDF text extraction.
- `notifier.py`: Email notification logic.
- `database.py`: SQLite database operations for tracking papers.
- `config.py`: Configuration loader.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
