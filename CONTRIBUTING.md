# Teaching material feedback

Open a [teaching material correction](https://github.com/yongwhan/competitive-learning/issues/new?template=teaching-correction.yml) for a broken link, a suspected error, or a teaching note. The form asks where you saw the issue and what you expected.

For a change to the ICPC curriculum or mapped problems, use [ICPC University’s resource feedback channel](https://u.icpc.global/). Include attribution and publication permission before submitting new third-party material. When adding or revising an asset, update the [reuse inventory](RIGHTS.md) with the source, current reuse status, and any separately credited components. Identify which parts fall under the repository’s teaching or code license and record the separate terms for any third-party asset.

## Run the checks

From the repository root, with Python 3.12 and a C++17 compiler available:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
git add path/to/changed-markdown.md
python scripts/check_archive.py
python scripts/check_examples.py
python -m unittest discover -s scripts -p 'test_check_links.py'
```

Stage new Markdown or PDF paths before running the checker, which reads the Git index to find files. Use `CXX=clang++` or `CXX=g++` to choose a compiler on macOS and Linux. From a Visual Studio Developer Command Prompt on Windows, run `python scripts/check_examples.py` to use MSVC. Examples are single-file programs. Build one with `c++ -std=c++17 courses/science-honors-program/fall-2026/session-01/examples/bubble_sort.cpp -o bubble_sort` and give it a count followed by that many integers.

A separate weekly [external link workflow](.github/workflows/external-links.yml) checks HTTP links in Markdown and PDF annotations. To run it locally, use `python scripts/check_links.py --external`. Confirm manual-review results in a signed-out browser before changing a link, since a judge can block automated requests. Record the result and any public fallback in the [external-link review log](EXTERNAL_LINKS.md). Repeated HTTP 404 or 410 responses fail the external check.

Use the [workflow rehearsal checklist](WORKFLOW_VALIDATION.md) when changing the first-session or workshop instructions.

## Where materials belong

- Put course materials under their course, term, and session in [courses](courses/). Keep the session notes, `examples/`, `deck.md`, and any figures together.
- Put camp materials under their camp and activity in [training-camps](training-camps/). Keep practice spanning several collections in [problem-sets](problem-sets/).
- Edit the collection files. The older Markdown paths are indexes, and the older C++ and JSON paths are compatibility copies. Run `python scripts/sync_legacy_files.py` after changing a file with an old copy, then stage both paths. CI verifies these copies and preserves the pre-move public files and Markdown anchors.
- Keep the five existing PDF URLs at the repository root. Keep new source files in their collection.

## Correct and rebuild slide decks

Each collection has a complete editable Markdown manuscript named `deck.md`. Edit the text or the individual SVG diagrams in its `figures/` directory. The slide renderer loads figures only from this directory and requires SVG files. The original authoring files were not in the repository. The five manuscripts are reconstructions of the published slides, with chart descriptions, editable text in place of statement screenshots, and individual figure assets. The old `slides.json` files preserve the archived replacement recipes and legacy downloads.

1. Start each slide with a Markdown `#` heading. Separate slides with `<!-- slide -->` on its own line. Use true lists and tables for structured material.
2. Use Markdown image alt text that conveys the figure's instructional meaning. Add a nearby text explanation when a short description cannot carry all the information. Use editable slide text for the instructor and camp acknowledgments. The two former photo paths serve JPEG previews of their corresponding text slides. Code snippets pulled from a lesson's `examples/` directory use a `<!-- snippet {...} -->` directive. Label code fences with `cpp`, `sh`, `bat`, or `pseudocode`. Use a Markdown table for data that depends on row and column position. Put `<!-- row headers -->` on its own line before a slide’s table when its first column identifies each row.
3. From the repository root, rebuild and verify the tagged PDFs:

   ```sh
   docker build --platform linux/amd64 -t competitive-learning-slides -f scripts/slides.Dockerfile .
   docker run --rm --platform linux/amd64 --network none --user "$(id -u):$(id -g)" \
     -v "$PWD:/repo" competitive-learning-slides scripts/build_slides.py
   docker run --rm --platform linux/amd64 --network none --user "$(id -u):$(id -g)" \
     -v "$PWD:/repo" competitive-learning-slides scripts/check_archive.py --pdfs
   ```

4. Review the rendered pages and the spoken order implied by the PDF tags. Check that every diagram's alt text matches the figure. The verification job compares PDF structure-tree text and figure alternatives with the source on every slide and runs veraPDF's PDF/UA-1 validation. It also checks the pre-rebuild bookmarks and page links. Repeat the [screen-reader review](ACCESSIBILITY.md) on changed slides.
5. Commit the manuscript, any changed figure or example, and the rebuilt PDF at its published path. Record teaching corrections in [the corrections log](CORRECTIONS.md).

The slide image pins the Python base, Python requirements, and dated Debian package archive. Update the archive date deliberately with the image dependencies and rebuild all five decks before committing a toolchain refresh.

The renderer needs no Git history to build the PDFs. The archive checks use the same baseline commits locally and in CI. If you are in a shallow clone, fetch enough history to include the commits listed in [the archive check](scripts/check_archive.py).
