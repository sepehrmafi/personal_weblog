from django.db import migrations


PROFILE = {
    "name_en": "Sepehr Mafi Bordbar",
    "role_en": "Backend Developer",
    "intro_en": (
        "I build web services and APIs with Python, Django, and FastAPI. "
        "On this blog I write about backend design, databases, and running services with Docker."
    ),
    "bio_en": (
        "I'm a backend developer focused on building web services and designing APIs with Python and Django. "
        "I've contributed to projects in cloud computing, content management, online marketplaces, and AI.\n\n"
        "I enjoy tackling problems with a team, exploring new ideas, and working on research and development."
    ),
    "location_en": "Qazvin, Iran",
    "languages_en": "English · Intermediate",
}

CATEGORIES = {
    "api": "API Design",
    "architecture": "Architecture",
    "backend": "Backend",
    "devops": "DevOps",
    "frontend": "Frontend",
}

EXPERIENCE = [
    ("داتین (Dotin)", "Dotin", "2024–present"),
    ("HayTech", "HayTech", "2022–2024"),
    ("فریلنس", "Freelance", "2021–2022"),
]

PROJECTS = [
    ("Eryx", "Eryx", "A service generator for backend and frontend developers."),
    ("EryxHub", "EryxHub", "A cloud computing project that packages software projects with Docker so they can run as products."),
    ("Farapy", "Farapy", "A content management system built with Django."),
    ("Pamisha", "Pamisha", "An online marketplace."),
    ("Marsam", "Marsam", "An online store."),
    ("Khatam", "Khatam", "A conversational AI assistant."),
    ("AIFA", "AIFA", "A marketplace for AI."),
    ("پروژهٔ وام", "Loan Project", "A project in the lending domain."),
    ("وبلاگ و رزومهٔ شخصی", "Personal Blog and Résumé", "A personal site built with React and Django, with an online résumé, blog, and content editor."),
]

EDUCATION = [
    ("کارشناسی علوم کامپیوتر", "Bachelor's Degree in Computer Science", "Islamic Azad University, Qazvin"),
    ("کاردانی مهندسی نرم‌افزار", "Associate Degree in Software Engineering", "Shahid Babaei, Qazvin"),
    ("دیپلم فنی", "Technical Diploma", "Khatam al-Anbiya High School, Qazvin"),
]

