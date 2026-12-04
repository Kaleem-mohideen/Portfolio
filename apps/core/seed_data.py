"""
Sample content used by ``python manage.py seed_portfolio``.

Everything here is placeholder data: names, companies, schools, links and
contact details are invented. Replace it from the admin panel.
"""
from datetime import date

SITE_SETTINGS = {
    "site_title": "Your Name | Python Developer Portfolio",
    "tagline": "Python developer building dependable backends, automation and dashboards.",
    "meta_description": "Sample portfolio of a Python developer: Django applications, "
    "automation pipelines, data dashboards and AI integrations.",
    "footer_text": "Built with Django. Every name, link and detail on this site is sample data.",
}

NAV_ITEMS = [
    ("About", "#about"),
    ("Services", "#services"),
    ("Experience", "#experience"),
    ("Projects", "#projects"),
    ("Skills", "#skills"),
    ("Education", "#education"),
    ("Writing", "#writing"),
    ("Contact", "#contact"),
]

PROFILE = {
    "display_name": "Your Name",
    "headline": "Python Developer",
    "rotating_roles": "\n".join(
        [
            "Django and Flask backends",
            "Automation that removes manual work",
            "Dashboards that explain the data",
            "Web scraping and data extraction",
            "LLM and RAG integrations",
        ]
    ),
    "summary": "I turn messy processes into dependable Python systems: web platforms, "
    "document pipelines, scrapers and dashboards that teams use every day.",
    "about": (
        "I am a Python developer with several years of experience across product teams, "
        "consulting engagements and freelance work. My focus is backend engineering with "
        "Django and Flask, data processing with Pandas, and automation that replaces "
        "repetitive manual work.\n\n"
        "Recent work includes workflow platforms with document validation, PDF comparison "
        "tools that remap annotations between versions, analytics dashboards and "
        "generative-AI features for an education product.\n\n"
        "I like projects where the requirements are fuzzy and the data is untidy. I "
        "usually start by mapping the process end to end, then ship a small working "
        "slice and improve it with feedback."
    ),
    "location": "City, Country",
    "email": "xxxx@example.com",
    "phone": "+00 XXXXX XXXXX",
    "availability": "freelance",
    "availability_note": "Sample status. Replies within two working days.",
    "resume_link": "/dummy/resume/",
}

SOCIAL_LINKS = [
    ("linkedin", "LinkedIn", "/dummy/linkedin/"),
    ("github", "GitHub", "/dummy/github/"),
    ("email", "Email", "/dummy/email/"),
    ("website", "Website", "/dummy/website/"),
]

STATS = [
    ("Years of experience", 5, "+"),
    ("Projects delivered", 13, "+"),
    ("Organisations served", 7, ""),
    ("Technologies used", 35, "+"),
]

SERVICES = [
    {
        "title": "Backend development",
        "icon": "⌘",
        "description": "Django, Flask and FastAPI services with clean models, REST APIs "
        "and an admin your team can actually use.",
        "features": "Django admin customisation\nREST APIs with DRF\nBackground jobs with Celery\nPostgreSQL schemas and migrations",
    },
    {
        "title": "Automation & workflows",
        "icon": "⟳",
        "description": "Scripts and scheduled jobs that handle the repetitive parts of "
        "your operations and tell you when something looks wrong.",
        "features": "Scheduled pipelines\nFeed monitoring and alerts\nReport and invoice generation\nEnvironment consistency checks",
    },
    {
        "title": "Document processing",
        "icon": "▤",
        "description": "Extract, compare and rebuild documents automatically, from "
        "scanned pages to versioned PDFs.",
        "features": "OCR with OpenCV and Tesseract\nPDF extraction and annotation\nFuzzy text matching\nBulk processing pipelines",
    },
    {
        "title": "Data & dashboards",
        "icon": "◔",
        "description": "Turn raw files and database tables into dashboards that answer "
        "real questions.",
        "features": "Pandas data preparation\nPlotly dashboards\nSQLAlchemy data layers\nScheduled data refreshes",
    },
    {
        "title": "Scraping & extraction",
        "icon": "⇩",
        "description": "Reliable collection of structured data from websites and "
        "semi-structured files.",
        "features": "Requests and Beautiful Soup\nBrowser-driven scraping\nCleaning and validation\nExports to CSV, JSON or a database",
    },
    {
        "title": "AI integration",
        "icon": "✦",
        "description": "Practical use of language models inside real products, with "
        "evaluation rather than guesswork.",
        "features": "LLM API integration\nRetrieval-augmented generation\nVector search and embeddings\nOutput review and validation",
    },
]

