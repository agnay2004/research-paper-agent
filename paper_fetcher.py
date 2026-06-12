"""
Module for fetching research papers from various sources including arXiv, 
Semantic Scholar, and Google Scholar.
"""
import arxiv
import requests
import os
from serpapi import GoogleSearch
from config import SERPAPI_KEY


def is_valid_venue(venue):
    """
    Filter results based on whether the venue name contains academic keywords.
    """

    if not venue:
        return False

    venue = venue.lower()

    keywords = [
        "journal","transactions","conference","symposium",
        "ieee","acm","springer","elsevier",
        "neurips","icml","iclr","cvpr","eccv","aaai"
    ]

    return any(k in venue for k in keywords)


# -----------------------------
# PDF Downloader
# -----------------------------
def download_pdf(url, title):
    """
    Download a PDF from a given URL and save it to the papers_pdf directory.
    
    Args:
        url (str): The URL of the PDF.
        title (str): The title of the paper (used for naming the file).
        
    Returns:
        str: The local path to the downloaded PDF if successful, else None.
    """

    try:

        os.makedirs("papers_pdf", exist_ok=True)

        filename = title.replace(" ", "_")[:80] + ".pdf"

        path = os.path.join("papers_pdf", filename)

        response = requests.get(url, timeout=15)

        if response.status_code == 200:

            with open(path, "wb") as f:
                f.write(response.content)

            print("PDF downloaded:", filename)

            return path

    except Exception as e:

        print("PDF download failed:", e)

    return None


# -----------------------------
# arXiv
# -----------------------------
def get_arxiv_papers(topic):
    """Search for research papers on arXiv."""

    print("Searching arXiv...")

    search = arxiv.Search(
        query=f'ti:"{topic}" OR abs:"{topic}"',
        max_results=20
    )

    papers = []

    for r in search.results():

        venue = r.comment or ""

        if not is_valid_venue(venue):
            continue

        papers.append({
            "id": r.entry_id,
            "title": r.title,
            "summary": r.summary,
            "authors": ", ".join(a.name for a in r.authors),
            "journal": venue,
            "link": r.pdf_url,
            "published": r.published.year,
            "source": "arXiv"
        })

    return papers[:4]


# -----------------------------
# Semantic Scholar
# -----------------------------
def get_semantic_papers(topic):
    """Search for research papers on Semantic Scholar."""

    print("Searching Semantic Scholar...")

    url = "https://api.semanticscholar.org/graph/v1/paper/search"

    params = {
        "query": topic,
        "limit": 30,
        "fields": "title,abstract,year,authors,venue,url"
    }

    papers = []

    try:

        data = requests.get(url, params=params, timeout=10).json()

        for p in data.get("data", []):

            venue = p.get("venue")

            if not is_valid_venue(venue):
                continue

            papers.append({
                "id": p.get("paperId"),
                "title": p.get("title"),
                "summary": p.get("abstract"),
                "authors": ", ".join(a["name"] for a in p.get("authors", [])),
                "journal": venue,
                "link": p.get("url"),
                "published": p.get("year"),
                "source": "Semantic Scholar"
            })

    except Exception as e:

        print("Semantic Scholar error:", e)

    return papers[:4]


# -----------------------------
# Google Scholar
# -----------------------------
def get_scholar_papers(topic):
    """Search for research papers on Google Scholar via SerpAPI."""

    print("Searching Google Scholar...")

    papers = []

    try:

        params = {
            "engine": "google_scholar",
            "q": topic,
            "api_key": SERPAPI_KEY,
            "num": 20
        }

        search = GoogleSearch(params)

        results = search.get_dict()

        for r in results.get("organic_results", []):

            title = r.get("title")
            link = r.get("link")

            info = r.get("publication_info", {}).get("summary", "")

            if not is_valid_venue(info):
                continue

            papers.append({
                "id": title,
                "title": title,
                "summary": info,
                "authors": info,
                "journal": info,
                "link": link,
                "published": "",
                "source": "Google Scholar"
            })

            if len(papers) >= 4:
                break

    except Exception as e:

        print("Scholar error:", e)

    return papers


def fetch_all_papers(topic):
    """
    Fetch papers from all supported sources and return a combined list.
    """

    papers = []

    papers += get_arxiv_papers(topic)
    papers += get_semantic_papers(topic)
    papers += get_scholar_papers(topic)

    print("\nTotal papers fetched:", len(papers))

    return papers