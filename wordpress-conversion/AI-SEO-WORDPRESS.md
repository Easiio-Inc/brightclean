# BrightClean WordPress AI SEO Classroom Site

This package provides a local WordPress version of BrightClean for the Class 4 AI SEO workflow. It does not publish to a production website.

## Start

```bash
cd /home/jianl/class3-san-jose-cleaning-demo/wordpress-conversion
./start-local-wordpress.sh
```

Default URLs:

- Site: `http://127.0.0.1:8091/`
- Dashboard: `http://127.0.0.1:8091/wp-admin/`

WordPress Playground automatically logs the local browser into the disposable classroom admin account. Set another port with `BRIGHTCLEAN_WP_PORT=8092`.

## Included content inventory

The blueprint activates the BrightClean theme and creates these editable WordPress pages:

- `/services/`
- `/deep-cleaning-san-jose/`
- `/move-out-cleaning-san-jose/`
- `/cleaning-tips/`

The homepage remains the designed BrightClean theme homepage. The additional pages provide a real WordPress inventory for page inspection, keyword-to-page mapping, internal-link planning, content briefs, drafting, and QA.

## Suggested Class 4 workflow

1. Inventory the homepage and four WordPress pages.
2. Inspect one target page.
3. Perform source-labeled keyword and SERP-intent research.
4. Choose `CREATE`, `UPDATE`, `MERGE`, or `AVOID`.
5. Build the evidence registry and internal-link plan.
6. Create an approved content brief.
7. Create or update a WordPress **draft**.
8. Run the SEO QA gate.
9. Review manually before any publication decision.

Never treat demo prices, reviews, availability, service statistics, or customer names as verified business claims.

## AI/WordPress integration boundary

WordPress Playground is a local, disposable preview runtime. AI SEO can inspect it through the local browser and can prepare WordPress-ready drafts. For direct MCP-driven WordPress draft creation, install this theme ZIP on a separately configured staging WordPress destination and connect that destination to the SEO Workspace or WordPress MCP. Keep all AI-created content in draft or pending-review status until approved.

Installable theme ZIP:

```text
wordpress-conversion/dist/brightclean-wp-theme.zip
```