TECHNOLOGIES = [
    "Python", "Django", "Flask", "FastAPI", "Django REST Framework", "Celery", "PostgreSQL",
    "SQLite", "SQLAlchemy", "Pandas", "NumPy", "Plotly", "Scikit-Learn", "Hugging Face",
    "LangChain", "Vector DB", "OpenAI API", "Claude API", "OCR", "OpenCV", "Tesseract",
    "PyMuPDF", "ReportLab", "Beautiful Soup", "Selenium", "wxPython", "Snowflake", "Azure",
    "SSMS", "Gunicorn", "Nginx", "Supervisor", "Git", "Linux", "JavaScript", "Bootstrap",
    "HTML", "CSS", "Jupyter", "Regex", "Cron",
]

SKILL_CATEGORIES = [
    {
        "name": "Backend",
        "icon": "⌘",
        "description": "Services, APIs and background processing.",
        "skills": [
            ("Python 3", 95, 6, True),
            ("Django", 92, 5, True),
            ("Django REST Framework", 86, 4, False),
            ("Flask", 85, 4, True),
            ("FastAPI", 74, 2, False),
            ("Celery", 78, 2, False),
        ],
    },
    {
        "name": "Data & databases",
        "icon": "◔",
        "description": "Preparing, storing and querying data.",
        "skills": [
            ("Pandas", 90, 5, True),
            ("NumPy", 80, 4, False),
            ("PostgreSQL", 80, 3, False),
            ("SQL", 86, 5, False),
            ("SQLAlchemy", 82, 3, False),
            ("SQLite", 85, 5, False),
        ],
    },
    {
        "name": "AI & machine learning",
        "icon": "✦",
        "description": "Language models, retrieval and classic ML.",
        "skills": [
            ("LLM APIs", 82, 2, True),
            ("RAG and LangChain", 75, 2, False),
            ("Vector databases", 70, 1, False),
            ("Scikit-Learn", 76, 4, False),
            ("Hugging Face", 66, 2, False),
            ("OCR (OpenCV, Tesseract)", 84, 4, False),
        ],
    },
    {
        "name": "Automation & scraping",
        "icon": "⟳",
        "description": "Getting data in, processing it and reporting.",
        "skills": [
            ("Web scraping", 92, 5, True),
            ("PDF extraction", 88, 2, False),
            ("ReportLab documents", 85, 5, False),
            ("Scheduling and cron jobs", 80, 4, False),
            ("Regular expressions", 85, 5, False),
        ],
    },
    {
        "name": "Tooling & delivery",
        "icon": "⚙",
        "description": "Getting software shipped and keeping it running.",
        "skills": [
            ("Git", 88, 6, False),
            ("Linux and shell scripting", 80, 4, False),
            ("Gunicorn and Nginx", 76, 2, False),
            ("CI/CD", 70, 2, False),
            ("HTML, CSS and JavaScript", 78, 5, False),
            ("Bootstrap", 80, 4, False),
            ("React", 55, 1, False),
            ("Figma", 60, 2, False),
        ],
    },
]

