"""
Main entry point for the Research Paper Agent.
Coordinates fetching, summarizing, and notifying the user about new papers.
"""
from paper_fetcher import fetch_all_papers, download_pdf
from summarizer import summarize
from database import paper_exists, save_paper
from notifier import send_email


def run_agent():
    """
    Main loop for the research paper agent.
    Asks for a topic, fetches papers, generates summaries, and sends an email.
    """

    topic = input("Enter research topic: ")

    print("\nStarting Research Paper Agent...\n")

    papers = fetch_all_papers(topic)

    report = ""

    for p in papers:

        title = p.get("title", "Unknown Paper")
        paper_id = p.get("id")

        print("\nProcessing:", title)

        # Skip already processed papers
        if paper_exists(paper_id):
            print("Already processed, skipping...")
            continue

        # Download PDF
        pdf_path = download_pdf(p.get("link"), title)

        # Generate summary (using abstract + PDF text)
        summary = summarize(p.get("summary"), pdf_path)

        # Save paper info in database
        save_paper(
            paper_id,
            title,
            summary,
            p.get("link"),
            str(p.get("published"))
        )

        report += f"""
================================

Source: {p.get('source')}

Title: {title}

Authors: {p.get('authors')}

Journal / Venue: {p.get('journal')}

PDF saved at:
{pdf_path}

AI Analysis:
{summary}

Paper Link:
{p.get('link')}

================================
"""

    # Send email if new papers exist
    if report.strip():

        print("\nSending email report...\n")

        send_email(report)

    else:

        print("\nNo new papers found.\n")


if __name__ == "__main__":
    run_agent()