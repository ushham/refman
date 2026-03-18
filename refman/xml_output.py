"""
    A mix of vibe coding and this repo: https://github.com/mrajaeim/BibTeXConverter/blob/main/app.py
"""

import bibtexparser
import xml.etree.ElementTree as ET
from xml.dom import minidom

BIBTEX_TO_WORD_TYPE = {
    "article": "JournalArticle",
    "book": "Book",
    "booklet": "Report",
    "inbook": "BookSection",
    "incollection": "BookSection",
    "inproceedings": "ConferenceProceedings",
    "conference": "ConferenceProceedings",
    "proceedings": "ConferenceProceedings",
    "manual": "Report",
    "mastersthesis": "Report",
    "phdthesis": "Report",
    "thesis": "Report",
    "techreport": "Report",
    "report": "Report",
    "unpublished": "Misc",
    "misc": "Misc",
    "patent": "Patent",
    "online": "InternetSite",
    "electronic": "InternetSite",
    "webpage": "InternetSite",
    "inproceedings": "ConferenceProceedings"
}

BIBFILE = "/Users/ohamilto/Documents/70_citations/refman_data/ref.bib"

def parse_authors(author_str):
    """Parse a BibTeX author string into a list of (first, last) tuples."""
    authors = []
    for author in author_str.split(" and "):
        author = author.strip()
        if "," in author:  # "Last, First" format
            last, first = author.split(",", 1)
            authors.append((first.strip(), last.strip()))
        else:  # "First Last" format
            parts = author.split()
            if len(parts) == 1:
                authors.append(("", parts[0]))
            else:
                authors.append((" ".join(parts[:-1]), parts[-1]))
    return authors

def create_xml():
    # Load .bib file
    with open(BIBFILE) as bibfile:
        bib_database = bibtexparser.load(bibfile)

    # Create XML root
    root = ET.Element("b:Sources", {
        "xmlns:b": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
    })

    for entry in bib_database.entries:
        source = ET.SubElement(root, "b:Source")

        # Required fields
        ET.SubElement(source, "b:Tag").text = entry.get("ID", "Unknown")
        if "ENTRYTYPE" in entry:
            ET.SubElement(source, "b:SourceType").text = BIBTEX_TO_WORD_TYPE[entry["ENTRYTYPE"]]

        # Title
        if "title" in entry:
            ET.SubElement(source, "b:Title").text = entry["title"]

        # Year
        if "year" in entry:
            ET.SubElement(source, "b:Year").text = entry["year"]

        # Journal
        if 'journal' in entry:
            ET.SubElement(source, 'b:JournalName').text = entry['journal']
        
        # Volume
        if 'volume' in entry:
            ET.SubElement(source, 'b:Volume').text = entry['volume']
        
        # Issue/Number
        if 'number' in entry:
            ET.SubElement(source, 'b:Issue').text = entry['number']
        
        # Pages
        if 'pages' in entry:
            ET.SubElement(source, 'b:Pages').text = entry['pages']
        
        # Publisher
        if 'publisher' in entry:
            ET.SubElement(source, 'b:Publisher').text = entry['publisher']

        # Authors
        if "author" in entry:
            authors_elem_par = ET.SubElement(source, "b:Author")
            authors_elem = ET.SubElement(authors_elem_par, "b:Author")
            name_list_elem = ET.SubElement(authors_elem, "b:NameList")

            for first, last in parse_authors(entry["author"]):
                person = ET.SubElement(name_list_elem, "b:Person")
                ET.SubElement(person, "b:First").text = first
                ET.SubElement(person, "b:Last").text = last

    # Write XML file
    xml_str = ET.tostring(root, encoding="utf-8")
    parsed = minidom.parseString(xml_str)
    pretty_xml = parsed.toprettyxml(indent="  ", encoding="utf-8")

    locs = [
        "/Users/ohamilto/Documents/70_citations/word_bibliography.xml",
        "/Users/ohamilto/OneDrive - Statistics New Zealand/Documents/70_citations/word_bibliography.xml"
    ]
    for file in locs:
        with open(file, "wb") as f:
            f.write(pretty_xml)

if __name__ == "__main__":
    create_xml()