POSTS = {
    "choosing-rest-grpc-websocket": (
        "When Should You Choose REST, gRPC, or WebSocket?",
        "Choose an API style by looking at who calls it, how messages flow, and what it costs to operate.",
        """Three questions help when designing an API. Who will call it? How many messages need to go back and forth? What should happen if the connection drops?

## REST for operations on resources

An HTTP API is a straightforward starting point for listing orders and fetching order details. Give resources stable URLs and document how caching, pagination, and errors work. Example responses and error formats matter as much to clients as the endpoints themselves.

## gRPC for a shared contract between services

When internal services are written in different languages, defining methods and messages in a `.proto` file gives them a shared contract. Set a deadline for each call and consider how older and newer versions of a message will coexist. If browsers need to call the service directly, check client support and decide whether an intermediary is needed.

## WebSocket for ongoing two-way messaging

For chat or live updates, WebSocket lets both sides send messages over one open connection. Plan for reconnects, session expiry, and missed messages. Giving messages an ID lets a client report the last message it saw after it reconnects.

One product might use HTTP for order history, gRPC between internal services, and WebSocket for live notifications. Choose the approach for each path based on its own operating needs.

[gRPC core concepts](https://grpc.io/docs/what-is-grpc/core-concepts/) · [MDN WebSocket guide](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)""",
    ),
    "packaging-python-services-with-docker": (
        "Packaging a Python Service with Docker",
        "Build a repeatable process for dependencies, runtime settings, health checks, and graceful shutdown.",
        """A container lets you run the same version of a service in different environments with predictable behavior. For a Python service, this starts with dependencies and extends all the way to shutdown.

## Dependencies and build stages

Choose a Python version and declare dependencies. Copy the dependency file into the build before the application source so a code change can reuse the dependency layer. Exclude local virtual environments, test output, and development settings from the build context. If packages need compilation tools, a multi-stage build can keep the runtime image smaller.

## Runtime settings and persistent data

Supply configuration when the container starts so you can use the same image in each environment. Keep database credentials and service keys out of the image. Store persistent data in a database or a separate volume. Run the service as a non-root user to limit its privileges.

## Health checks and shutdown

Define a lightweight health endpoint and decide when an instance is ready to receive requests. Use a command that passes the stop signal to the main process so in-flight requests can finish within the shutdown window. Before deployment, build the image and test startup, the health response, and shutdown using that same image.

[Docker image build best practices](https://docs.docker.com/build/building/best-practices/)""",
    ),
    "django-from-model-to-api": (
        "From Data Model to API with Django",
        "Turn a simple data model into a clear API and keep drafts out of public responses.",
        """Every public API starts with a decision about which data to expose. In a blog, answer that question before choosing a response format or serialization library.

## Start with the actual behavior

A post can be a draft, be published, or be scheduled. The article list and the detail page should share the same definition of published. A common QuerySet keeps that rule in one place.

```python
def published(self):
    return self.filter(
        status="published",
        published_at__lte=timezone.now(),
    )
```

## Keep the response contract small

The title, summary, category, and date are usually enough for a post listing. Return the full text when someone opens the article. Keeping responses aligned with what each page uses also helps keep public fields stable as the model changes.

## Test the contract

Test the listing and also request a draft by its direct URL. A draft can be absent from the listing and still be reachable through a detail endpoint that forgot to apply the publication rule.""",
    ),
    "better-react-component-boundaries": (
        "Building Maintainable React Components",
        "A few signs that a component should be split, and how to decide where its state belongs.",
        """As a page grows, splitting it into smaller files is only part of the work. Give each component a clear responsibility so future changes have an obvious place to go.

## Use responsibilities to draw boundaries

A post card can render the title, summary, and date. Data fetching and category selection belong to the archive page. That makes the same card reusable on the homepage and in the archive.

## Keep state close to where it is used

If a value only controls whether a menu is open, the menu can own it. If a filter should survive browser navigation or be shareable with a link, store it in the URL.

## Design the page states

Design for loading, success, empty results, and errors. In each case, give the reader enough feedback to understand what happened.""",
    ),
    "designing-small-software-systems": (
        "Designing a Small Software System",
        "Start with the problem and the data model, then look for boundaries the system can grow around.",
        """Start your first system diagram by writing down who uses the system, what they do, and what a successful result looks like.

## Complete one path end to end

In a blog, one path starts with writing and publishing and ends with someone reading the article on a public page. Implementing both sides helps surface requirements such as editing titles, keeping URLs stable, and grouping articles by category.

## Record each part's responsibility

The interface renders content and handles user interactions. The server decides which posts are public. The database enforces rules such as unique slugs. Writing these responsibilities down makes future changes easier to reason about.

## Plan for maintenance from day one

Document the steps to back up and restore the data. Try a test restore into a separate database to check that the backup works when you need it.""",
    ),
}


def seed_english(apps, schema_editor):
    database = schema_editor.connection.alias
    categories = apps.get_model("newsroom", "Category").objects.using(database)
    posts = apps.get_model("newsroom", "Post").objects.using(database)
    profiles = apps.get_model("newsroom", "Profile").objects.using(database)
    entries = apps.get_model("newsroom", "ResumeEntry").objects.using(database).filter(profile_id=1)

    profiles.filter(pk=1, name_en="").update(**PROFILE)
    for slug, name in CATEGORIES.items():
        categories.filter(slug=slug, name_en="").update(name_en=name)
    for slug, (title, excerpt, body) in POSTS.items():
        posts.filter(slug=slug, title_en="", excerpt_en="", body_en="").update(
            title_en=title, excerpt_en=excerpt, body_en=body,
        )
    for original, organization, period in EXPERIENCE:
        entries.filter(kind="experience", organization=original, title_en="").update(
            title_en="Backend Developer", organization_en=organization, period_en=period,
        )
    for original, title, description in PROJECTS:
        entries.filter(kind="projects", title=original, title_en="").update(
            title_en=title, description_en=description,
        )
    for original, title, organization in EDUCATION:
        entries.filter(kind="education", title=original, title_en="").update(
            title_en=title, organization_en=organization,
        )


class Migration(migrations.Migration):
    dependencies = [("newsroom", "0005_english_translations")]
    operations = [migrations.RunPython(seed_english, migrations.RunPython.noop)]
