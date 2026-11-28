# Premium — technology edition (integration package, not production)

The poster keeps the source layout, controls and Premium questions/limits. The poster and login/management shell have a restrained technology palette. All 14 original space backgrounds and their historical assets have been replaced by 14 new WebP designs with catalog and thumbnails; general Taasiyeda logo retained. New local landing page excludes unrelated SpaceTech links. Do not replace the existing Premium home page with this staging index. Presentation and standalone research content remain unchanged by design.

## Prompt: required integration step
The existing Premium generator is the source of truth. Its source was inspected via GitHub (`premium web/promptpremium.html`, blob e9609b46cb6f0033ba9abd0677ceb02e5a4c595b). Direct file transfer from GitHub into this environment was blocked, so this ZIP does NOT contain a fully patched copy of that file. It contains a guarded adaptation script that edits the existing Premium source in place. The source SpaceTech generator was removed from the active package; `prompt.html` is a staging navigation page, not the generator.

From the target checkout, run the following command, adjusting the script path to the extracted ZIP location:

```
python scripts/adapt-premium-prompt.py "premium web/promptpremium.html"
```

Do not overwrite the original target generator with `prompt.html`. Keep the target `back-to-top.js` dependency. Point production navigation to `promptpremium.html`. The script validates anchors before writing. It preserves existing three-step flow, detailed questions and copy/save mechanisms, sets six matching field limits, app 3 × 9:16, web 2 × 16:9, digital system 3 × 16:9 and physical/smart 3 × 1:1. Physical/smart is a shared generator choice because the poster has the same geometry for both. Verify in browser before deployment. Source anchor counts verified via GitHub; full patch was not executed against the original local file.

## Safety / remaining integration
Server and dashboard login calls are intentionally blocked pending verified Premium configuration. Source migrations, edge function, bridge and source tests are references only; do not execute in production. Update target navigation and service worker (not supplied in transfer ZIP); never overwrite target homepage or unrelated modules. Check Premium program IDs, RPC, Storage and RLS. No changes to source or target repository or database. New-year data migration is not required. Browser validation was attempted, but Chromium blocked the local HTTP address (ERR_BLOCKED_BY_ADMINISTRATOR). Validate Hebrew/Arabic, PDF, maximal text, all five product choices, authentication and persistence in target environment.
