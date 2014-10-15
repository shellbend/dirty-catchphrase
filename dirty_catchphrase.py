#!/usr/bin/env python

import os, sys
import subprocess
from string import Template

from PyPDF2 import PdfFileMerger, PdfFileReader


INKSCAPE = '/Users/ben/Applications/Inkscape.app/Contents/Resources/bin/inkscape'
SVG_FILENAME = 'DirtyCatchphraseCardTemplate.svg'
PHRASE_FILE = 'DirtyCatchphrasePhrases.txt'
PDF_FILE = 'DirtyCatchphraseCards.pdf'


def get_phrases(phrasefile):
    return [p.rstrip('\n') for p in phrasefile]


def get_svg_template_string(svgfile):
    return ''.join(svgfile)


def fill_template(svg_template, words, key_pattern='card_{:d}', n=10):
    keys = [key_pattern.format(k) for k in range(1, n + 1)]
    d = dict(zip(keys, words[:n]))
    return Template(svg_template).safe_substitute(d)


def make_definition(word, definition):
    return '<dt>{}</dt><dd>{}</dd>'.format(word, definition)


if __name__ == '__main__':

    with open(PHRASE_FILE, 'r') as f:
        phrases = get_phrases(f)

    with open(SVG_FILENAME, 'r') as f:
        svg_template = get_svg_template_string(f)

    pdf_files = []
    for idx, pidx in enumerate(xrange(0, len(phrases), 10)):
        out = fill_template(svg_template, phrases[pidx:(pidx + 10)])
        filebase = 'Page_{:02d}'.format(idx + 1)
        svg = filebase + '.svg'
        with open(svg, 'w') as f:
            f.write(out)

        pdf = filebase + '.pdf'
        pdf_files.append(pdf)
        cmd_line = [INKSCAPE, '--without-gui', '--export-pdf=' + pdf, svg]
        rtn = subprocess.check_output(' '.join(cmd_line), shell=True)
        os.remove(svg)

    merger = PdfFileMerger()
    for pdf in pdf_files:
        with open(pdf, 'rb') as f:
            merger.append(PdfFileReader(f))
        os.remove(pdf)

    merger.write(PDF_FILE)
