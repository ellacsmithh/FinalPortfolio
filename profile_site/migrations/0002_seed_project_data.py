from django.db import migrations


PROJECTS = [
    {
        "title": "Chatbox Project",
        "summary": "AI chatbot that answers student questions using course materials.",
        "description": (
            "Developed an AI chatbot that answers student questions by pulling "
            "information directly from the course syllabus and timeline."
        ),
        "category": "AI and Automation",
        "tools_used": ["Chatbase", "AI API", "Course syllabus and timelines"],
        "challenges": (
            "Ensuring the chatbot used syllabus and timeline information "
            "accurately without making up answers."
        ),
        "lessons_learned": [
            "Designing and training an AI chatbot",
            "Improving user experience with automated responses",
            "Using AI to automate repetitive academic tasks",
        ],
        "image": "images/projects/chatbox-project-quizzes.png",
        "links": [
            "https://www.chatbase.co/dashboard/ella-smiths-workspace/chatbot/1A_vWqiGwltu6hkfYy85K/playground",
        ],
    },
    {
        "title": "n8n Agent Workflow Project",
        "summary": (
            "Automated workflow for service intake, AI-assisted processing, "
            "and personalized emails."
        ),
        "description": (
            "Developed an automated workflow that captures customer service "
            "requests from a Google Form, uses AI to process details, and sends "
            "personalized confirmation emails with scheduling options."
        ),
        "category": "Workflow Automation",
        "tools_used": ["n8n", "Google Forms", "Google Sheets", "AI API", "Gmail"],
        "challenges": (
            "Ensuring AI accurately interpreted varied customer date and time inputs."
        ),
        "lessons_learned": [
            "Integrating AI into business workflows",
            "Building end-to-end automation",
            "Handling unstructured user input",
        ],
        "image": "images/projects/n8n-workflow-project.png",
        "links": [
            "https://docs.google.com/forms/d/e/1FAIpQLSekFeKfFRXIfS3wJN8vaVeB-zQMr0y2O3zPNTntddbNcxdpXg/viewform?usp=header",
        ],
    },
    {
        "title": "Campus SkillSwap Django Project",
        "summary": (
            "Django campus marketplace for students to post, search, and "
            "request services."
        ),
        "description": (
            "Developed a Django-based web application that allows students to "
            "post, search, and request skills or services within a college campus."
        ),
        "category": "Web Development",
        "tools_used": [
            "Django",
            "SQLite",
            "Bootstrap",
            "Visual Studio Code",
            "GitHub Copilot",
        ],
        "challenges": (
            "Creating a useful search feature when titles and categories could overlap."
        ),
        "lessons_learned": [
            "Building web applications with Django",
            "Implementing authentication and database relationships",
            "Improving user experience with search features",
        ],
        "image": "images/projects/campus-skillswap-home.png",
        "links": ["https://github.com/ellacsmithh/campus_skillswap.git"],
    },
]


def seed_projects(apps, schema_editor):
    Project = apps.get_model("profile_site", "Project")
    for project in PROJECTS:
        Project.objects.get_or_create(
            title=project["title"],
            defaults=project,
        )


def remove_seed_projects(apps, schema_editor):
    Project = apps.get_model("profile_site", "Project")
    Project.objects.filter(title__in=[project["title"] for project in PROJECTS]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("profile_site", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_projects, remove_seed_projects),
    ]
