from django.http import Http404
from django.shortcuts import render


PROFILE_CONTENT = {
    "name": "Ella Smith",
    "subtitle": "BBA in Management Information Systems",
    "emails": [
        "ellacatherine2003@gmail.com",
        "ella_smith2@baylor.edu",
    ],
    "addresses": [
        "1915 S 12th St Unit 4, Waco, Texas 76706",
        "17386 62nd Ave N, Maple Grove, MN 55311",
    ],
    "phone": "612-286-3896",
    "about_cards": [
        {
            "title": "My Faith",
            "image": "images/faith-photo.JPG",
            "image_alt": "Ella Smith with a church community group outdoors",
            "description": (
                "As a Christian, I try to walk every day with faith. "
                "Growing up in the Baptist Church has introduced me to living "
                "a life through Christ, and has also introduced me to an "
                "amazing community of people (as pictured). My beliefs help "
                "guide my actions, and I try to live with the notion that God "
                "has a plan for me, and everything happens for a reason. "
                "Proverbs 16:9."
            ),
        },
        {
            "title": "Personal Interests",
            "image": "images/personal-interests.jpg",
            "image_alt": "Ella Smith with friends on a boat at sunset",
            "description": (
                "My interests include reading, needlepoint, and boating. "
                "Growing up in Minnesota has shaped my appreciation for lake "
                "life and nature. I am a member of Kappa Kappa Gamma, and "
                "prioritize spending time with my friends and family."
            ),
        },
    ],
    "education": {
        "degree": "BBA in Management Information Systems",
        "school": "Baylor University, Waco, TX",
        "graduation": "May 2026",
        "favorite_courses": [
            "Data Analytics",
            "Systems Design",
            "Business Programming",
            "Information Security",
        ],
    },
}

