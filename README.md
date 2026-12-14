# Kathiravan — security-conscious portfolio starter

## Run on Windows
1. Extract this ZIP. Open the extracted portfolio folder in VS Code.
2. Open Terminal and run `py -m http.server 8000 --bind 127.0.0.1` (requires Python installed). If `py` is unavailable, try `python` instead.
3. Open http://127.0.0.1:8000/public/ in your browser.
4. For editing, open http://127.0.0.1:8000/editor/. Import `public/data.json`, update skills or add/edit/delete posts, and export `data.json`. Replace `public/data.json` with the exported file and refresh the public page. Edits are held in memory only until export; refreshing the editor loses unsaved changes.
5. For publishing, upload ONLY the `public` folder to a static host that supports HTTPS and the included `_headers` format (e.g. Netlify or Cloudflare Pages). Do not upload the editor folder. Add the resulting HTTPS URL to LinkedIn. Redeploy after updating data.json.

## Files
- public/index.html — portfolio structure
- public/style.css — responsive design
- public/app.js — safe DOM rendering and filtering
- public/validate.js — plain-text validation
- public/data.json — public portfolio content (starter examples; verify before publishing)
- public/_headers — deployment security headers, effective only on hosts that support this format
- editor/ — local-only editing interface

## Security scope
No dependencies, remote scripts, inline scripts, eval, HTML injection sinks, secrets, login or database. Data is displayed as text. CSP restricts resource loading; hosting headers additionally address framing, MIME sniffing and browser permissions. Use HTTPS in production and verify actual response headers; Python's preview server does not apply `_headers`. Keep hosting account protected with MFA and publish only public information. Frontend code is visible by design. No security guarantee or penetration test is implied. Online admin editing requires a separate authenticated backend, server-side authorization and validation. No server or online publication is included.

## References
- https://cheatsheetseries.owasp.org/cheatsheets/Web_Frontend_Security_Cheat_Sheet.html
- https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html

## Version 2 — public portfolio and documents
Visitors do not register or log in. Only you control publishing through your hosting account. The same public HTTPS URL can be shared on LinkedIn and viewed from countries where the chosen host is accessible. It is not a social network.

Add your own reviewed PDFs to `public/documents/` (e.g. `my-cv.pdf`, `network-lab.pdf`). In the local editor, import data.json, add a line such as `CV | My CV | my-cv.pdf`, then export and replace public/data.json. Use the correct type for each document: CV, PDF, Certificate, Write-up, or Project report. Filenames must match exactly, including case. Do not use `|` in document titles when editing. Add the optional real LinkedIn profile URL in the editor. The public website has open and download links for each PDF, a Write-ups filter and a Completed Projects filter. Actual CVs and PDFs were not supplied and are not included. No fake document links are published by default.

Only publish PDFs you intend everyone to see. Remove private addresses, phone numbers if not intended for public use, credentials, confidential screenshots, hidden metadata, and any sensitive lab or employer material. Review PDFs for unsafe embedded content. Do not assume documents are private because a link is absent; anyone with the URL can access public files. The local editor does not upload PDFs or publish updates; copy them manually, then redeploy the public folder. Protect hosting account access with MFA. A hosting account, domain, HTTPS, and worldwide accessibility are not provisioned or guaranteed by this source code. Check the public site, PDF links, and security headers after deploying.

## Version 3 — GitHub publishing
GitHub is the source of truth. Use a dedicated repository and its `main` branch. The public website is read-only for visitors. No visitors' activity is collected or sent to GitHub. Only reviewed content changes that you publish are committed.

### One-time setup
1. Install Git for Windows. Create an empty GitHub repository (no initial README). It can be private if you prefer to keep source history private; the deployed public folder remains public. Open the extracted `kathiravan-portfolio-v3` folder in VS Code. Review the example posts, files and PDFs before the initial commit. Run the following commands in that folder, replacing `YOUR-USERNAME` and the repository name if needed:

```sh
git init -b main
git add .
git commit -m "Initial portfolio"
git remote add origin https://github.com/YOUR-USERNAME/portfolio.git
git push -u origin main
```

If asked, configure your Git author name/email (GitHub offers a no-reply address), and authenticate via Git Credential Manager or SSH. Do not embed credentials in the URL or code.
2. Connect this repository to Cloudflare Pages using Git integration, choose `main` as the production branch, no framework, leave build command empty, and select `public` as the build output directory. Enable automatic production deployments. Only `public/` is served, not the local editor or publisher script. Check response security headers and HTTPS after deployment. Alternative: a Git-connected Netlify project with `public` as the publish directory.
3. Copy the deployed HTTPS URL into LinkedIn. The same URL will serve future deployments. See https://developers.cloudflare.com/pages/configuration/git-integration/github-integration/ and https://docs.github.com/en/get-started/git-basics/about-remote-repositories.

### Each update
Start the local preview as in the instructions above. Use the local editor, import current `public/data.json`, change skills/posts/document list, and export. Copy reviewed PDFs into `public/documents/`. From the repository root run (adjust the download path):

```powershell
py publish.py "$env:USERPROFILE\Downloads\data.json"
```

If you already replaced `public/data.json`, use `py publish.py` instead. Review the displayed file changes and type `PUBLISH`. This stages public files, creates a Git commit when changes exist, then pushes main. The connected host should automatically deploy after a successful push. Check GitHub commits and the host deployment status. If a push fails, the commit may remain locally; resolve the error before retrying. Do not force-push. This workflow assumes you are the sole editor; pull and resolve remote changes before editing locally. The script does not upload or authenticate until you run it in your configured repo. It does not automatically commit individual keystrokes, draft changes, visitor views, or private files. It does not provide an online admin login. Initial setup and deployment have not been performed on your account.