# Companies and clients are fictional placeholders.
EXPERIENCES = [
    {
        "company": "Freelance Marketplace",
        "role": "Django Developer / Web Scraper / AI Automation Specialist",
        "employment_type": "freelance",
        "location": "Remote",
        "client": "",
        "start_date": date(2025, 7, 1),
        "end_date": None,
        "summary": "Independent engagements for small businesses and agencies.",
        "technologies": ["Django", "Flask", "SQLAlchemy", "ReportLab", "Beautiful Soup", "Pandas"],
        "achievements": [
            "Built custom e-commerce platforms and automated data extraction tools for several clients.",
            "Delivered PDF extraction, invoice processing and report generation systems with Python and ReportLab.",
            "Designed interactive dashboards and automated workflows using Django, Flask and SQLAlchemy.",
            "Provided data training services focused on validating model output and tuning data pipelines.",
        ],
    },
    {
        "company": "Company E Events Ltd",
        "role": "Full Stack Python Developer (Django)",
        "employment_type": "contract",
        "location": "Remote",
        "client": "",
        "start_date": date(2025, 10, 1),
        "end_date": date(2026, 3, 31),
        "summary": "Contract role building an internal accreditation platform.",
        "technologies": ["Django", "PostgreSQL", "JavaScript", "Bootstrap", "Celery", "Gunicorn", "Nginx", "Supervisor"],
        "achievements": [
            "Built an end-to-end supplier accreditation platform with Django, PostgreSQL, JavaScript and Bootstrap.",
            "Implemented configurable workflows covering document expiry, validation and status evaluation.",
            "Extended the Django admin with advanced exports and workflow monitoring.",
            "Deployed and maintained production infrastructure with Gunicorn, Nginx, Supervisor, Celery and PostgreSQL.",
        ],
    },
    {
        "company": "Company D Sports Federation",
        "role": "Python Backend Developer (Automation)",
        "employment_type": "contract",
        "location": "Remote",
        "client": "Sample International Organisation",
        "start_date": date(2025, 7, 1),
        "end_date": date(2025, 9, 30),
        "summary": "Short engagement focused on document version control.",
        "technologies": ["Python", "PyMuPDF", "Regex"],
        "achievements": [
            "Developed a PDF version-control and annotation automation system using Python and PyMuPDF.",
            "Built a comparison engine that detects new, modified and unchanged PDF content.",
            "Implemented contextual fuzzy text matching to remap annotations onto updated documents.",
            "Created bulk-processing pipelines that cut repetitive manual review effort by close to ten times.",
        ],
    },
    {
        "company": "Company C Innovation Lab",
        "role": "Senior Software Developer (Python)",
        "employment_type": "full_time",
        "location": "City, Country",
        "client": "",
        "start_date": date(2024, 9, 1),
        "end_date": date(2025, 7, 31),
        "summary": "Product engineering for a generative-AI education platform.",
        "technologies": ["Python", "Django", "LangChain", "Claude API", "OpenAI API", "Vector DB"],
        "achievements": [
            "Developed an AI-driven education platform that integrates LLM workflows for student interaction.",
            "Implemented multilingual support and knowledge management features using generative AI.",
            "Reviewed, validated and ranked model outputs as a data trainer, documenting the engineering rationale.",
        ],
    },
    {
        "company": "Company B AI Studio",
        "role": "Software Developer (Python)",
        "employment_type": "full_time",
        "location": "Remote",
        "client": "Sample Engineering Consultancy",
        "start_date": date(2023, 7, 1),
        "end_date": date(2024, 3, 31),
        "summary": "Analytics work delivered for an engineering consultancy client.",
        "technologies": ["Python", "Plotly", "SQLAlchemy", "Pandas", "Azure", "SSMS"],
        "achievements": [
            "Built interactive dashboards with Plotly and SQLAlchemy for near real-time analytics.",
            "Managed large data deployments to Azure environments through SSMS and automated scripts.",
        ],
    },
    {
        "company": "Company A Technology Services",
        "role": "Programmer Analyst",
        "employment_type": "full_time",
        "location": "City, Country",
        "client": "Sample Retail Client",
        "start_date": date(2021, 8, 1),
        "end_date": date(2022, 10, 31),
        "summary": "Retail data operations and deployment support.",
        "technologies": ["Python", "Snowflake", "Git", "Pandas"],
        "achievements": [
            "Maintained Python monitoring scripts for inbound and outbound Snowflake data feeds with automated alerts.",
            "Detected version mismatches across Dev, QA and Prod by comparing file checksums.",
            "Supported retail deployments with Python automation scripts.",
        ],
    },
    {
        "company": "Company Z Diagnostics",
        "role": "Python Developer",
        "employment_type": "full_time",
        "location": "City, Country",
        "client": "",
        "start_date": date(2020, 2, 1),
        "end_date": date(2021, 4, 30),
        "summary": "First professional role: internal tools for a diagnostics business.",
        "technologies": ["Python", "Pandas", "OpenCV", "Tesseract", "wxPython", "SQLite", "ReportLab"],
        "achievements": [
            "Optimised Pandas data pipelines for Excel, CSV and JSON sources.",
            "Implemented OCR-based text extraction with OpenCV and Tesseract to digitise documents.",
            "Built a desktop data-entry application with wxPython and SQLite.",
            "Automated reports, invoices and barcodes with ReportLab.",
        ],
    },
]