PROJECTS = [
    {
        "slug": "chatbox-project",
        "title": "Chatbox Project",
        "overview": (
            "Developed an AI chatbot that answers student questions by pulling "
            "information directly from the course syllabus and timeline."
        ),
        "summary": (
            "Developed an AI chatbot that answers student questions by pulling "
            "information directly from the course syllabus and timeline."
        ),
        "business_problem": (
            "Students often spend unnecessary time searching through syllabi and "
            "course timelines to find basic information, which leads to "
            "frustration and inefficiency."
        ),
        "tools_used": [
            "Chatbase (chatbot creation and training)",
            "AI API / language model (response generation)",
            "Course syllabus & timelines (training data)",
        ],
        "key_features": [
            "Chatbot trained on course syllabus and timeline",
            "Ability to answer common student questions instantly and accurately",
            "Custom personality (casual and student-friendly tone)",
            "Deployable chat widget for website use",
        ],
        "role": (
            "Designed and built the chatbot by defining its purpose, structuring "
            "the workflow, uploading training materials, and configuring its role "
            "and tone to ensure accurate responses."
        ),
        "challenge": (
            "Ensuring the chatbot only used the syllabus and timeline information "
            "without making up answers, while still providing accurate responses "
            "when information was missing."
        ),
        "learned": [
            "How to design and train an AI chatbot using data",
            "Improving user experience through fast, automated responses",
            "How AI can automate repetitive academic tasks",
        ],
        "demo_link": (
            "https://www.chatbase.co/dashboard/ella-smiths-workspace/chatbot/"
            "1A_vWqiGwltu6hkfYy85K/playground"
        ),
        "image": "images/projects/chatbox-project-quizzes.png",
        "image_alt": "Chatbox project answering a course grading question",
        "detail_images": [
            {
                "path": "images/projects/chatbox-project-primary-function.svg",
                "alt": "Chatbase primary function instructions for the AI agent",
            },
            {
                "path": "images/projects/chatbox-project-quizzes.png",
                "alt": "Chatbox project answering a question about quiz weighting",
            },
            {
                "path": "images/projects/chatbox-project-final-exam.png",
                "alt": "Chatbox project answering a question about the final exam date",
            },
        ],
        "media_type": "image",
        "demo_label": "View Chatbot Project",
    },
    {
        "slug": "n8n-workflow-project",
        "title": "n8n Agent Workflow Project",
        "overview": (
            "An automation project that streamlined customer service intake, "
            "AI-assisted request processing, and personalized scheduling emails."
        ),
        "summary": (
            "Developed an automated workflow that captures customer service "
            "requests from a Google Form, uses AI to process details, and sends "
            "personalized confirmation emails with scheduling options."
        ),
        "business_problem": (
            "Service requests were manually reviewed and responded to, causing "
            "delays, inconsistent communication, and inefficient scheduling "
            "coordination."
        ),
        "tools_used": [
            "n8n (workflow automation)",
            "Google Forms and Google Sheets (data collection and storage)",
            "AI API (request processing and response generation)",
            "Gmail integration (automated email communication)",
        ],
        "key_features": [
            "Automatic trigger when a customer submits a Google Form",
            "Storage of responses in Google Sheets",
            "AI-driven interpretation of customer needs",
            "Generation of suggested service details, dates, and times",
            "Automated, personalized email confirmation sent to the customer",
            "End-to-end workflow with no manual intervention",
        ],
        "role": (
            "Designed and implemented the full automation workflow, integrated AI "
            "processing, structured data handling, and configured automated email "
            "communication to create a seamless customer experience."
        ),
        "challenge": (
            "Ensuring the AI accurately interpreted varied customer time and date "
            "inputs and produced corresponding communication."
        ),
        "learned": [
            "How to integrate AI into real-world business workflows",
            "How to build an end-to-end automation project",
            "How to handle unstructured user input and convert it into actionable data",
            "How automation can improve the user experience",
        ],
        "demo_link": (
            "https://docs.google.com/forms/d/e/1FAIpQLSekFeKfFRXIfS3wJN8vaVeB-zQMr0y2O3zPNTntddbNcxdpXg/viewform?usp=header"
        ),
        "image": "images/projects/n8n-workflow-project.png",
        "image_alt": "Workflow diagram for the n8n Workflow Project",
        "detail_images": [
            {
                "path": "images/projects/n8n-google-form-fields.svg",
                "alt": "Google Form fields used to collect service request details",
            },
            {
                "path": "images/projects/n8n-google-sheet-response.svg",
                "alt": "Google Sheets response row from the n8n service request form",
            },
            {
                "path": "images/projects/n8n-workflow-project.png",
                "alt": "Workflow diagram for the n8n Workflow Project",
            },
            {
                "path": "images/projects/n8n-automated-email-response.svg",
                "alt": "Automated handyman service estimate email generated by the n8n workflow",
            },
        ],
        "media_type": "image",
        "demo_label": "Link to Google Survey",
    },
    {
        "slug": "langchain-agent-project",
        "title": "LangChain Agent Project",
        "overview": (
            "Developed an AI agent using LangChain that can provide service "
            "pricing, suggest appointment times, and book calendar events."
        ),
        "summary": (
            "Developed an AI agent using LangChain that can provide service "
            "pricing, suggest appointment times, and book calendar events."
        ),
        "business_problem": (
            "Service-based businesses often handle pricing inquiries, "
            "scheduling, and booking manually, which is time-consuming and "
            "inefficient."
        ),
        "tools_used": [
            "LangChain (agent and tool orchestration)",
            "Google AI Studio (natural language processing)",
            "Google Sheets (pricing data storage)",
            "Google Calendar (appointment scheduling)",
            "Python (backend logic and tool creation)",
        ],
        "key_features": [
            "AI agent that understands user requests",
            "Pricing tool that generates quotes based on data from Google Sheets",
            "Scheduling tool that finds appointment slots using calendar data",
            "Calendar booking tool that creates appointments automatically",
        ],
        "role": (
            "Designed and built the AI agent, including integrating pricing, "
            "scheduling, and booking tools, connecting external APIs, and "
            "creating system prompts to control how the agent responds."
        ),
        "challenge": (
            "Coordinating multiple tools within the agent and ensuring it used "
            "the correct tool at the right time. Specifically, preventing the "
            "system from booking appointments before the user clearly "
            "confirmed a time."
        ),
        "learned": [
            "How to build AI agents using LangChain",
            "Integrating APIs like Google Sheets and Google Calendar",
            "Designing tool-based workflows for AI decision-making",
            "Structuring prompts to guide AI behavior and prevent errors",
        ],
        "demo_link": "https://github.com/ellacsmithh/HandyManProject.git",
        "image": "images/projects/langchain-agent-trace.svg",
        "image_alt": "LangChain agent conversation trace for scheduling a faucet repair",
        "detail_images": [
            {
                "path": "images/projects/langchain-pricing-data.svg",
                "alt": "Google Sheets pricing data used by the LangChain pricing tool",
            },
            {
                "path": "images/projects/langchain-agent-trace.svg",
                "alt": "LangChain agent conversation trace for scheduling and booking a faucet repair",
            },
            {
                "path": "images/projects/langchain-calendar-booking.svg",
                "alt": "Google Calendar event created by the LangChain booking tool",
            },
        ],
        "media_type": "image",
        "demo_label": "View GitHub Repository",
    },
    {
        "slug": "machine-learning-housing-price-prediction",
        "title": "Machine Learning Project - Housing Price Prediction (Regression)",
        "overview": (
            "Built multiple linear regression models to predict California "
            "housing prices and evaluated performance using predicted vs. "
            "actual values."
        ),
        "summary": (
            "Built multiple linear regression models to predict California "
            "housing prices and evaluated performance using predicted vs. "
            "actual values."
        ),
        "business_problem": (
            "Accurately estimating housing prices is critical for real estate "
            "decisions, and manual valuation is inconsistent and inefficient."
        ),
        "tools_used": [
            "Python",
            "scikit-learn (LinearRegression, train_test_split)",
            "pandas (data manipulation)",
            "seaborn and matplotlib (data visualization)",
        ],
        "key_features": [
            "Used the California Housing dataset to model data",
            "Performed data sampling for visualization",
            "Built and trained multiple Linear Regression models",
            "Generated predicted vs. expected scatterplot",
            "Visualized model accuracy and variance in predictions",
        ],
        "role": (
            "Implemented the regression pipeline, including data preparation, "
            "model training, evaluation, and visualization of results to "
            "interpret model performance."
        ),
        "challenge": (
            "Interpreting the spread in the scatterplot and understanding why "
            "predictions deviate from actual values."
        ),
        "learned": [
            "How regression models predict continuous values",
            "Interpreting coefficients to understand feature importance",
            "Evaluating model performance visually",
        ],
        "demo_link": "https://github.com/ellacsmithh/MachineLearning.git",
        "image": "images/projects/housing-price-regression-scatter.png",
        "image_alt": (
            "Predicted vs. expected scatterplot for the housing price "
            "regression model"
        ),
        "detail_images": [
            {
                "path": "images/projects/housing-price-regression-scatter.png",
                "alt": (
                    "Predicted vs. expected scatterplot for the housing price "
                    "regression model"
                ),
            },
            {
                "path": "images/projects/housing-price-confusion-matrix.png",
                "alt": "Model performance matrix visual for the housing price project",
            },
        ],
        "media_type": "image",
        "demo_label": "View GitHub Repository",
    },
    {
        "slug": "ai-generated-cinematic-scene-recreation-using-google-flow",
        "title": "Google AI Studio Media Project",
        "overview": (
            "Created a cinematic AI-generated video recreating the iconic "
            '"Houston, we have a problem" scene with an alternate storyline '
            "using Google Flow and Veo prompting."
        ),
        "summary": (
            "Created a cinematic AI-generated video recreating the iconic "
            '"Houston, we have a problem" scene with an alternate storyline '
            "using Google Flow and Veo prompting."
        ),
        "business_problem": (
            "Traditional video production requires significant time, cost, and "
            "technical expertise, limiting accessibility for rapid content "
            "creation and creative experimentation."
        ),
        "tools_used": [
            "Google Flow (video generation)",
            "Veo 3.1 (AI video model)",
            "Nano Banana / image generator (character and scene assets)",
            "LLM (prompt engineering and scene scripting)",
        ],
        "key_features": [
            '"Ingredients to Video" workflow using custom-generated characters and environment',
            "Detailed cinematic prompting for camera movement, lighting, and dialogue",
            "SceneBuilder used to extend and modify the original scene",
            'Alternate ending where the astronaut says "Houston does not exist anymore"',
        ],
        "role": (
            "Conceptualized the scene, generated visual assets, engineered "
            "prompts for cinematic quality, and built the full video sequence "
            "including dialogue and alternate ending."
        ),
        "challenge": "Maintaining visual consistency between generated scenes.",
        "learned": [
            "How to use prompt engineering to control cinematic elements (camera, lighting, tone)",
            "Creating multi-scene AI-generated narratives with consistent characters",
            "Iterating on prompts to improve realism and transitions",
            "Using AI tools to rapidly prototype creative media content",
        ],
        "demo_link": "videos/projects/ai-generated-cinematic-scene.mp4",
        "image": "videos/projects/ai-generated-cinematic-scene.mp4",
        "image_alt": "AI-generated cinematic spacecraft scene recreation video",
        "media_type": "video",
        "demo_label": "Link to Video",
    },
    {
        "slug": "campus-skillswap-django-project",
        "title": "Campus SkillSwap Django Project",
        "overview": (
            "Developed a Django-based campus marketplace where students can "
            "post, search, and request skills or services in one centralized place."
        ),
        "summary": (
            "Developed a Django-based web application that allows students to "
            "post, search, and request skills or services within a college campus."
        ),
        "business_problem": (
            "Students do not have a centralized site to easily offer or find "
            "services, which leads to disorganized communication, missed "
            "opportunities, and inefficient coordination."
        ),
        "tools_used": [
            "Django (web application development)",
            "SQLite (database)",
            "Bootstrap (frontend styling)",
            "Visual Studio Code (development environment)",
            "GitHub Copilot (AI-assisted coding)",
        ],
        "key_features": [
            "User registration, login, and logout function",
            "Create, edit, and delete skill or service posts",
            "Skill listings with title, description, category, price, and availability",
            "Search feature to find skills by title",
            "Booking system for services",
            "Review and rating system for user feedback",
        ],
        "role": (
            "Designed and built the application. Implemented user authentication "
            "and features like search, booking requests, and reviews."
        ),
        "challenge": (
            "Creating the search feature by title or category, because the line "
            "was often blurred between the two."
        ),
        "learned": [
            "How to build a web application using Django",
            "Implementing authentication and database relationships",
            "Enhancing user experience with search and additional features",
            "Using AI tools like GitHub Copilot to support development",
        ],
        "demo_link": "https://github.com/ellacsmithh/campus_skillswap.git",
        "image": "images/projects/campus-skillswap-home.png",
        "image_alt": "Campus SkillSwap homepage hero section",
        "detail_images": [
            {
                "path": "images/projects/campus-skillswap-home.png",
                "alt": "Campus SkillSwap homepage with navigation and call-to-action buttons",
            },
            {
                "path": "images/projects/campus-skillswap-listings.svg",
                "alt": "Campus SkillSwap recent skill listings with tutoring and window washing cards",
            },
            {
                "path": "images/projects/campus-skillswap-search.png",
                "alt": "Campus SkillSwap search and category browsing page",
            },
            {
                "path": "images/projects/campus-skillswap-login.svg",
                "alt": "Campus SkillSwap login form with username and password fields",
            },
            {
                "path": "images/projects/campus-skillswap-dashboard.svg",
                "alt": "Campus SkillSwap user dashboard with skills and booking request panels",
            },
        ],
        "media_type": "image",
        "demo_label": "View GitHub Repository",
    },
    {
        "slug": "learning-log-django-project",
        "title": "Learning Log Django Project",
        "overview": (
            "Developed a web application using Django that allows users to create "
            "topics, record learning entries, and track personal learning progress "
            "in a digital journal."
        ),
        "summary": (
            "Developed a web application using Django that allows users to create "
            "topics, record learning entries, and track personal learning progress "
            "in a digital journal."
        ),
        "business_problem": (
            "Students often struggle to organize notes, track progress, and "
            "revisit previous learning efficiently. Traditional note-taking "
            "methods can be disorganized and difficult to manage."
        ),
        "tools_used": [
            "Django (Python web framework)",
            "Python",
            "SQLite (database management)",
            "HTML/CSS (frontend templates and styling)",
        ],
        "key_features": [
            "User authentication system with secure login and registration",
            "Ability to create personalized learning topics",
            "Add, edit, and organize journal entries under each topic",
            "Protected user-specific data so users only view their own content",
        ],
        "role": (
            "Designed and developed the application using Django. Structured the "
            "application to provide a clean and organized user experience for "
            "tracking learning progress."
        ),
        "challenge": (
            "Learning the project independently instead of following a live "
            "lecture where questions could be asked at any time."
        ),
        "learned": [
            "How to build a full-stack web application using Django",
            "Implementing CRUD operations (Create, Read, Update, Delete)",
            "Managing databases with Django models and SQLite",
            "Improving user experience through organized workflows and dynamic content",
        ],
        "demo_link": "https://github.com/ellacsmithh/LearningLog.git",
        "image": "images/projects/learning-log-home.svg",
        "image_alt": "Learning Log homepage with a track your learning hero section",
        "detail_images": [
            {
                "path": "images/projects/learning-log-home.svg",
                "alt": "Learning Log homepage with a track your learning hero section",
            },
            {
                "path": "images/projects/learning-log-register.svg",
                "alt": "Learning Log registration form with username and password fields",
            },
            {
                "path": "images/projects/learning-log-login.svg",
                "alt": "Learning Log login page with username and password fields",
            },
            {
                "path": "images/projects/learning-log-topics.svg",
                "alt": "Learning Log topics page showing saved learning topics",
            },
            {
                "path": "images/projects/learning-log-skiing.svg",
                "alt": "Learning Log skiing topic page with journal entries",
            },
        ],
        "media_type": "image",
        "demo_label": "View GitHub Repository",
    },
]

