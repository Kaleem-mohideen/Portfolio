# Django Portfolio

A single-page developer portfolio built with Django. Every section of the site is
stored in the database and edited through the Django admin, so content can be
added, changed, reordered or hidden without touching code.

> **Sample data notice.** All names, companies, schools, certificates, links, email
> addresses, phone numbers and testimonials shown by this project are dummy
> placeholders. Anything that looks like real data is not real. Every external link
> points to an internal placeholder page at `/dummy/<name>/` until you replace it
> in the admin.

## What the site contains

| Section | App | Editable in admin |
|---|---|---|
| Site settings, navigation, accent colour, section switches | `apps.core` | Site settings, Navigation items |
| Hero, about, social links, counters | `apps.profiles` | Profile, Social links, Statistics |
| What I offer | `apps.services` | Services |
| Work history with achievements | `apps.experience` | Experience (+ inline achievements) |
| Projects with detail pages and filters | `apps.projects` | Projects (+ highlights, gallery) |
| Skills and technology tags | `apps.skills` | Skill categories, Skills, Technologies |
| Education and certificates | `apps.education` | Education, Certificates |
| Testimonials | `apps.testimonials` | Testimonials |
| Articles | `apps.blog` | Posts |
| Contact form and inbox | `apps.contact` | Contact messages (read-only inbox) |

Highlights: light/dark theme, accent colour chosen from the admin, animated data
pipeline in the hero, typing roles, animated counters and skill bars, category
filter for projects, collapsible experience timeline, testimonial slider, AJAX
contact form with honeypot and rate limit, sitemap, and custom 404/500 pages.

## Project layout

```
portfolio_project/
├── manage.py
├── requirements.txt
├── config/                 # settings (base / development / production), urls, wsgi, asgi
├── templates/              # base.html, 404.html, 500.html
└── apps/
    ├── core/               # shared models, home view, context processor, seed command
    ├── profiles/           # hero + about
    ├── services/
    ├── experience/
    ├── projects/
    ├── skills/
    ├── education/
    ├── testimonials/
    ├── blog/
    └── contact/
```

Each app keeps its own models, admin, selectors (read queries), views, URLs,
templates (`templates/<app>/partials/`) and static files
(`static/<app>/css` and `static/<app>/js`).

## Requirements

- Python 3.10 or newer
- pip

## Run it locally

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create the database tables
python manage.py migrate

# 4. Load the sample (placeholder) content
python manage.py seed_portfolio

# 5. Create an admin user
python manage.py createsuperuser

# 6. Start the development server
python manage.py runserver
```

Open <http://127.0.0.1:8000/> for the site and <http://127.0.0.1:8000/admin/> for the admin.

To start with an empty site instead, skip step 4 and add content in the admin.
To reset the sample content later run `python manage.py seed_portfolio --flush`
(this deletes existing section content first).

## Editing your content

1. Sign in at `/admin/`.
2. **Profile**: set your name, headline, rotating roles, summary, about text, email, phone, photo and resume link.
3. **Social links**: replace the placeholder URLs with your own profiles.
4. **Experience, Projects, Skills, Education, Certificates, Services, Testimonials, Posts**: add, edit or delete entries. Use the `order` column to arrange items.
5. **Site settings**: change the title, tagline, default theme, accent hue (0–360), and show or hide the services, testimonials and writing sections.
6. **Navigation items**: rename, reorder or hide menu entries (anchors such as `#projects`).
7. **Contact messages**: read what visitors sent; mark messages read or unread.

Uploaded images (profile photo, project covers, gallery, post covers) are stored in `media/`.

## Running the tests

```bash
python manage.py test
```

## Deployment notes

- Set `DJANGO_SETTINGS_MODULE=config.settings.production`.
- Provide `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS` and `DJANGO_CSRF_TRUSTED_ORIGINS` as environment variables (see `.env.example`).
- Run `python manage.py collectstatic --noinput`; static files are served by WhiteNoise.
- Serve with `gunicorn config.wsgi:application` behind a reverse proxy that terminates HTTPS.
- Serve `media/` from your web server or object storage (Django only serves it when `DEBUG=True`).
- For production, switch `DATABASES` in `config/settings/base.py` to PostgreSQL or another server database.

## Configuration options

| Setting | Purpose | Default |
|---|---|---|
| `CONTACT_COOLDOWN_SECONDS` | Minimum wait between two contact submissions from one visitor | `10` |
| `BLOG_PAGE_SIZE` | Articles per page on the blog index | `6` |
| `DJANGO_DEBUG` | Debug mode (development settings default to on) | `False` in production |
