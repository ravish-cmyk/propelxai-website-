# Propelxai website

Static multi-page site for Propelxai (SEO, AEO, website development agency, Akola; serving Akola, Amravati and Nanded).

## How it's built

Pages are written as HTML fragments in `content/` and assembled by a small Python script (standard library only):

```
python3 build/build.py
```

The script writes every page to `<path>/index.html`, plus `sitemap.xml`, `robots.txt`, `llms.txt` and `404.html`. **Commit the generated files**: Vercel serves the folder as-is (framework preset "Other", no build step).

- `content/pages/` core pages (home, services hub, about, contact, FAQ, how we work, free audit, areas hub, blog hub, 404)
- `content/services/` one page per service
- `content/areas/` city hubs and city + service pages
- `content/blog/` blog posts
- `css/styles.css` original homepage styles; `css/pages.css` inner-page styles
- `js/main.js` interactions

Each content file starts with a JSON header (`path`, `title`, `description`, `h1`, optional `faqs`, `takeaways`, `related`, `service` ...). The builder turns those into the title, meta description, canonical, Open Graph, JSON-LD (Organization, WebPage, Service, BlogPosting, BreadcrumbList, FAQPage), breadcrumbs, FAQ and related links.

## Changing the domain

Canonicals, Open Graph URLs, schema and the sitemap all use `SITE_URL` at the top of `build/build.py`. Change it, run the build, commit.

## Pricing

There is no pricing page yet (waiting on the client). Copy says pricing is quoted after a free audit.
