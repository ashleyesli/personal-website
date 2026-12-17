# Ashley Esli website

A hand-coded, multi-page static website. There's no database and no monthly website fee.

## Folders
- `out/` is the finished website. Upload this folder to your host.
- `build.py` holds all page text and settings. Change it, then run `python3 build.py` to rebuild `out/`.
- `src/` holds the stylesheets (`base.css` and `extra.css`).

## Settings to fill in (top of build.py)
| Setting | What it does |
|---|---|
| `domain` | Your domain, such as `ashleyesli.com`. Adds the sitemap and search tags |
| `email` | Shown on the Book page, the footer and the privacy notice |
| `booking_url` | Your Practice Better booking link. Every "Book" button goes there |
| `instagram` | Your handle, without the @ |
| `newsletter_url` | Your MailerLite (or similar) sign-up link for the free guide |
| `prices` | Initial consultation, programme and follow-up prices |

Claude can make all of these changes for you. Just send the details.

## Putting it live on Cloudflare Pages (free)
This repository is connected to Cloudflare Pages, so every change pushed to `main` goes live by itself.

First-time setup:
1. Create a free account at dash.cloudflare.com.
2. Go to **Workers & Pages**, then **Create**, then the **Pages** tab, then **Connect to Git**.
3. Sign in to GitHub when asked and choose the `ashleyesli/personal-website` repository.
4. Build settings: production branch `main`, framework preset **None**, build command left empty, build output directory `out`. Click **Save and Deploy**.
   Your site is now live at `<project-name>.pages.dev`.
5. In the project, open **Custom domains**, then **Set up a custom domain**, and enter your domain.
   - If the domain is already on Cloudflare, it connects automatically.
   - If it's with another registrar, Cloudflare shows you the record to add, or asks you to switch the domain's nameservers to Cloudflare. HTTPS is added for you.

To update the site later: change `build.py`, run `python3 build.py`, and commit both `build.py` and the `out/` folder.

## Testing changes before they go live
`main` is the live site. Everything else is a test.

1. **On your computer:** run `sh tools/preview.sh` and open http://localhost:8000. It rebuilds the site, checks every link and image, and serves the `out/` folder.
2. **On a private test link:** push any branch other than `main`. Cloudflare Pages builds it as a *preview* at `<branch-name>.<project>.pages.dev` (slashes in the branch name become dashes). You'll find the link in Cloudflare under **Workers & Pages → your project → Deployments**. Previews aren't indexed by Google and don't touch the live site.
3. **Automatic checks:** on every push, GitHub runs `.github/workflows/check-site.yml`. It fails if `out/` wasn't rebuilt after editing `build.py`, or if any link or image is broken.
4. **Going live:** when the preview looks right and the check is green, merge the branch into `main`. Cloudflare publishes it within a minute or two.

## Before launch
- Review the privacy notice and terms (both are marked as drafts).
- Pay the ICO data protection fee.
- Set your prices and connect booking and your newsletter.