PROJECTS = [
    {
        "title": "Supplier Accreditation Platform",
        "category": "web",
        "status": "delivered",
        "icon": "▦",
        "summary": "Workflow platform that tracks supplier documents, expiry dates and approval status.",
        "description": "Suppliers submit documents, reviewers validate them and the platform "
        "evaluates each supplier's overall status automatically.\n\n"
        "The Django admin was customised with exports and monitoring views so the operations "
        "team could run the process without developer help.",
        "technologies": ["Django", "PostgreSQL", "JavaScript", "Bootstrap", "Celery", "Gunicorn", "Nginx"],
        "highlights": [
            "Configurable validation and expiry rules",
            "Custom admin exports and workflow monitoring",
            "Production deployment with Gunicorn, Nginx and Supervisor",
        ],
        "featured": True,
        "completed_on": date(2026, 3, 1),
    },
    {
        "title": "PDF Version Control & Annotation Automation",
        "category": "automation",
        "status": "delivered",
        "icon": "⇄",
        "summary": "Compares document versions and carries annotations over to the new revision.",
        "description": "Reviewers annotate long PDFs, then a new revision arrives and the notes "
        "have to be re-applied by hand. This tool reads both versions, classifies every block "
        "as new, modified or unchanged, and remaps annotations using contextual fuzzy matching.\n\n"
        "Batch mode processes whole folders overnight.",
        "technologies": ["Python", "PyMuPDF", "Regex"],
        "highlights": [
            "Detects new, modified and unchanged content",
            "Fuzzy text matching keeps annotations on the right passage",
            "Bulk pipelines reduced manual review effort by close to ten times",
        ],
        "featured": True,
        "completed_on": date(2025, 9, 1),
    },
    {
        "title": "Generative-AI Learning Platform",
        "category": "ai_ml",
        "status": "live",
        "icon": "✦",
        "summary": "Education platform with multilingual LLM-powered interaction for learners and teachers.",
        "description": "A platform for students, educators and corporate trainers that uses "
        "large language models for tutoring, content generation and knowledge management.\n\n"
        "Multilingual support lets the same material be used in several languages.",
        "technologies": ["Python", "Django", "LangChain", "Claude API", "OpenAI API", "Vector DB"],
        "highlights": [
            "LLM workflows for student interaction",
            "Multilingual interface and content",
            "Knowledge management built on retrieval",
        ],
        "featured": True,
        "completed_on": date(2025, 7, 1),
    },
    {
        "title": "Real-time Analytics Dashboards",
        "category": "data",
        "status": "delivered",
        "icon": "◔",
        "summary": "Interactive Plotly dashboards backed by SQLAlchemy for an engineering client.",
        "description": "Dashboards summarise project and operational data and refresh on a "
        "schedule. Pandas handles preparation, SQLAlchemy keeps the data layer tidy and Plotly "
        "provides the interactive charts.\n\n"
        "Large data sets were deployed to Azure-hosted databases through automated scripts.",
        "technologies": ["Python", "Plotly", "SQLAlchemy", "Pandas", "Azure", "SSMS"],
        "highlights": [
            "Interactive charts with drill-down",
            "Automated deployment to Azure environments",
        ],
        "featured": False,
        "completed_on": date(2024, 3, 1),
    },
    {
        "title": "Data Feed Monitor & Environment Checker",
        "category": "automation",
        "status": "delivered",
        "icon": "◉",
        "summary": "Watches Snowflake data feeds and flags file differences between environments.",
        "description": "Scripts check inbound and outbound feeds on a schedule and alert the "
        "data operations team when a feed is late or malformed.\n\n"
        "A second tool compares file checksums across Dev, QA and Prod to catch version "
        "mismatches before a release.",
        "technologies": ["Python", "Snowflake", "Pandas", "Git"],
        "highlights": [
            "Automated alerts for late or malformed feeds",
            "Checksum comparison across three environments",
        ],
        "featured": False,
        "completed_on": date(2022, 10, 1),
    },
    {
        "title": "Medical Report & Invoice Generator",
        "category": "automation",
        "status": "delivered",
        "icon": "▤",
        "summary": "Generates branded PDF reports, invoices and barcodes from database records.",
        "description": "Replaced a manual copy-and-paste process with PDF generation using "
        "ReportLab. Each document includes calculated totals and a scannable barcode.",
        "technologies": ["Python", "ReportLab", "SQLite", "Pandas"],
        "highlights": ["Reports, invoices and barcodes from one data source", "Consistent layout every time"],
        "featured": False,
        "completed_on": date(2021, 2, 1),
    },
    {
        "title": "OCR Document Digitisation Toolkit",
        "category": "ai_ml",
        "status": "delivered",
        "icon": "⌕",
        "summary": "Turns scanned forms into structured data using OpenCV and Tesseract.",
        "description": "Pre-processing steps such as deskewing and thresholding improve "
        "recognition accuracy before Tesseract extracts the text. The output is cleaned and "
        "stored in a database ready for search.",
        "technologies": ["Python", "OpenCV", "Tesseract", "OCR", "Pandas"],
        "highlights": ["Image clean-up before recognition", "Structured output ready for search"],
        "featured": False,
        "completed_on": date(2020, 12, 1),
    },
    {
        "title": "Patient Registration Desktop App",
        "category": "other",
        "status": "delivered",
        "icon": "▣",
        "summary": "wxPython desktop application for fast data entry and retrieval.",
        "description": "A desktop form-based tool backed by SQLite. Operators register "
        "records, search quickly and print documents without a network connection.",
        "technologies": ["Python", "wxPython", "SQLite"],
        "highlights": ["Works offline", "Keyboard-friendly data entry"],
        "featured": False,
        "completed_on": date(2020, 9, 1),
    },
    {
        "title": "Dry Fruits & Spices Online Store",
        "category": "web",
        "status": "archived",
        "icon": "❖",
        "summary": "Django e-commerce site for nuts, dry fruits, seeds and gift boxes.",
        "description": "A catalogue, cart and order-management system built with Django and "
        "SQLite. The storefront focuses on an uncluttered buying flow.\n\n"
        "Orders are managed from the admin and exported for fulfilment.",
        "technologies": ["Python", "Django", "SQLite", "HTML", "CSS", "JavaScript"],
        "highlights": ["Simple catalogue and checkout", "Order management in the admin"],
        "featured": False,
        "completed_on": date(2022, 5, 1),
    },
    {
        "title": "Handwritten Letter and Digit Recognition",
        "category": "ai_ml",
        "status": "learning",
        "icon": "✎",
        "summary": "SVM classifier that tells letters from digits, then refines the answer.",
        "description": "The model first decides whether a handwritten character is a letter or "
        "a digit. Digits are then labelled odd or even and letters as vowel or consonant.",
        "technologies": ["Python", "Scikit-Learn", "NumPy", "Pandas", "Jupyter"],
        "highlights": ["Two-stage classification", "Trained and evaluated in notebooks"],
        "featured": False,
        "completed_on": date(2019, 10, 1),
    },
    {
        "title": "Naive Bayes Text Classifier",
        "category": "ai_ml",
        "status": "learning",
        "icon": "☰",
        "summary": "Document categoriser using word features with stop-word and rare-term filtering.",
        "description": "Builds a refined vocabulary by removing stop words and low-frequency "
        "terms, then applies a probabilistic model to predict a document's category.",
        "technologies": ["Python", "Scikit-Learn", "NumPy", "Pandas", "Jupyter"],
        "highlights": ["Vocabulary pruning", "Probabilistic category prediction"],
        "featured": False,
        "completed_on": date(2019, 8, 1),
    },
    {
        "title": "Gradient Descent Regression Study",
        "category": "ai_ml",
        "status": "learning",
        "icon": "∇",
        "summary": "From-scratch gradient descent that fits coefficients by minimising a cost function.",
        "description": "Implements the optimiser by hand to understand how learning rate "
        "choices affect convergence. The notebook compares runs and plots the cost curve.",
        "technologies": ["Python", "NumPy", "Scikit-Learn", "Jupyter"],
        "highlights": ["Learning-rate experiments", "Cost curve visualisation"],
        "featured": False,
        "completed_on": date(2019, 6, 1),
    },
    {
        "title": "Web Scraping & Data Extraction Toolkit",
        "category": "scraping",
        "status": "delivered",
        "icon": "⇩",
        "summary": "Reusable scrapers with cleaning, validation and export steps.",
        "description": "A set of scrapers built on Requests, Beautiful Soup and browser "
        "automation for pages that need JavaScript. Every run validates the data and writes "
        "CSV, JSON or database output.",
        "technologies": ["Python", "Beautiful Soup", "Selenium", "Pandas", "Regex"],
        "highlights": ["Handles static and JavaScript-rendered pages", "Built-in validation and retries"],
        "featured": False,
        "completed_on": date(2024, 6, 1),
    },
]

