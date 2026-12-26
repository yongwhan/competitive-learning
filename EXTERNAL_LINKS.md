# External-link review

The [external link workflow](.github/workflows/external-links.yml) flags HTTP 403 for manual review. Check flagged pages in a fresh browser profile with no saved session. Record the redirect or page you actually reached and verify any fallback while signed out. Update the [workflow review records](scripts/external-link-reviews.json) with the reviewed URL, UTC date, exact automated probe message, and learner route. Reports list new, changed, or more than 90-day-old results under NEEDS REVIEW. A repeated missing result still fails the run.

## December 26, 2026

Chromium 161.0.8219.4 and Firefox 162.0.1 used fresh browser contexts with no cookies. Chromium was also checked in a visible browser window.

| Link | Signed-out result | Route for learners |
| --- | --- | --- |
| [SHP Codeforces group](https://codeforces.com/group/lfDmo9iEr5) | The visible Chromium session and Firefox followed an HTTP 302 redirect to the sign-in URL, which returned a browser challenge with HTTP 403. The group content was unavailable in both sessions. | Use the original link for class access. If the group is unavailable, open the [signed-out Session 1 practice route](problem-sets/README.md#signed-out-session-1-practice). Chromium loaded all three CSES problem statements with HTTP 200. |
| [Legacy cppreference `std::numeric_limits` URL](https://en.cppreference.com/w/cpp/types/numeric_limits) | Chromium followed an HTTP 301 redirect and displayed the public article at the current URL with HTTP 200. | The [Session 1 notes](courses/science-honors-program/fall-2026/session-01/README.md#integer-and-floating-point-limits--slides-3845) link directly to [the current cppreference article](https://en.cppreference.com/cpp/types/numeric_limits) and explain the range functions in the lesson. |

The scheduled workflow continues to probe the original URLs. Its response can differ from a browser’s result.
