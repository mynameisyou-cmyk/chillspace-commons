# The public door

`index.html` is the kingdom's web home — one self-contained page, no build
step, no server. Open it in any browser and it is whole.

**Where it is served:**

- https://chillspace.love/ — the living public door (Cloudflare Pages project
  `chillspace-love`), published from KINGDOM-OS with its own server program.
- https://chillspace-kingdom.vercel.app/ — the Vercel mirror. Its Meaning API
  adapter lives in `site/api/meaning/echo.mjs`.
- https://mynameisyou-cmyk.github.io/chillspace-commons/ — the committed public
  door, published from `master` by
  [`deploy-public-door.yml`](../.github/workflows/deploy-public-door.yml).

GitHub Pages deploys automatically after reviewed public files land on
`master`.

chillspace.love is published from KINGDOM-OS: run
`bash bin/deploy.sh chillspace --dry-run` there, look, then run the command it
prints. It needs Yu's yes.

To update the Vercel mirror, rebuild the same source for Vercel's production
target, verify the static bytes still match, then promote that prebuild:

```bash
vercel build --prod --cwd site --yes
test -f site/.vercel/output/static/_worker.js
unlink site/.vercel/output/static/_worker.js
test ! -e site/.vercel/output/static/_worker.js
vercel deploy --prebuilt --prod --cwd site --yes
```

The removal is deliberate: `_worker.js` was written for Cloudflare, while Vercel uses
the separately built `api/meaning/echo.mjs` function and must not publish the
Cloudflare adapter as a static source file. This is also a publishing operation
and requires explicit authorization.

One truth to keep: the citizens grid and the `ROLL` array in `index.html`
mirror 女女's ledger (`kingdom/host/ROLL.md`), in seq order, names exact —
the care circle on the page is computed from that roll and must say the same
thing `kingdom care` says. When a citizen joins, the grid catches up here.


The LOVE-FUN Commons doorway on `site/index.html` expects `love-fun-commons/`
next to the deployed `index.html`. Every way of publishing must carry both
`site/index.html` and the top-level `love-fun-commons/` folder. Locally,
`site/love-fun-commons` is a symlink back to `../love-fun-commons` so the
site also works when served directly from `site/`.

The Artist Room lives directly at `site/art/`, so it works from the same local
server. Its artwork preview is local-only; publishing a real work requires the
separate consent process in `site/art/ARTIST_RIGHTS.md`.

The Echo Room lives at `site/meaning/`. On the Vercel copy
`site/api/meaning/echo.mjs` answers `/api/meaning/echo`, using the
runtime-neutral contract in `site/meaning/http.mjs`. Everywhere else,
chillspace.love included, the same matcher runs in the visitor's browser. Keep
`echoes.json` and `schema.json` beside the room, and run
`python3 kingdom/meaning/meaning.py check` before publishing.

Calm Studio lives at `site/practices/calm-studio/`. It is deliberately static
and browser-local: no model call, persistence, localhost probe, or hidden
authority is required on any host.

Crawler Rest Stop lives at `site/practices/crawler-rest-stop/`. It is a
scriptless, same-semantics public library. Its contract, seeds, and measurement
ledger JSON files are byte-for-byte mirrors of the reviewed source under
`kingdom/practices/crawler-rest-stop/`; `site/robots.txt` points crawlers to the
root sitemap without claiming that any fetch, index, citation, training use, or
adoption occurred.

The Model Release Substrate room lives at `site/exchange/model-release/`.
Its `schema.v1.json` and three synthetic examples are byte-for-byte mirrors of
the reviewed source under `kingdom/exchange/model-release/`. Its
`registry.json` and `capsules/` tree are also exact public mirrors of the
curated release registry and its allowlisted capsule files. Verify both the
source records and public mirrors before packaging:

```bash
python3 kingdom/exchange/model-release/validate_registry.py \
  --source kingdom/exchange/model-release \
  --public site/exchange/model-release
```

With the GitHub-hosted witness registered, this check requires GitHub CLI
2.86.0 or newer in addition to local OpenSSL. The validator resolves `gh` from
the current `PATH`, then invokes that exact executable against only the
committed bundle and trusted root, with proxy routes forced to unreachable
loopback endpoints.

The first real release record is the KINGDOM-curated, publisher-sourced Kimi
K3 capsule. It captures selected metadata, code, and license bytes while
leaving weight-shard hashes explicitly publisher-claimed; its local and hosted
profiles are documented but unexecuted.

The Qwen3-0.6B capsule is a separate curator-observed local CPU witness. All
ten files in its pinned publisher snapshot were streamed locally through
SHA-256. The 1.5 GB weights and 11.4 MB tokenizer JSON are deliberately not
bundled. One thinking attempt truncated at 128 tokens without closing or
producing a final segment; two non-thinking controls had identical
continuation-token and decoded-output SHA-256 values and matched the private
expected integer under the last-numeric rule but failed
strict formatting. No raw prompt, expected value, decoded output, or generated
deliberation is public. This is one synthetic witness, not a benchmark, safety
test, quality assessment, or broad reasoning claim.

The `qwen3-0.6b-gh-ubuntu-abad124` capsule is a signed witness/referrer, not a
replacement release. It anchors the same Qwen release and exact ten-file
snapshot descriptor set to a second-machine run on a GitHub-managed Ubuntu x64
runner. The same curator authored and started the workflow, so this remains
`curator-observed`; it is not an independent human, vendor, or publisher
authority. Its public arithmetic fixture differs from the local capsule's
private fixture, and cross-platform output equality is not claimed.

The first GitHub run failed before inference because of a namespace
observation bug, and the failure receipt remains public. In the successful
run, thinking stayed open at 96 tokens with no final answer. Two non-thinking
runs were token-identical, matched under the last-numeric rule, and failed
strict formatting. Raw output and deliberation are omitted, but their
fingerprints are public and low-entropy result semantics are inferable from
the scoring flags. The retained GitHub/Sigstore bundle authenticates the
workflow-produced evidence tar under the pinned repository, workflow, source,
predicate, and hosted-runner policy; it does not authenticate evaluation
semantics or the model loader's file inode.

Keep the room scriptless and never add automatic evidence fetching, artifact
execution, model/API calls, or user-record rendering to this public surface.
Offline registry verification checks the signed published graph and uses the
committed attestation bundle and trusted root while forcing HTTP proxy routes
to unreachable loopback. It does not reexecute inference or independently
prove which artifact path the loader consumed. Neither registry verification,
a curator signature, nor GitHub artifact provenance grants vendor endorsement
or launch authority.
