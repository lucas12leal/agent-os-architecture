# 5. Outputs

What the system produces, and the checks each output passes before it reaches me or anyone else.

## Pages and small apps

Proposal pages, landing pages, dashboards, approval panels, onboarding guides for a client's team, internal tools.

- A page standard skill runs before any HTML: pick an outside reference page, plan the visuals before writing copy, build from a component kit in the right brand (mine, the startup's or the client's), then compare side by side with the reference.
- A delivery review gate runs a UI robot plus a reviewer that did not build the page and uses it as a client would. It repeats until there are zero blockers and zero adjustments.
- Hosting: Vercel for most pages, with an access key in the link instead of a password. Lovable for some sites and dashboards; it commits straight to the site's GitHub repo. Supabase when a page needs a database, login, uploads or webhooks (for example lead capture and post-purchase delivery through Edge Functions).

## Copy

Anything public or client-facing passes a humanizer pass and a brand check ("fiscal"), and gets a second review by Codex before I see it. Ads in health and medicine also go through a claims check against platform policies and Brazilian rules.

## Messages

- **Morning briefing** on WhatsApp: calendar, inbox, priority tasks, what changed in the business.
- **Text for me to send** comes as a ready-to-paste block, already in the clipboard. The system never messages anyone in my name without my yes.

## Minutes and memory

- Calls become structured records in Notion and dated outcome notes in the vault.
- Work sessions become decision notes, learning notes and updated people, company and project pages.
- WhatsApp groups become a daily dated section on each client page.

## Tasks and drafts

- Agents can create and update tasks and comments in ClickUp, create Gmail drafts and create Notion pages and comments, each only where its policy allows. They can't send email, change my calendar, delete or share.
- Every deliverable from an agent arrives with an approval card on Telegram.

## Code

- Codex writes code from a closed spec without committing. Claude reviews the diff and runs the tests before accepting it.
- The developer agent works only in an allowed repo, on `agente/*` branches, and opens draft pull requests. I merge.
- The Agent OS configuration (roles, skills, policies, MCP servers, patches, scripts) lives in a private GitHub repo. Data, logs and keys stay out of it.
