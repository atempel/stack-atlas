# Privacy

**Summary:** Stack Atlas runs entirely in your browser. Your answers never leave your device, there is no account and no server, and the site uses no cookies, analytics or tracking of any kind.

*[Português](PRIVACY.pt-BR.md)*

## What happens to your answers

- **They stay in your browser.** Your maps are saved in your browser's `localStorage` as a library, under the key `stack-atlas:maps:v1`, so you can close the page and continue later. (Older versions used `stack-atlas:v1`; that map is moved into the library and the old key is removed.) Your language choice is saved under `stack-atlas:lang`, and whether the "My maps" screen was open under `stack-atlas:screen`. This storage lives on your device, and only this page, in this browser, can read it.
- **Export and import are local.** **Export** creates a Markdown, JSON or `.zip` file in your browser and saves it to your device, and **Import** reads a file you choose, also on your device. Nothing is uploaded; moving a map to another browser or computer is up to you.
- **They are not sent anywhere.** The project has no backend, database or API. There is no code that sends data out.
- **The page itself blocks sending.** `index.html` declares a Content Security Policy with `connect-src 'none'` and `form-action 'none'`. In practice, the browser blocks any attempt by the page to send data over the network, even if someone changes the code by mistake.
- **Nothing from third parties.** The fonts (Playfair Display and Rubik) and the visualization library (d3) are served by the site itself, from the `vendor/` folder. Opening the page makes no requests to Google Fonts, CDNs or any other service.

## Deleting your data

- In **My maps**, use **Delete** on a map to remove it from the browser. On a map, **Clear this map** erases its answers.
- Or clear the site's data in your browser settings. A private window also works: everything is gone when you close it.

## Copying the summary and data

**Copy summary** and **Copy data (JSON)** only put the content on your clipboard. What you do with it is up to you.

## No integration with the tools

The questionnaire **does not connect** to any tool in the catalog (Figma, Jira, GitHub, Claude, etc.). It asks for no login, reads none of your accounts and accesses none of your files. Integration and MCP (Model Context Protocol) information is informational only: it comes from public research and is used to draw the map.

## Hosting

The site is hosted on **GitHub Pages**. Like any web server, GitHub may log technical access data (such as IP addresses) for security and operations. That is GitHub's responsibility and follows the [GitHub General Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). This project has no access to those logs. If you prefer, download the repository and open `index.html` on your computer, offline.

## Trademarks

Tool names belong to their owners and appear only to identify them. The project is not affiliated with any of them, and the icons are generic, by tool type.

## Changes

Any change to this policy is recorded in the repository history. Questions: open an issue.
