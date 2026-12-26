# Teaching releases

Use the [latest teaching release](https://github.com/yongwhan/competitive-learning/releases/latest) when sharing a fixed edition with a class. The tag identifies the teaching notes, code, and five PDFs in the same snapshot. Use the main branch for the latest corrections.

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
