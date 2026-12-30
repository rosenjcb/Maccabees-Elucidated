"""The edition's content: the chapters (chapters/chNN.py), the front matter (preface.py) and the back
matter (backmatter.py).

usage: from content import CHAPTERS, NOTICE, PREFACE, SOURCES, GLOSSARY
"""
from backmatter import GLOSSARY, SOURCES  # noqa: F401
from chapters import load
from preface import NOTICE, PREFACE  # noqa: F401

CHAPTERS = load()
