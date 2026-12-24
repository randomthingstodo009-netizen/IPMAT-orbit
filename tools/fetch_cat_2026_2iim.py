#!/usr/bin/env python3
"""Fetch and normalize 2IIM's CAT 2026 section pages for the Orbit importer.

This downloads the 9 public section pages plus referenced exhibit images into
`.arena/cat-pyq-2026` by default, preserving source URLs in each HTML fragment.
The resulting JSON uses the same input schema as import_cat_slot_archive.cjs.
Every key is a secondary-source candidate: the Orbit importer keeps all 2026
items unscored until independently reconciled.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

BASE = 'https://online.2iim.com/CAT-question-paper/'
SECTIONS = [('VARC', 'VARC'), ('DILR', 'DILR'), ('QA', 'Quant')]
EXPECTED = {'VARC': 24, 'DILR': 22, 'QA': 22}
HEADERS = {'User-Agent': 'Mozilla/5.0 (compatible; OrbitCATArchive/1.0)'}


def clean_html(elem, base_url, year, slot, section, image_dir):
    if not elem:
        return ''
    soup = BeautifulSoup(str(elem), 'html.parser')
    for node in soup.find_all(['script', 'style', 'iframe', 'object', 'embed']):
        node.decompose()
    for img in soup.find_all('img'):
        raw = img.get('data-remote-src') or img.get('src')
        if not raw:
            continue
        image_url = urljoin(base_url, raw)
        if urlparse(image_url).scheme != 'https':
            raise ValueError(f'Non-HTTPS exhibit URL: {image_url}')
        name = Path(urlparse(image_url).path).name
        if not name:
            raise ValueError(f'Exhibit URL has no filename: {image_url}')
        prefix_section = 'Quant' if section == 'QA' else section
        local_name = f'{year}_S{slot}_{prefix_section}_{name}'
        local_path = image_dir / local_name
        if not local_path.exists():
            response = requests.get(image_url, headers=HEADERS, timeout=30)
            response.raise_for_status()
            if not response.content:
                raise ValueError(f'Empty exhibit download: {image_url}')
            local_path.write_bytes(response.content)
        img['src'] = image_url
        img['data-remote-src'] = image_url
        img['alt'] = img.get('alt') or f'CAT {year} Slot {slot} {section} exhibit'
    return ''.join(str(child) for child in (soup.body.children if soup.body else soup.children)).strip()


def parse_question(li, passage_html, year, slot, section, base_url, q_no, image_dir):
    header = li.find(['h4', 'h5', 'h3'])
    choice_list = li.find('ol', class_=lambda value: value and 'choice' in ' '.join(value if isinstance(value, list) else [value]))
    choices = []
    if choice_list:
        for index, node in enumerate(choice_list.find_all('li', recursive=False)):
            text = node.get_text(' ', strip=True)
            choices.append({'key': chr(65 + index), 'text': text,
                            'html': clean_html(node, base_url, year, slot, section, image_dir)})
    answer = ''
    tooltip = li.find(class_='tooltiptext')
    if tooltip:
        answer = tooltip.get_text(' ', strip=True)
    if not answer:
        answer_node = li.find(class_='Sans') or li.find(
            lambda node: node.name in ('p', 'span') and '006400' in node.get('style', ''))
        if answer_node:
            answer = answer_node.get_text(' ', strip=True)
    if not answer:
        match = re.search(r'(?:Correct\s+Answer|Answer)\s*:?\s*([^\n<]+)', str(li), re.I)
        if match:
            answer = BeautifulSoup(match.group(1), 'html.parser').get_text(' ', strip=True)
    letter_match = re.search(r'Choice\s*([A-D])', answer, re.I)
    correct_letter = letter_match.group(1).upper() if letter_match else None
    if not correct_letter and choices:
        for choice in choices:
            if choice['text'].strip().casefold() == answer.strip().casefold():
                correct_letter = choice['key']
                break

    clone = BeautifulSoup(str(li), 'html.parser')
    for node in clone.find_all(['h3', 'h4', 'h5', 'hr', 'button']):
        node.decompose()
    for node in clone.select('.choice, .tooltiptext, .btn-group, .Sans'):
        node.decompose()
    question_html = clean_html(clone, base_url, year, slot, section, image_dir)
    subpage = ''
    for link in li.find_all('a', href=True):
        if any(word in link.get_text(' ', strip=True).lower() for word in ('solution', 'explanation')):
            subpage = urljoin(base_url, link['href'])
            break
    return {
        'id': f'cat_{year}_s{slot}_{section.lower()}_q{q_no}',
        'year': year, 'slot': slot, 'section': section, 'qNo': q_no,
        'header': header.get_text(' ', strip=True) if header else f'CAT {year} Slot {slot} {section}',
        'type': 'MCQ' if choices else 'TITA',
        'passageHtml': clean_html(BeautifulSoup(passage_html, 'html.parser'), base_url, year, slot, section, image_dir),
        'hasPassage': bool(passage_html.strip()),
        'questionHtml': question_html,
        'questionText': BeautifulSoup(question_html, 'html.parser').get_text(' ', strip=True),
        'choices': choices,
        'answerRaw': answer,
        'correctLetter': correct_letter,
        'subpageUrl': subpage,
        'videoUrl': '',
        'explanationHtml': '',
    }


def parse_page(html, year, slot, section, url, image_dir):
    soup = BeautifulSoup(html, 'html.parser')
    question_lists = soup.find_all('ol', class_=lambda value: value and 'ques' in ' '.join(value if isinstance(value, list) else [value]))
    if not question_lists:
        raise ValueError(f'No question list found on {url}')
    parsed = []
    if len(question_lists) == 1:
        active_passage = ''
        for child in question_lists[0].children:
            if getattr(child, 'name', None) == 'p':
                text = child.get_text(' ', strip=True)
                if len(text) > 30 or child.find('img'):
                    active_passage = clean_html(child, url, year, slot, section, image_dir)
            elif getattr(child, 'name', None) == 'li':
                parsed.append(parse_question(child, active_passage, year, slot, section, url, len(parsed) + 1, image_dir))
    else:
        for question_list in question_lists:
            preceding = []
            node = question_list.previous_sibling
            while node:
                if getattr(node, 'name', None):
                    if node.name in ('h2', 'header'):
                        break
                    if node.name == 'ol' and 'ques' in ' '.join(node.get('class', [])):
                        break
                    preceding.insert(0, node)
                node = node.previous_sibling
            passage_html = ''.join(clean_html(node, url, year, slot, section, image_dir) for node in preceding)
            for li in question_list.find_all('li', recursive=False):
                parsed.append(parse_question(li, passage_html, year, slot, section, url, len(parsed) + 1, image_dir))
    return parsed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset', default='.arena/cat-pyq-source/feature-main/data/cat_pyqs.json')
    parser.add_argument('--out', default='.arena/cat-pyq-2026/data/cat_pyqs.json')
    parser.add_argument('--images', default='.arena/cat-pyq-source/feature-main/images')
    parser.add_argument('--raw', default='.arena/cat-pyq-2026/raw_html')
    args = parser.parse_args()
    dataset, output = Path(args.dataset), Path(args.out)
    image_dir, raw_dir = Path(args.images), Path(args.raw)
    for folder in (output.parent, image_dir, raw_dir):
        folder.mkdir(parents=True, exist_ok=True)
    if not dataset.exists():
        raise SystemExit(f'Existing 2018–2025 source dataset not found: {dataset}')
    old = json.loads(dataset.read_text(encoding='utf-8'))
    if not isinstance(old, list):
        raise SystemExit('Expected the existing source dataset to be a JSON array.')
    added = []
    report = []
    for slot in (1, 2, 3):
        for section, source_section in SECTIONS:
            slug = f'CAT-2026-Question-Paper-Slot-{slot}-{source_section}'
            url = urljoin(BASE, slug + '/')
            cache = raw_dir / f'2026_S{slot}_{source_section}.html'
            if cache.exists() and cache.stat().st_size > 10000:
                html = cache.read_text(encoding='utf-8')
            else:
                response = requests.get(url, headers=HEADERS, timeout=45)
                response.raise_for_status()
                response.encoding = 'utf-8'
                html = response.text
                cache.write_text(html, encoding='utf-8')
            rows = parse_page(html, 2026, slot, section, url, image_dir)
            expected = EXPECTED[section]
            if len(rows) != expected:
                raise SystemExit(f'{url}: expected {expected} questions, parsed {len(rows)}; refusing partial output')
            if [row['qNo'] for row in rows] != list(range(1, expected + 1)):
                raise SystemExit(f'{url}: question numbering is not contiguous')
            added.extend(rows)
            report.append({'slot': slot, 'section': section, 'questions': len(rows),
                           'withCandidateKey': sum(bool(q['correctLetter'] or q['answerRaw']) for q in rows),
                           'source': url})
    merged = [q for q in old if not (q.get('year') == 2026)] + added
    output.write_text(json.dumps(merged, ensure_ascii=False), encoding='utf-8')
    print(json.dumps({'output': str(output), 'newRecords': len(added), 'slots': report,
                      'images': sum(1 for _ in image_dir.iterdir()),
                      'notice': '2IIM secondary transcription. Candidate keys remain unverified; Orbit importer will keep all 2026 items unscored.'}, indent=2))

if __name__ == '__main__':
    main()
