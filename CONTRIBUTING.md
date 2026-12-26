# Teaching material feedback

Open a [GitHub issue](https://github.com/yongwhan/competitive-learning/issues/new) for a broken link, a suspected error, or a teaching note. Name the course or workshop, give the slide or page number if applicable, and describe the correction or where students got stuck.

For a change to the ICPC curriculum or mapped problems, use [ICPC University’s resource feedback channel](https://u.icpc.global/). Include attribution and publication permission before submitting new third-party material. See [reuse permissions and credits](RIGHTS.md).

## Run the checks

From the repository root, with Python 3.12 and a C++17 compiler available:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
git add path/to/changed-markdown.md
python scripts/check_links.py
python scripts/check_examples.py
python -m unittest discover -s scripts -p 'test_*.py'
```

Stage new Markdown or PDF paths before running the checker, which reads the Git index to find files. Use `CXX=clang++` or `CXX=g++` to choose a compiler. Examples are single-file programs. Build one with `c++ -std=c++17 courses/science-honors-program/fall-2026/session-01/examples/bubble_sort.cpp -o bubble_sort` and give it a count followed by that many integers.

A separate weekly [external link workflow](.github/workflows/external-links.yml) checks HTTP links in Markdown and PDF annotations. To run it locally, use `python scripts/check_links.py --external`. Confirm manual-review results in a browser before changing a link, since a judge can block automated requests. Repeated HTTP 404 or 410 responses fail the external check.

## Where materials belong

- Put course materials under their course, term, and session in [courses](courses/). Keep the session notes, `examples/`, and `slides.json` together.
- Put camp materials under their camp and activity in [training-camps](training-camps/). Keep practice spanning several collections in [problem-sets](problem-sets/).
- Edit the collection files. The older Markdown paths are indexes, and the older C++ and JSON paths are compatibility copies. Run `python scripts/sync_legacy_files.py` after changing a file with an old copy, then stage both paths. CI verifies these copies and preserves the pre-move public files and Markdown anchors.
- Keep the five existing PDF URLs at the repository root. Keep new source files in their collection.

## Correct and rebuild slide decks

The original authoring files for the archived decks were not published in this repository. Each session or camp activity has a `slides.json` manifest with the editable replacements for its corrected pages. [Published PDFs are the baseline](https://github.com/yongwhan/competitive-learning/tree/f8cb56bc258a587640076c062b550e5005bc562d). They supply the other pages and the original pagination. A full Git clone includes that baseline. For a shallow clone, fetch it with `git fetch origin f8cb56bc258a587640076c062b550e5005bc562d`.

1. Edit `slides.json` in the deck's collection directory. When the slide uses a block from its local `examples/` directory, edit that example and rerun its tests. To correct another archived page, add its one-based page number and a title plus blocks of text or code to that deck's manifest. The [DP workshop manifest](training-camps/mexico-2026/dynamic-programming/slides.json) shows how to insert snippets from the tested tree-diameter example. Use a code block's optional `font_size` to fit a longer snippet without changing the page count.
2. Run `python -m pip install -r scripts/requirements-slides.txt`, then `python scripts/build_slides.py`. The script regenerates the PDFs at their existing paths.
3. Render and review the changed pages. With Poppler installed, for example:

   ```sh
   pdftoppm -f 28 -l 28 -png -r 110 \
     'Fall 2026 SHP_ Introduction to Algorithms_ Session 1.pdf' /tmp/shp-page
   ```

4. Update the text companion as needed, then record the correction in [the corrections log](CORRECTIONS.md). Commit the PDF together with the replacement source, any updated example, and any refreshed compatibility copies.

If an author supplies the editable original slides, record their location and export command here before changing the source workflow.
