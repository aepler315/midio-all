# The Midio archive

The default checkout runs Midio Best. Three tags open the source at each project's last `main` commit captured on December 8, 2026.

| Stage | Source commits | Branches | Original main |
| --- | ---: | ---: | --- |
| [Midio-5](https://github.com/aepler315/midio-all/tree/stage/midio-5) | 1,543 | 267 | [`9ee777f`](https://github.com/aepler315/Midio-5/commit/9ee777fd56cd0a5f7ca34c53b285055e0521b95d) |
| [Midio Pixel](https://github.com/aepler315/midio-all/tree/stage/midio-pixel) | 778 | 8 | [`53078f2`](https://github.com/aepler315/midio-pixel/commit/53078f2e65b04c056324574f4ae5dfdbe3896d0e) |
| [Midio Best](https://github.com/aepler315/midio-all/tree/stage/midio-best) | 26 | 11 | [`cb2775f`](https://github.com/aepler315/midio-best/commit/cb2775fb4122571a0f9c5d19c9c5d96efc7bf26c) |

## Follow a line of development

Midio Pixel's import names `Midio-5@e53db1e` as its baseline. The archive adds that commit as the import's second parent. Midio Best's initial snapshot has the same Git tree as `Midio-5@a5be706` on the original `midio-best` branch. The archive joins those two commits directly. The archive's final merge brings the three main tips together and keeps Midio Best as the working app. [Pixel import](https://github.com/aepler315/midio-pixel/commit/337ba5cf5ad7b6cd01f154c0f9548e6433b2d299) · [Best snapshot](https://github.com/aepler315/midio-best/commit/3adab646002d5660b79360f47ab9f1c9bcfddd06) · [How the Best scenes were chosen](../../MIDIO_BEST.md)

From a full clone, these commands show the main releases, the work that led to Pixel, and the source branches.

```sh
git tag --list 'stage/*'
git log --graph --oneline --decorate stage/midio-pixel
git branch -r --list 'origin/midio-5/*'
```

Branches use `<stage>/<original-name>`. The original alpha tag is `midio-5/alpha`. Pull-request heads that would otherwise be unreachable have branches under `reviews/<stage>/<number>`. The [ref index](refs.tsv) records all 286 source branches, the source tag, and all 659 published pull-request heads. The [commit index](commits.tsv) maps each original SHA to its archive SHA. Changed trees and parents give commits new IDs, and upstream signatures can be inspected at their original SHAs.

## Restore an original version

The archive retains file paths, permissions, commit authors, dates and messages. Its compact historical checkouts store selected large or generated files as small text pointers containing the original Git blob ID and byte count. The [asset index](external.tsv) lists the affected blobs and example paths. Earlier scenes or visual tests that use a pointer need the original assets.

| Files represented by pointers | Unique blobs |
| --- | ---: |
| Alternate terrain bundles | 247 |
| Generated view previews | 1,278 |
| Review media | 301 |
| Transfer fragments | 2 |
| Visual test reference images | 24 |

Run the helper from the archive's `main` checkout. It fetches the exact upstream commit and creates a separate, complete checkout in a new or empty directory. The private Midio-5 source requires GitHub access. This download can exceed the archive size.

```sh
python archive/midio/restore.py stage/midio-pixel ../pixel-original
python archive/midio/restore.py origin/midio-5/render-versions ../version-picker
```

A full original commit SHA also works. To restore offline, point `--source` at a local Git repository that contains the corresponding original commit.

```sh
python archive/midio/restore.py stage/midio-5 ../five-original --source ../Midio-5
```

In the archived Polygon preview integration, the OAuth client secret comes from `GROK_AUTH_CLIENT_SECRET`. Restoring an original tree reproduces its original configuration. GitHub Actions is disabled on this archive to keep historical workflows from deploying the original site's custom domain.
