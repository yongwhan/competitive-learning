# Screen-reader review of the teaching decks

The published decks are tagged PDFs. The editable Markdown and figures are linked from each collection, and the [workshop notes](training-camps/mexico-2026/dynamic-programming/notes.md) include build commands for the palindrome examples.

## Results

The screen-reader audit covered the edition before the two archived photos were replaced with selectable text. Tested with Orca 46.1, Firefox 162.0.1, and PDF.js 6.5.438 on Ubuntu. A page-by-page pass through the viewer’s accessibility tree found all 147 slide headings in page order and all 14 image descriptions. The export checker independently compared the tag order with the source on every slide. It also confirmed the original page numbers, named destinations, and outbound links.

| Deck | Slides | Representative pages reviewed |
| --- | ---: | --- |
| [SHP Session 1](Fall%202026%20SHP_%20Introduction%20to%20Algorithms_%20Session%201.pdf) | 52 | Page 3, portrait and list. Pages 25–26, bubble-sort graphics. Page 28, C++ listing. |
| [SHP Session 2](Fall%202026%20SHP_%20Introduction%20to%20Algorithms_%20Session%202.pdf) | 20 | Page 13, graph input, BFS order, and DFS order. |
| [SHP Session 3](Fall%202026%20SHP_%20Introduction%20to%20Algorithms_%20Session%203.pdf) | 25 | Page 12, queens sample and its result. Page 16, candidate-checking code. |
| [DP workshop](TCMX_2026___DP___Div_C.pdf) | 34 | Pages 7 and 15, recursion and tree diagrams. Pages 27 and 31, palindrome code. Page 29, palindrome table. |
| [Contest 4 editorial](Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf) | 16 | Page 2, ratings and techniques table. Page 13, pseudocode. Page 16, group photograph. |

Four cover headings wrapped across lines and lost a word boundary when read by the viewer. The rebuilt covers fit their complete titles on one line. The palindrome grid now uses a tagged table, and both it and the contest map expose row and column headers. Code fences with an explicit language now export with a PDF Code tag. The palindrome and interleaving slides give the transitions in prose, and the queens sample spells out its reserved squares. The two bubble-sort alternatives now give the full starting and final sequences and describe the swaps.

These results cover the tested viewer and screen-reader combination. The page-by-page pass covered the exposed structure. Keyboard page jumps exercised all five decks. The Orca speech log was sampled to check what is announced during navigation and reading.

In the current edition, SHP Session 1 page 3 introduces the instructor in text and Contest 4 page 16 thanks participants and instructors in text. The current PDF structure checks cover 147 slides and 12 instructional figures.

## Current-edition spot check · December 26, 2026

The review used the published PDFs with PDF.js 6.5.438 and Orca 46.1 on Ubuntu. Firefox 162.0.1 exposed the SHP Session 1 page 3 heading and the instructor’s name. In Chrome for Testing 161.0.8219.4, page 3 and Contest 4 page 16 exposed the instructor and closing text. The Orca speech log confirmed the closing acknowledgment and the sentence that follows it during keyboard reading.

The Chrome accessibility tree exposed the sampled titles as text with unnamed heading nodes. In Firefox, the sampled instructor heading had an accessible name. Prefer the tested Firefox setup when using heading navigation. These are targeted checks of the pages changed since the broader review. The automated check continues to compare reading order and figure alternatives across all 147 slides.

## How to repeat the review

Use Firefox with PDF.js and Orca in browse mode. Install the English speech voice or inspect Orca’s speech log. Start with the published PDF, then repeat the same steps with the rebuilt file.

1. Use the viewer’s **Page** control to jump to the first, middle, and last slides. Open **Manage pages**, choose **Views**, and use **Document outline** to jump to a named slide. Try a direct page link from the collection and confirm the page number.
2. In the document, press **H** and **Shift+H** to move between slide headings. Arrow through a representative slide and check that its heading comes before its explanation, example, or next slide.
3. Use **T** to find a table. Move between cells with Orca’s table navigation commands and check that the announced row and column identify the value. In code, use the Down Arrow for line order and the Left and Right Arrow keys to inspect individual symbols. Punctuation verbosity changes what the speech engine says.
4. Use **G** to navigate to a graphic, or arrow through it in reading order. Compare its announcement with the SVG, the caption, and the nearby prose.

When reporting a problem, include the PDF filename, page, viewer and screen-reader versions, command, and the text spoken. The [build and check instructions](CONTRIBUTING.md#correct-and-rebuild-slide-decks) cover page destinations, structure order, and PDF/UA. The screen-reader review checks how the viewer presents the exported structure.