EDUCATION = [
    {
        "institution": "XXXX Institute of Science and Technology",
        "qualification": "B.Tech",
        "field_of_study": "Computer Science and Engineering",
        "start_year": 2016,
        "end_year": 2020,
        "grade": "X.X CGPA",
        "description": "Core computer science with electives in machine learning.",
    },
    {
        "institution": "XXXX Junior College",
        "qualification": "Higher Secondary",
        "field_of_study": "Mathematics, Physics and Chemistry",
        "start_year": 2014,
        "end_year": 2016,
        "grade": "XX.X%",
        "description": "",
    },
    {
        "institution": "XXXX School",
        "qualification": "Secondary School Certificate",
        "field_of_study": "",
        "start_year": 2013,
        "end_year": 2014,
        "grade": "X.X GPA",
        "description": "",
    },
]

CERTIFICATES = [
    ("Python Developer Internship", "Learning Platform A", date(2020, 2, 1)),
    ("Introduction to Python", "Learning Platform B", date(2020, 1, 1)),
    ("Data Structures and Algorithms in Python", "Learning Platform B", date(2020, 6, 1)),
    ("Machine Learning Course", "Learning Platform C", date(2019, 11, 1)),
    ("Introduction to Programming in C", "Learning Platform C", date(2017, 9, 1)),
    ("Certified Python Developer", "Learning Platform D", date(2020, 11, 1)),
]

