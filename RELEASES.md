# Teaching releases

Use the [latest teaching release](https://github.com/yongwhan/competitive-learning/releases/latest) when sharing a fixed edition with a class. The tag identifies the teaching notes, code, and five PDFs in the same snapshot. Use the main branch for the latest corrections.

## Version 1.3.0

- All twelve Contest 4 skills have local exercises. The SHP complete-search and graph exercises now include cases for integer overflow and reversed edge endpoints.
- The four dynamic programming workshop references run through the learner checker in CI. The workshop includes a printable handout and a facilitator guide.
- The queens and tree-diameter lessons use original inputs. WeasyPrint 70.0 rebuilds all five tagged PDFs, and the [reuse guide](RIGHTS.md) links the published judge terms.

## Version 1.2.0

The [v1.2.0 edition](https://github.com/yongwhan/competitive-learning/releases/tag/v1.2.0) introduced the offline checker, the complete-search-to-DP bridge, runnable workshop references, and Contest 4 upsolving hints. It added MSVC and Python 3.13 verification and pinned the Debian renderer packages.

## Version 1.1.0

- SHP and Training Camp México now have editable, tagged slide decks, text companions, self-study exercises, and answer keys.
- The Contest 4 index links the original judge problems and the relevant editorial pages.
- The teaching notes and examples include the [technical corrections](CORRECTIONS.md). The SHP DFS handles deep graphs without changing the traversal order.
- The [reuse guide](RIGHTS.md) lists permissions and sources for each asset. The [accessibility review](ACCESSIBILITY.md) describes what was checked and how to repeat it.

## Publishing a teaching release

1. Check out the intended commit from main. Confirm its teaching-material verification run passed.
2. Review the tag diff for teaching corrections, new practice, and changes in reuse. Add any remaining notes to the release description.
3. Create a new GitHub release targeting that commit. Its source ZIP already contains the PDFs at their published paths.
4. Open the release and verify its tag, commit, and links. Keep earlier tags available so instructors can still identify the edition they taught from.