SKILLS_CONTENT = {
    "profile_facts": [
        {"label": "Major", "value": "BBA in Management Information Systems"},
        {"label": "School", "value": "Baylor University, Waco, TX"},
        {"label": "Graduation", "value": "May 2026"},
        {"label": "GPA", "value": "3.86"},
    ],
    "technical_skills": [
        {
            "name": "Python",
            "level": 88,
            "icon": "bi-code-slash",
            "description": "Programming logic, data work, automation, and web application foundations.",
        },
        {
            "name": "Microsoft Office Suite",
            "level": 92,
            "icon": "bi-window-stack",
            "description": "Professional documentation, analysis, presentations, and polished business communication.",
        },
        {
            "name": "Data Analytics",
            "level": 88,
            "icon": "bi-bar-chart-line",
            "description": "Turning raw information into useful patterns, visuals, and business recommendations.",
        },
        {
            "name": "Business Programming",
            "level": 86,
            "icon": "bi-terminal",
            "description": "Building practical tools that connect technical workflows to business needs.",
        },
        {
            "name": "Systems Design",
            "level": 84,
            "icon": "bi-diagram-3",
            "description": "Thinking through process flows, requirements, users, and sustainable solutions.",
        },
        {
            "name": "Information Security",
            "level": 80,
            "icon": "bi-shield-check",
            "description": "Applying security-minded thinking to systems, data, access, and risk.",
        },
        {
            "name": "Data Modeling",
            "level": 82,
            "icon": "bi-database",
            "description": "Structuring data so it can support decisions, reporting, and operational clarity.",
        },
        {
            "name": "VelocitySuite",
            "level": 78,
            "icon": "bi-lightning-charge",
            "description": "Researching energy markets and grid information for strategy and analysis.",
        },
        {
            "name": "PROMOD",
            "level": 82,
            "icon": "bi-activity",
            "description": "Simulating transmission scenarios to support planning and grid strategy.",
        },
        {
            "name": "Change Management",
            "level": 86,
            "icon": "bi-arrow-repeat",
            "description": "Helping people adopt new processes through clear communication and planning.",
        },
        {
            "name": "Dashboard/Reporting Tools",
            "level": 84,
            "icon": "bi-speedometer2",
            "description": "Creating reporting views that make performance, trends, and priorities easier to see.",
        },
    ],
    "professional_skills": [
        {"name": "Communication", "icon": "bi-chat-dots"},
        {"name": "Leadership", "icon": "bi-compass"},
        {"name": "Team Collaboration", "icon": "bi-people"},
        {"name": "Problem Solving", "icon": "bi-puzzle"},
        {"name": "Public Speaking", "icon": "bi-mic"},
        {"name": "Relationship Building", "icon": "bi-person-hearts"},
        {"name": "Time Management", "icon": "bi-clock"},
        {"name": "Adaptability", "icon": "bi-arrow-left-right"},
        {"name": "Customer Service", "icon": "bi-headset"},
    ],
    "experience_highlights": [
        {
            "role": "Technical Intern",
            "organization": "Xcel Energy",
            "icon": "bi-broadcast-pin",
            "highlights": [
                "Simulated 200+ transmission scenarios in PROMOD.",
                "Supported transmission mapping and grid strategy work.",
                "Participated in MISO Board Week and FERC-related analysis.",
            ],
        },
        {
            "role": "Change Management Intern",
            "organization": "LabCorp",
            "icon": "bi-kanban",
            "highlights": [
                "Supported enterprise-wide projects and operational communication.",
                "Developed and presented a case study.",
                "Contributed to change strategy for process adoption.",
            ],
        },
        {
            "role": "Teaching Assistant",
            "organization": "Baylor University",
            "icon": "bi-mortarboard",
            "highlights": [
                "Coordinated employer events for students.",
                "Worked with students and university leadership.",
                "Built communication and event planning skills in an academic setting.",
            ],
        },
    ],
}


def get_project_by_slug(slug):
    for project in PROJECTS:
        if project["slug"] == slug:
            return project
    raise Http404("Project not found")


def home(request):
    return render(request, "profile_site/home.html", {"profile": PROFILE_CONTENT})


def about(request):
    return render(request, "profile_site/about.html", {"profile": PROFILE_CONTENT})


def projects(request):
    return render(request, "profile_site/projects.html", {"projects": PROJECTS})


def project_details(request):
    return render(request, "profile_site/project_details.html", {"projects": PROJECTS})


def project_detail(request, slug):
    return render(
        request,
        "profile_site/project_details.html",
        {"projects": [get_project_by_slug(slug)]},
    )


def skills(request):
    return render(request, "profile_site/skills.html", {"skills": SKILLS_CONTENT})


def resume(request):
    return render(request, "profile_site/resume.html")


def contact(request):
    return render(request, "profile_site/contact.html", {"profile": PROFILE_CONTENT})
