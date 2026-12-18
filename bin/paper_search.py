#!/usr/bin/env python3
"""
Academic Paper Search CLI for Deep Research & Scientific Reasoning
Searches official arXiv and OpenAlex academic databases directly with zero API keys.
"""

import sys
import os
import json
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import ssl

# Robust SSL context for Windows Python
try:
    import certifi
    SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())
except Exception:
    SSL_CONTEXT = ssl._create_unverified_context()

# Ensure UTF-8 output on Windows console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

USER_AGENT = "AntigravityScientificAgent/2.0 (mailto:scientific-agent@local.host)"

def search_arxiv(query, max_results=5):
    """Search arXiv API."""
    encoded_query = urllib.parse.quote_plus(query)
    url = f"http://export.arxiv.org/api/query?search_query=all:{encoded_query}&start=0&max_results={max_results}&sortBy=relevance&sortOrder=descending"
    
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=12, context=SSL_CONTEXT) as response:
            xml_data = response.read()
    except Exception as e:
        print(f"[WARN] arXiv search failed: {e}", file=sys.stderr)
        return []

    root = ET.fromstring(xml_data)
    ns = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    
    results = []
    for entry in root.findall("atom:entry", ns):
        title = entry.find("atom:title", ns)
        summary = entry.find("atom:summary", ns)
        published = entry.find("atom:published", ns)
        entry_id = entry.find("atom:id", ns)
        
        authors = [a.find("atom:name", ns).text.strip() for a in entry.findall("atom:author", ns) if a.find("atom:name", ns) is not None]
        
        pdf_url = ""
        for link in entry.findall("atom:link", ns):
            if link.attrib.get("title") == "pdf" or link.attrib.get("type") == "application/pdf":
                pdf_url = link.attrib.get("href", "")
                break
        
        if entry_id is not None and not pdf_url and "arxiv.org/abs/" in entry_id.text:
            pdf_url = entry_id.text.replace("/abs/", "/pdf/") + ".pdf"

        results.append({
            "source": "arXiv",
            "title": " ".join(title.text.split()) if title is not None else "Untitled",
            "authors": authors[:5],
            "year": published.text[:4] if published is not None else "N/A",
            "date": published.text[:10] if published is not None else "N/A",
            "url": entry_id.text.strip() if entry_id is not None else "",
            "pdf": pdf_url,
            "summary": " ".join(summary.text.split()) if summary is not None else ""
        })
    return results

def search_openalex(query, max_results=5):
    """Search OpenAlex API (covers Nature, Science, IEEE, PubMed, ACM, etc.)."""
    encoded_query = urllib.parse.quote_plus(query)
    url = f"https://api.openalex.org/works?search={encoded_query}&per-page={max_results}&sort=relevance_score:desc"
    
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=12, context=SSL_CONTEXT) as response:
            data = json.loads(response.read().decode("utf-8"))
    except Exception as e:
        print(f"[WARN] OpenAlex search failed: {e}", file=sys.stderr)
        return []

    results = []
    for item in data.get("results", []):
        title = item.get("title") or "Untitled"
        authors = [a.get("author", {}).get("display_name", "") for a in item.get("authorships", [])]
        year = str(item.get("publication_year") or "N/A")
        doi = item.get("doi") or ""
        citations = item.get("cited_by_count", 0)
        
        oa = item.get("open_access", {})
        pdf_url = oa.get("oa_url") or ""

        # Reconstruct abstract if inverted index exists
        abstract = ""
        inv_index = item.get("abstract_inverted_index")
        if inv_index:
            word_positions = []
            for word, positions in inv_index.items():
                for pos in positions:
                    word_positions.append((pos, word))
            word_positions.sort()
            abstract = " ".join([w for _, w in word_positions])

        results.append({
            "source": "OpenAlex",
            "title": title,
            "authors": [a for a in authors if a][:5],
            "year": year,
            "date": item.get("publication_date", year),
            "url": doi or item.get("id", ""),
            "pdf": pdf_url,
            "citations": citations,
            "summary": abstract[:350] + "..." if len(abstract) > 350 else abstract
        })
    return results

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("--help", "-h", "help"):
        print("Usage: paper-search <query> [--source arxiv|openalex|all] [--limit N]")
        print("Examples:")
        print("  paper-search \"agentic reasoning deep research\"")
        print("  paper-search \"quantum error correction\" --source arxiv --limit 3")
        sys.exit(0)

    args = sys.argv[1:]
    source = "all"
    limit = 5
    query_parts = []

    i = 0
    while i < len(args):
        if args[i] == "--source" and i + 1 < len(args):
            source = args[i + 1].lower()
            i += 2
        elif args[i] == "--limit" and i + 1 < len(args):
            try:
                limit = int(args[i + 1])
            except ValueError:
                limit = 5
            i += 2
        else:
            query_parts.append(args[i])
            i += 1

    query = " ".join(query_parts).strip()
    if not query:
        print("Please specify a valid search query.")
        sys.exit(1)

    print(f"\nSearching academic literature for: \"{query}\" (source: {source.upper()})\n" + "=" * 70)

    all_results = []
    if source in ("arxiv", "all"):
        print("Fetching from arXiv API...")
        all_results.extend(search_arxiv(query, limit))
        
    if source in ("openalex", "all"):
        print("Fetching from OpenAlex API (Global Peer-Reviewed Corpus)...")
        all_results.extend(search_openalex(query, limit))

    if not all_results:
        print("\nNo academic papers found matching the query.")
        return

    print(f"\nFound {len(all_results)} paper(s):\n" + "=" * 70)
    for idx, paper in enumerate(all_results, 1):
        print(f"[{idx}] {paper['title']}")
        author_str = ", ".join(paper["authors"]) if paper["authors"] else "Unknown Authors"
        print(f"    Authors: {author_str} ({paper['year']})")
        print(f"    Source:  {paper['source']} | Identifier/URL: {paper['url']}")
        if paper.get("pdf"):
            print(f"    PDF:     {paper['pdf']}")
        if "citations" in paper:
            print(f"    Citations: {paper['citations']}")
        if paper.get("summary"):
            short_sum = (paper["summary"][:200] + "...") if len(paper["summary"]) > 200 else paper["summary"]
            print(f"    Summary: {short_sum}")
        print("-" * 70)

    print("\nTip: Use these exact titles, DOIs, and URLs for strict citation provenance.")

if __name__ == "__main__":
    main()
