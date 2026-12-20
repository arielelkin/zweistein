"""Typeset the saved papers once at build time, without a network dependency."""
import base64
from concurrent.futures import ThreadPoolExecutor
import gzip
import subprocess

# The strict reader keeps theorem numbers and formulas literal. Opt into the
# features the notebooks use, without accepting source HTML or raw TeX blocks.
READER = ("markdown_strict-raw_html+pipe_tables+fenced_code_blocks+backtick_code_blocks"
          "+strikeout+autolink_bare_uris+tex_math_dollars+tex_math_single_backslash"
          "+auto_identifiers+gfm_auto_identifiers+intraword_underscores")


def typeset(source):
    args = ["pandoc", "-f", READER, "-t", "html5", "--mathml", "--wrap=none",
            "--no-highlight", "--quiet"]
    page = subprocess.run(args, input=source.encode(), capture_output=True)
    if page.returncode:
        raise ValueError(f"Could not render Markdown: {page.stderr.decode()}")
    return page.stdout.decode()


def render(source):
    return base64.b64encode(gzip.compress(typeset(source).encode(), mtime=0)).decode("ascii")


def render_all(documents):
    # Parse files independently for document-local heading IDs and references.
    with ThreadPoolExecutor(max_workers=4) as pool:
        return dict(zip(documents, pool.map(render, documents.values())))