TESTIMONIALS = [
    {
        "author_name": "Sample Client One",
        "author_role": "Operations Manager",
        "company": "Example Company",
        "quote": "The process that used to take our team a full day now finishes "
        "overnight. Clear communication and tidy, readable code.",
        "rating": 5,
    },
    {
        "author_name": "Sample Client Two",
        "author_role": "Product Lead",
        "company": "Sample Studio",
        "quote": "Turned a vague idea into a working dashboard within two weeks and "
        "adjusted quickly when our requirements changed.",
        "rating": 5,
    },
    {
        "author_name": "Sample Colleague",
        "author_role": "Engineering Manager",
        "company": "Placeholder Labs",
        "quote": "Dependable, asks the right questions early and documents what "
        "gets built. A good person to have on a delivery team.",
        "rating": 4,
    },
]

POSTS = [
    {
        "title": "Comparing PDF revisions without losing annotations",
        "excerpt": "How block-level comparison and fuzzy matching make it possible to carry review notes across document versions.",
        "tags": "pdf, automation, python",
        "body": "Reviewers hate re-doing their work. When a new revision of a long PDF arrives, "
        "every comment they made on the previous version has to be found again by hand.\n\n"
        "The approach that worked best is to split each page into text blocks, normalise the "
        "text and compare blocks between versions. Blocks fall into three groups: unchanged, "
        "modified and new.\n\n"
        "Annotations attached to unchanged blocks can be copied across directly. For modified "
        "blocks a fuzzy ratio on the surrounding sentence picks the best match, and anything "
        "below a threshold is flagged for a person to check.\n\n"
        "Keeping a human in the loop for low-confidence matches is what made the tool "
        "trustworthy enough to be used on real documents.",
    },
    {
        "title": "Shipping a Django admin your operations team will actually use",
        "excerpt": "Small admin customisations such as exports, filters and status badges save hours each week.",
        "tags": "django, admin, workflow",
        "body": "The Django admin is often treated as a developer tool, but with a little care it "
        "can be the main interface for an operations team.\n\n"
        "Start with list_display, list_filter and search_fields tuned to the questions people "
        "ask every day. Add actions for the repetitive tasks and an export to CSV for "
        "everything else.\n\n"
        "Finally, hide what people should never touch. Fewer fields means fewer mistakes.",
    },
    {
        "title": "Monitoring data feeds with plain Python scripts",
        "excerpt": "A scheduled script, a few assertions and an alert channel go a long way before you need a full orchestration platform.",
        "tags": "data, monitoring, python",
        "body": "Before reaching for a workflow orchestrator, ask what you actually need to know: did "
        "the file arrive, is it the expected size and does it contain the expected columns?\n\n"
        "A short script run by cron can answer all three and send a message when something "
        "looks wrong. Checksums are a cheap way to confirm that two environments are running "
        "the same version of a file.\n\n"
        "When the number of checks grows, the same functions can be moved into a proper "
        "scheduler without being rewritten.",
    },
]
