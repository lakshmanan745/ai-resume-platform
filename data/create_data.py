import json
import os

output_dir = os.path.dirname(os.path.abspath(__file__))

# 1. Broad IT Job Roles Catalogue
job_roles = [
    # Software Development
    {
        "id": "software-engineer",
        "title": "Software Engineer",
        "category": "Software Development",
        "description": "Designs, develops, tests, and maintains robust software systems and applications across the full lifecycle.",
        "experience_levels": ["Entry-Level", "Junior", "Mid-Level", "Senior", "Staff / Principal"],
        "required_skills": ["Data Structures & Algorithms", "Object-Oriented Programming", "Git", "System Design", "Unit Testing"],
        "preferred_skills": ["Docker", "CI/CD", "AWS", "REST APIs", "Agile/Scrum"],
        "responsibilities": [
            "Write clean, modular, and maintainable production code",
            "Collaborate with cross-functional teams to define and ship features",
            "Conduct code reviews and champion engineering best practices",
            "Debug, profile, and optimize application performance"
        ],
        "related_roles": ["Full-Stack Developer", "Backend Developer", "Software Development Engineer"],
        "suggested_learning": ["Advanced System Design", "Distributed Systems", "Performance Profiling"]
    },
    {
        "id": "frontend-developer",
        "title": "Frontend Developer",
        "category": "Software Development",
        "description": "Builds responsive, accessible, and performant user interfaces for web applications.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["JavaScript", "TypeScript", "HTML5", "CSS3", "React", "Responsive Design"],
        "preferred_skills": ["Next.js", "Tailwind CSS", "Redux", "Web Performance Optimization", "Jest", "Playwright"],
        "responsibilities": [
            "Translate UI/UX wireframes into responsive client-side code",
            "Optimize web vitals, rendering performance, and bundle sizes",
            "Integrate RESTful and GraphQL APIs with frontend state management",
            "Ensure WCAG 2.1 accessibility standards compliance"
        ],
        "related_roles": ["Web Developer", "React Developer", "Full-Stack Developer", "UI/UX Engineer"],
        "suggested_learning": ["Server-Side Rendering (SSR)", "Modern Web Security", "Design Systems Architecture"]
    },
    {
        "id": "backend-developer",
        "title": "Backend Developer",
        "category": "Software Development",
        "description": "Architects and builds server-side business logic, APIs, database integrations, and high-throughput microservices.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Python", "Node.js", "SQL", "REST APIs", "PostgreSQL", "Git"],
        "preferred_skills": ["FastAPI", "Express.js", "Docker", "Redis", "Kafka", "Microservices", "GraphQL"],
        "responsibilities": [
            "Design and implement scalable RESTful and gRPC web services",
            "Model relational schemas and optimize database queries and indexes",
            "Implement authentication, authorization, and secure secrets management",
            "Monitor service health, logs, and latency metrics"
        ],
        "related_roles": ["Software Engineer", "Full-Stack Developer", "API Developer", "Cloud Developer"],
        "suggested_learning": ["Event-Driven Architecture", "Distributed Caching", "Database Sharding and Replication"]
    },
    {
        "id": "fullstack-developer",
        "title": "Full-Stack Developer",
        "category": "Software Development",
        "description": "Develops end-to-end web applications handling client-side interfaces, server-side APIs, and persistent databases.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["JavaScript", "TypeScript", "React", "Node.js", "SQL", "HTML5", "CSS3", "Git"],
        "preferred_skills": ["Next.js", "PostgreSQL", "Docker", "Tailwind CSS", "FastAPI", "AWS"],
        "responsibilities": [
            "Architect and implement end-to-end web application features",
            "Bridge frontend client code with backend database persistence",
            "Deploy applications using automated CI/CD pipelines",
            "Ensure high performance, responsiveness, and cross-browser support"
        ],
        "related_roles": ["Software Engineer", "Frontend Developer", "Backend Developer"],
        "suggested_learning": ["Full-Stack TypeScript (tRPC/Next.js)", "Cloud Infrastructure as Code", "Micro-frontends"]
    },
    {
        "id": "mobile-developer",
        "title": "Mobile Application Developer",
        "category": "Software Development",
        "description": "Builds native or cross-platform mobile applications for iOS and Android devices.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Mobile App Development", "Flutter", "React Native", "REST APIs", "Git"],
        "preferred_skills": ["Kotlin", "Swift", "Android Studio", "Xcode", "Mobile CI/CD", "SQLite"],
        "responsibilities": [
            "Develop intuitive, performant native or hybrid mobile apps",
            "Integrate device APIs, push notifications, and offline storage",
            "Publish and maintain apps on Google Play Store and Apple App Store"
        ],
        "related_roles": ["Android Developer", "iOS Developer", "Cross-Platform Mobile Developer"],
        "suggested_learning": ["Native Platform Channels", "Mobile Performance Profiling", "Jetpack Compose / SwiftUI"]
    },
    {
        "id": "python-developer",
        "title": "Python Developer",
        "category": "Software Development",
        "description": "Develops backend applications, automation pipelines, scripting tools, and web services using Python.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["Python", "Object-Oriented Programming", "SQL", "Git", "REST APIs"],
        "preferred_skills": ["FastAPI", "Django", "Flask", "PostgreSQL", "Docker", "Celery", "Pytest"],
        "responsibilities": [
            "Build high-performance web APIs and asynchronous background workers",
            "Write comprehensive automated test suites using pytest",
            "Optimize Python memory usage, concurrency, and database queries"
        ],
        "related_roles": ["Backend Developer", "Data Engineer", "Software Engineer"],
        "suggested_learning": ["Asyncio Concurrency", "FastAPI with SQLAlchemy 2.0", "Packaging & Containerization"]
    },
    {
        "id": "java-developer",
        "title": "Java Developer",
        "category": "Software Development",
        "description": "Builds enterprise-grade, multi-tier software applications utilizing the Java and Spring ecosystems.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Java", "Spring Boot", "SQL", "Object-Oriented Programming", "Git"],
        "preferred_skills": ["Microservices", "Hibernate", "Kafka", "Docker", "Kubernetes", "JUnit"],
        "responsibilities": [
            "Design scalable microservices utilizing Spring Boot and Spring Cloud",
            "Manage ORM entity relationships and transaction boundaries",
            "Implement message streaming pipelines using Apache Kafka"
        ],
        "related_roles": ["Software Engineer", "Backend Developer", "Enterprise Application Developer"],
        "suggested_learning": ["Cloud-Native Java (GraalVM)", "Spring Reactive (WebFlux)", "Distributed Tracing"]
    },
    {
        "id": "cpp-developer",
        "title": "C++ Developer",
        "category": "Software Development",
        "description": "Develops high-performance, low-latency, and memory-critical applications and systems.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["C++", "Data Structures & Algorithms", "Memory Management", "Multithreading", "Git"],
        "preferred_skills": ["C++20", "CMake", "Linux Systems Programming", "Performance Optimization", "Socket Programming"],
        "responsibilities": [
            "Develop low-latency, memory-efficient software systems",
            "Manage raw pointers, smart pointers, and concurrency primitives safely",
            "Debug core dumps, race conditions, and memory leaks with Valgrind"
        ],
        "related_roles": ["Systems Programmer", "Game Developer", "Embedded Software Engineer"],
        "suggested_learning": ["Modern C++ (C++20/23)", "SIMD Vectorization", "Lock-Free Data Structures"]
    },
    {
        "id": "go-developer",
        "title": "Go Developer",
        "category": "Software Development",
        "description": "Builds concurrent, cloud-native backend microservices and networking tools in Golang.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["Go", "Concurrency", "REST APIs", "SQL", "Git"],
        "preferred_skills": ["Docker", "Kubernetes", "gRPC", "PostgreSQL", "Microservices", "Prometheus"],
        "responsibilities": [
            "Create lightweight, high-throughput microservices using Go and gRPC",
            "Manage concurrent tasks cleanly with channels and context cancellation",
            "Deploy services in containerized Kubernetes clusters"
        ],
        "related_roles": ["Cloud Developer", "Backend Developer", "DevOps Engineer"],
        "suggested_learning": ["Advanced Go Concurrency Patterns", "eBPF with Go", "Cloud-Native Operators"]
    },

    # Web Technologies and Frameworks
    {
        "id": "react-developer",
        "title": "React Developer",
        "category": "Web Technologies and Frameworks",
        "description": "Specializes in modern React web applications, custom hooks, state management, and component architecture.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["React", "JavaScript", "TypeScript", "HTML5", "CSS3", "Git"],
        "preferred_skills": ["Next.js", "Redux", "Zustand", "Tailwind CSS", "Jest", "React Query"],
        "responsibilities": [
            "Build reusable, performant React components and customized hooks",
            "Integrate server state and local state with optimized re-renders",
            "Ensure cross-browser compatibility and responsive UI layouts"
        ],
        "related_roles": ["Frontend Developer", "Next.js Developer", "Web Developer"],
        "suggested_learning": ["React Server Components", "Web Vitals Optimization", "Framer Motion Animations"]
    },
    {
        "id": "nodejs-developer",
        "title": "Node.js Developer",
        "category": "Web Technologies and Frameworks",
        "description": "Builds asynchronous server-side applications, REST APIs, and event-driven microservices in JavaScript/TypeScript.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["Node.js", "Express.js", "JavaScript", "TypeScript", "SQL", "REST APIs"],
        "preferred_skills": ["NestJS", "MongoDB", "PostgreSQL", "Redis", "Docker", "WebSockets"],
        "responsibilities": [
            "Develop asynchronous REST APIs and event handlers",
            "Manage connection pools, middleware authentication, and request sanitization",
            "Profile event-loop blockages and optimize memory usage"
        ],
        "related_roles": ["Backend Developer", "Full-Stack Developer", "API Developer"],
        "suggested_learning": ["Worker Threads in Node", "NestJS Architecture", "Microservices with gRPC"]
    },

    # AI, Machine Learning, and Data Science
    {
        "id": "ai-engineer",
        "title": "AI Engineer",
        "category": "AI, Machine Learning, and Data Science",
        "description": "Builds, fine-tunes, integrates, and deploys intelligent artificial intelligence and generative AI applications.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Python", "Machine Learning", "Large Language Models", "PyTorch", "Prompt Engineering", "REST APIs"],
        "preferred_skills": ["LangChain", "LlamaIndex", "Retrieval-Augmented Generation (RAG)", "Vector Databases", "Transformers", "FastAPI", "Docker"],
        "responsibilities": [
            "Architect production-grade GenAI pipelines using RAG and vector search",
            "Fine-tune open-source models using parameter-efficient methods (LoRA/QLoRA)",
            "Implement evaluation frameworks, guardrails, and latency optimization",
            "Expose AI capabilities through reliable REST and streaming endpoints"
        ],
        "related_roles": ["Machine Learning Engineer", "Generative AI Engineer", "NLP Engineer", "Data Scientist"],
        "suggested_learning": ["Agentic Workflows", "Model Quantization (vLLM/Triton)", "Evaluation Benchmarks"]
    },
    {
        "id": "ml-engineer",
        "title": "Machine Learning Engineer",
        "category": "AI, Machine Learning, and Data Science",
        "description": "Designs, trains, tests, and deploys scalable machine learning models into production environments.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Python", "Scikit-learn", "TensorFlow", "PyTorch", "Feature Engineering", "SQL", "Git"],
        "preferred_skills": ["MLOps", "Docker", "Kubeflow", "MLflow", "FastAPI", "Data Pipelines", "AWS SageMaker"],
        "responsibilities": [
            "Train, validate, and tune supervised and unsupervised ML models",
            "Build automated training, validation, and deployment pipelines (MLOps)",
            "Monitor model drift, data distribution shifts, and production latency",
            "Collaborate with data engineers to streamline feature stores"
        ],
        "related_roles": ["AI Engineer", "Data Scientist", "MLOps Engineer"],
        "suggested_learning": ["Feature Store Architecture (Feast)", "Distributed Training (DeepSpeed)", "ONNX Runtime Optimization"]
    },
    {
        "id": "data-scientist",
        "title": "Data Scientist",
        "category": "AI, Machine Learning, and Data Science",
        "description": "Extracts actionable insights, builds statistical predictive models, and answers complex business questions using data.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Python", "SQL", "Pandas", "NumPy", "Statistical Analysis", "Machine Learning", "Data Visualization"],
        "preferred_skills": ["Scikit-learn", "A/B Testing", "Tableau", "Power BI", "Hypothesis Testing", "Matplotlib", "Seaborn"],
        "responsibilities": [
            "Perform exploratory data analysis to uncover trends and patterns",
            "Formulate hypotheses, design A/B test experiments, and measure business impact",
            "Develop predictive classification, regression, and clustering models",
            "Communicate technical findings clearly to non-technical stakeholders"
        ],
        "related_roles": ["Data Analyst", "Machine Learning Engineer", "AI Engineer"],
        "suggested_learning": ["Causal Inference", "Advanced Experimentation", "Explainable AI (SHAP/LIME)"]
    },
    {
        "id": "data-engineer",
        "title": "Data Engineer",
        "category": "AI, Machine Learning, and Data Science",
        "description": "Builds and maintains reliable ETL/ELT pipelines, data lakes, and scalable data warehouse architectures.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Python", "SQL", "Data Pipelines", "ETL", "Relational Databases", "Git"],
        "preferred_skills": ["Apache Spark", "PySpark", "Airflow", "dbt", "Kafka", "Snowflake", "BigQuery", "AWS S3"],
        "responsibilities": [
            "Construct batch and real-time streaming data ingestion pipelines",
            "Model data schemas using dimensional modeling (star/snowflake)",
            "Ensure data quality, lineage, freshness, and governance",
            "Optimize query performance on enterprise data warehouses"
        ],
        "related_roles": ["Big Data Engineer", "Analytics Engineer", "Database Engineer"],
        "suggested_learning": ["Lakehouse Architecture (Delta Lake/Iceberg)", "Stream Processing with Flink", "Data Mesh"]
    },
    {
        "id": "data-analyst",
        "title": "Data Analyst",
        "category": "AI, Machine Learning, and Data Science",
        "description": "Analyzes datasets, creates interactive executive dashboards, and interprets KPIs to guide business strategy.",
        "experience_levels": ["Entry-Level", "Junior", "Mid-Level", "Senior"],
        "required_skills": ["SQL", "Excel", "Data Visualization", "Statistical Analysis", "KPI Reporting"],
        "preferred_skills": ["Power BI", "Tableau", "Python", "Pandas", "DAX", "Power Query"],
        "responsibilities": [
            "Extract and clean datasets from relational databases using complex SQL",
            "Design and maintain automated executive reports and BI dashboards",
            "Identify key performance drivers and anomalies",
            "Translate operational data into actionable business presentations"
        ],
        "related_roles": ["Business Data Analyst", "BI Analyst", "Data Scientist"],
        "suggested_learning": ["Advanced DAX & Data Modeling", "Statistical Hypothesis Testing", "Storytelling with Data"]
    },

    # Cloud and DevOps
    {
        "id": "devops-engineer",
        "title": "DevOps Engineer",
        "category": "Cloud and DevOps",
        "description": "Automates software delivery pipelines, manages cloud infrastructure, and improves system resilience.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Linux", "Git", "CI/CD", "Docker", "AWS"],
        "preferred_skills": ["Kubernetes", "Terraform", "Ansible", "Prometheus", "Grafana", "Bash", "Python"],
        "responsibilities": [
            "Automate build, test, and release cycles through CI/CD pipelines",
            "Provision and manage infrastructure as code using Terraform",
            "Containerize applications and orchestrate them on Kubernetes",
            "Configure centralized logging, metrics dashboards, and alerting systems"
        ],
        "related_roles": ["Site Reliability Engineer", "Cloud Engineer", "Platform Engineer"],
        "suggested_learning": ["GitOps with ArgoCD", "Zero Trust Cloud Architecture", "Chaos Engineering"]
    },
    {
        "id": "cloud-engineer",
        "title": "Cloud Engineer",
        "category": "Cloud and DevOps",
        "description": "Architects, provisions, and administers secure and scalable cloud infrastructure and services.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["AWS", "Cloud Networking", "IAM", "Linux", "Infrastructure as Code", "Git"],
        "preferred_skills": ["Azure", "GCP", "Terraform", "Serverless Computing", "Docker", "Kubernetes"],
        "responsibilities": [
            "Design multi-AZ and multi-region high-availability cloud architectures",
            "Implement least-privilege IAM roles and cloud network security groups",
            "Optimize cloud resource allocation, autoscaling, and operational costs",
            "Execute automated disaster recovery and backup workflows"
        ],
        "related_roles": ["DevOps Engineer", "Cloud Architect", "Systems Administrator"],
        "suggested_learning": ["FinOps & Cost Governance", "Multi-Cloud Management", "Cloud Security Posture (CSPM)"]
    },
    {
        "id": "sre",
        "title": "Site Reliability Engineer",
        "category": "Cloud and DevOps",
        "description": "Applies software engineering principles to operations to ensure maximum uptime, scalability, and system resilience.",
        "experience_levels": ["Mid-Level", "Senior", "Staff / Lead"],
        "required_skills": ["Linux", "Python", "Go", "Prometheus", "Docker", "Incident Response"],
        "preferred_skills": ["Kubernetes", "Terraform", "Distributed Systems", "Grafana", "SLO/SLI Management"],
        "responsibilities": [
            "Define and track Service Level Objectives (SLOs) and Error Budgets",
            "Automate manual operational toil through robust scripting in Python/Go",
            "Conduct blameless postmortems and lead critical incident triage",
            "Architect self-healing, highly distributed production systems"
        ],
        "related_roles": ["DevOps Engineer", "Infrastructure Engineer", "Systems Engineer"],
        "suggested_learning": ["OpenTelemetry Distributed Tracing", "Advanced Linux Kernel Tuning", "eBPF Monitoring"]
    },

    # Cybersecurity
    {
        "id": "cybersecurity-analyst",
        "title": "Cybersecurity Analyst",
        "category": "Cybersecurity",
        "description": "Monitors security events, identifies vulnerabilities, and defends corporate networks and data from cyber threats.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Network Security", "Vulnerability Assessment", "SIEM", "Incident Response", "Security Fundamentals"],
        "preferred_skills": ["Threat Modeling", "Wireshark", "OWASP", "Splunk", "Firewalls", "EDR"],
        "responsibilities": [
            "Monitor SIEM alerts and investigate potential security incidents",
            "Execute regular vulnerability scans and coordinate remediation patches",
            "Enforce compliance with industry standards (ISO 27001, SOC 2, NIST)",
            "Conduct security awareness training and phishing simulations"
        ],
        "related_roles": ["SOC Analyst", "Security Engineer", "Information Security Specialist"],
        "suggested_learning": ["Threat Hunting Techniques", "Cloud Security Monitoring", "Mitre ATT&CK Framework"]
    },
    {
        "id": "security-engineer",
        "title": "Security Engineer",
        "category": "Cybersecurity",
        "description": "Builds and integrates security controls, encryption systems, and automated defenses into software and networks.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Application Security", "OWASP", "Encryption", "IAM", "Secure Coding"],
        "preferred_skills": ["Penetration Testing", "Python", "Cloud Security", "SAST/DAST", "Secrets Management"],
        "responsibilities": [
            "Perform threat modeling and security architecture design reviews",
            "Embed SAST/DAST security scanning into CI/CD pipelines",
            "Implement enterprise encryption, PKI, and key management systems",
            "Collaborate with developers to remediate code-level vulnerabilities"
        ],
        "related_roles": ["Application Security Engineer", "Penetration Tester", "Cloud Security Engineer"],
        "suggested_learning": ["Zero Trust Network Architecture", "API Security Standards (OAuth/OIDC)", "Container Security"]
    },

    # Testing and Quality Assurance
    {
        "id": "qa-engineer",
        "title": "QA Engineer",
        "category": "Testing and Quality Assurance",
        "description": "Ensures software quality and stability through rigorous manual testing, test planning, and defect tracking.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["Test Planning", "Manual Testing", "Jira", "Regression Testing", "API Testing"],
        "preferred_skills": ["SQL", "Test Automation Basics", "Agile/Scrum", "Cross-Browser Testing", "Postman"],
        "responsibilities": [
            "Author comprehensive test cases and detailed test plans",
            "Execute functional, regression, integration, and sanity test cycles",
            "Identify, document, reproduce, and verify bug fixes",
            "Validate backend REST APIs using Postman and Swagger"
        ],
        "related_roles": ["Software Test Engineer", "Manual Tester", "SDET"],
        "suggested_learning": ["Python/JavaScript Test Automation", "CI/CD Pipeline Integration", "Performance Testing Basics"]
    },
    {
        "id": "sdet",
        "title": "SDET",
        "category": "Testing and Quality Assurance",
        "description": "Designs, writes, and maintains robust automated test frameworks for end-to-end, API, and performance testing.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Test Automation", "Python", "Java", "Playwright", "Selenium", "API Testing", "Git"],
        "preferred_skills": ["Pytest", "Cypress", "Docker", "CI/CD", "k6", "JMeter", "SQL"],
        "responsibilities": [
            "Architect scalable test automation frameworks from the ground up",
            "Build automated regression test suites integrated into CI/CD pipelines",
            "Conduct load and stress testing to benchmark API throughput",
            "Promote test-driven development (TDD) across development teams"
        ],
        "related_roles": ["Automation Tester", "QA Engineer", "Software Engineer"],
        "suggested_learning": ["Contract Testing (Pact)", "Distributed Load Testing", "Visual Regression Automation"]
    },

    # Database and Analytics
    {
        "id": "database-administrator",
        "title": "Database Administrator",
        "category": "Database and Analytics",
        "description": "Ensures database integrity, high availability, backup recovery, security, and peak query performance.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["SQL", "PostgreSQL", "MySQL", "Backup & Recovery", "Performance Tuning"],
        "preferred_skills": ["High Availability", "Linux", "Bash", "MongoDB", "Database Security"],
        "responsibilities": [
            "Configure, monitor, and maintain production database instances",
            "Execute failover drills, point-in-time recovery, and backup schedules",
            "Tune complex queries, execution plans, table partitioning, and indexes",
            "Manage database user privileges, encryption at rest, and audit logs"
        ],
        "related_roles": ["Database Engineer", "Data Engineer", "SQL Developer"],
        "suggested_learning": ["Cloud Database Services", "Automated Schema Migrations", "Connection Pooling Optimization"]
    },
    {
        "id": "bi-developer",
        "title": "Power BI / Tableau Developer",
        "category": "Database and Analytics",
        "description": "Builds business intelligence semantic models and interactive dashboards for strategic analytics.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["Power BI", "Tableau", "SQL", "Data Modeling", "KPI Reporting"],
        "preferred_skills": ["DAX", "Power Query", "Data Warehousing", "Excel", "ETL"],
        "responsibilities": [
            "Design clean, interactive, and actionable BI dashboards",
            "Write optimized DAX measures and Power Query ETL transformations",
            "Build star-schema dimensional semantic models",
            "Collaborate with business analysts to map executive requirements"
        ],
        "related_roles": ["Data Analyst", "BI Analyst", "Reporting Analyst"],
        "suggested_learning": ["Advanced DAX Calculation Groups", "Row-Level Security (RLS)", "Power BI Embedded"]
    },

    # Enterprise Platforms and Business Applications
    {
        "id": "salesforce-developer",
        "title": "Salesforce Developer",
        "category": "Enterprise Platforms and Business Applications",
        "description": "Customizes, develops, and integrates enterprise solutions on the Salesforce CRM platform.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["Salesforce", "Apex", "Lightning Web Components", "SOQL", "CRM Workflows"],
        "preferred_skills": ["REST APIs", "Salesforce Flow", "Git", "Sales Cloud", "Service Cloud"],
        "responsibilities": [
            "Write efficient Apex triggers, classes, and batch jobs adhering to governor limits",
            "Develop responsive frontend UI using Lightning Web Components",
            "Build custom integrations between Salesforce and third-party systems",
            "Configure security models, profiles, permission sets, and sharing rules"
        ],
        "related_roles": ["Salesforce Administrator", "CRM Developer", "ERP Consultant"],
        "suggested_learning": ["Salesforce DX & CI/CD", "MuleSoft Integration", "Salesforce Data Cloud"]
    },
    {
        "id": "rpa-developer",
        "title": "RPA Developer",
        "category": "Enterprise Platforms and Business Applications",
        "description": "Automates repetitive business processes using robotic process automation platforms.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["UiPath", "Process Automation", "SQL", "Problem-Solving"],
        "preferred_skills": ["Power Automate", "Python", "C#", "Regular Expressions", "OCR"],
        "responsibilities": [
            "Analyze business processes and design end-to-end automation workflows",
            "Develop, test, and deploy automated software robots in UiPath",
            "Manage robot scheduling, exception handling, and credential management"
        ],
        "related_roles": ["Automation Specialist", "Low-Code Developer", "Business Analyst"],
        "suggested_learning": ["UiPath Orchestrator Administration", "Document Understanding (AI/OCR)", "Python-driven Automation"]
    },

    # UI/UX and Product Design
    {
        "id": "product-designer",
        "title": "Product Designer (UI/UX)",
        "category": "UI/UX and Product Design",
        "description": "Designs intuitive, user-centered product experiences from research and wireframes to high-fidelity prototypes.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Figma", "UI Design", "UX Research", "Wireframing", "Prototyping", "Design Systems"],
        "preferred_skills": ["Usability Testing", "HTML/CSS", "Information Architecture", "WCAG", "Micro-interactions"],
        "responsibilities": [
            "Conduct user interviews, usability testing, and persona research",
            "Create interactive wireframes, user journeys, and prototypes in Figma",
            "Maintain scalable design tokens and design systems",
            "Collaborate closely with frontend engineers during feature handoffs"
        ],
        "related_roles": ["UI Designer", "UX Designer", "Interaction Designer"],
        "suggested_learning": ["Advanced Figma Component Variants", "Design Tokens Automation", "Data-Driven Design"]
    },

    # Technical Leadership and Architecture
    {
        "id": "solutions-architect",
        "title": "Solutions Architect",
        "category": "Technical Leadership and Architecture",
        "description": "Designs end-to-end enterprise software architecture, evaluating trade-offs across security, scalability, and cost.",
        "experience_levels": ["Senior", "Principal", "Chief Architect"],
        "required_skills": ["System Design", "AWS", "Microservices", "Application Security", "Stakeholder Management"],
        "preferred_skills": ["Distributed Systems", "API Design", "DevOps", "Data Modeling", "FinOps"],
        "responsibilities": [
            "Architect scalable, highly available enterprise solution blueprints",
            "Evaluate technical trade-offs between speed, cost, and complexity",
            "Guide engineering teams on architecture best practices and technical debt",
            "Present technical proposals and roadmaps to executive leadership"
        ],
        "related_roles": ["Software Architect", "Cloud Architect", "Technical Lead"],
        "suggested_learning": ["Enterprise Integration Patterns", "Zero Trust Architecture", "Domain-Driven Design (DDD)"]
    },
    {
        "id": "tech-lead",
        "title": "Technical Lead",
        "category": "Technical Leadership and Architecture",
        "description": "Leads software engineering pods technically, driving system architecture, code reviews, and mentorship.",
        "experience_levels": ["Senior", "Staff", "Lead"],
        "required_skills": ["System Design", "Software Architecture", "Code Review", "Agile/Scrum", "Mentorship", "Software Engineering"],
        "preferred_skills": ["CI/CD", "Team Leadership", "Sprint Planning", "Microservices", "Cloud Platforms"],
        "responsibilities": [
            "Lead technical design reviews and guide architectural decisions",
            "Mentor junior and mid-level software engineers",
            "Maintain high code quality standards, automated test coverage, and documentation",
            "Translate product roadmap goals into actionable technical work items"
        ],
        "related_roles": ["Engineering Manager", "Solutions Architect", "Senior Software Engineer"],
        "suggested_learning": ["Engineering Management Principles", "Conflict Resolution", "Strategic Technical Debt Management"]
    },

    # IT Business and Consulting Roles
    {
        "id": "business-analyst",
        "title": "IT Business Analyst",
        "category": "IT Business and Consulting Roles",
        "description": "Bridges the gap between business stakeholders and technical engineering teams by capturing clear requirements.",
        "experience_levels": ["Junior", "Mid-Level", "Senior", "Lead"],
        "required_skills": ["Requirements Analysis", "User Stories", "Agile/Scrum", "Stakeholder Management", "SQL"],
        "preferred_skills": ["Jira", "Data Analysis", "UML", "REST APIs", "Acceptance Testing"],
        "responsibilities": [
            "Elicit, validate, and document functional and non-functional requirements",
            "Write detailed user stories with measurable acceptance criteria",
            "Map current and future-state business workflows and process diagrams",
            "Coordinate user acceptance testing (UAT) with key stakeholders"
        ],
        "related_roles": ["Product Analyst", "Technical Product Manager", "Systems Analyst"],
        "suggested_learning": ["Data-Driven Product Management", "API & Architecture for PMs", "Design Thinking"]
    },
    {
        "id": "technical-product-manager",
        "title": "Technical Product Manager",
        "category": "IT Business and Consulting Roles",
        "description": "Directs product strategy, backlog prioritization, and technical roadmaps for complex technology platforms.",
        "experience_levels": ["Mid-Level", "Senior", "Director"],
        "required_skills": ["Product Management", "Roadmapping", "Agile/Scrum", "Technical Presentation", "KPI Reporting"],
        "preferred_skills": ["SQL", "Data Analytics", "System Design", "A/B Testing", "Stakeholder Management"],
        "responsibilities": [
            "Define technical product vision, strategy, and quarterly roadmap milestones",
            "Prioritize backlog items balancing customer features, stability, and tech debt",
            "Collaborate with engineering leads on architecture feasibility and releases",
            "Track product metrics, adoption funnels, and business ROI"
        ],
        "related_roles": ["Business Analyst", "Product Manager", "Solutions Consultant"],
        "suggested_learning": ["Platform Engineering as a Product", "Product-Led Growth (PLG)", "Modern Product Discovery"]
    },

    # Emerging and Specialized Roles
    {
        "id": "blockchain-developer",
        "title": "Blockchain Developer",
        "category": "Emerging and Specialized Roles",
        "description": "Develops decentralized applications (dApps), smart contracts, and cryptographic protocols.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["Solidity", "Smart Contracts", "Cryptography", "JavaScript", "TypeScript"],
        "preferred_skills": ["Hardhat", "Foundry", "Rust", "DeFi Protocols", "Security Auditing"],
        "responsibilities": [
            "Author, test, and optimize gas-efficient Solidity smart contracts",
            "Develop client-side Web3 interfaces integrated with cryptocurrency wallets",
            "Conduct comprehensive security testing against reentrancy and integer bugs"
        ],
        "related_roles": ["Smart Contract Developer", "Full-Stack Developer", "Security Engineer"],
        "suggested_learning": ["Zero Knowledge Proofs (ZKPs)", "Cross-Chain Bridges", "Smart Contract Auditing"]
    },
    {
        "id": "iot-engineer",
        "title": "IoT Engineer",
        "category": "Emerging and Specialized Roles",
        "description": "Builds connected hardware devices, sensors, firmware, and cloud telemetry ingestion systems.",
        "experience_levels": ["Junior", "Mid-Level", "Senior"],
        "required_skills": ["Embedded C", "C++", "Microcontrollers", "Python", "Networking"],
        "preferred_skills": ["RTOS", "AWS", "Edge Computing", "MQTT", "Bluetooth Low Energy"],
        "responsibilities": [
            "Write power-efficient embedded firmware in C/C++",
            "Connect edge devices securely to cloud telemetry brokers via MQTT",
            "Implement Over-the-Air (OTA) firmware updates and device provisioning"
        ],
        "related_roles": ["Embedded Software Engineer", "Firmware Engineer", "Hardware Engineer"],
        "suggested_learning": ["Edge AI & TinyML", "Matter / Thread Protocols", "IoT Hardware Security"]
    }
]

# 2. Comprehensive Skills Taxonomy across all specified groups
skills_taxonomy = [
    # Programming Languages
    {"name": "Python", "category": "Programming Languages", "aliases": ["python3", "py"]},
    {"name": "Java", "category": "Programming Languages", "aliases": ["core java", "java 17", "java 21"]},
    {"name": "JavaScript", "category": "Programming Languages", "aliases": ["js", "es6", "vanilla js"]},
    {"name": "TypeScript", "category": "Programming Languages", "aliases": ["ts"]},
    {"name": "C", "category": "Programming Languages", "aliases": ["ansi c"]},
    {"name": "C++", "category": "Programming Languages", "aliases": ["cpp", "cplusplus", "c/c++"]},
    {"name": "C#", "category": "Programming Languages", "aliases": ["csharp", "c-sharp"]},
    {"name": "Go", "category": "Programming Languages", "aliases": ["golang"]},
    {"name": "Rust", "category": "Programming Languages", "aliases": ["rust-lang"]},
    {"name": "PHP", "category": "Programming Languages", "aliases": ["php8"]},
    {"name": "Ruby", "category": "Programming Languages", "aliases": ["ruby on rails"]},
    {"name": "Kotlin", "category": "Programming Languages", "aliases": ["kt"]},
    {"name": "Swift", "category": "Programming Languages", "aliases": ["swiftui"]},
    {"name": "Dart", "category": "Programming Languages", "aliases": []},
    {"name": "Scala", "category": "Programming Languages", "aliases": []},
    {"name": "R", "category": "Programming Languages", "aliases": ["r-project", "r language"]},
    {"name": "MATLAB", "category": "Programming Languages", "aliases": []},
    {"name": "SQL", "category": "Programming Languages", "aliases": ["structured query language", "ansi sql"]},
    {"name": "Bash", "category": "Programming Languages", "aliases": ["shell script", "bash scripting", "shell"]},
    {"name": "PowerShell", "category": "Programming Languages", "aliases": ["posh"]},
    {"name": "Perl", "category": "Programming Languages", "aliases": []},
    {"name": "Lua", "category": "Programming Languages", "aliases": []},
    {"name": "Solidity", "category": "Programming Languages", "aliases": []},
    {"name": "Julia", "category": "Programming Languages", "aliases": []},

    # Web Development
    {"name": "HTML5", "category": "Web Development", "aliases": ["html", "html 5"]},
    {"name": "CSS3", "category": "Web Development", "aliases": ["css", "css 3"]},
    {"name": "Responsive Design", "category": "Web Development", "aliases": ["mobile first", "responsive web design"]},
    {"name": "WCAG", "category": "Web Development", "aliases": ["accessibility", "a11y", "web accessibility"]},
    {"name": "REST APIs", "category": "Web Development", "aliases": ["restful api", "rest", "rest api", "restful web services"]},
    {"name": "GraphQL", "category": "Web Development", "aliases": ["apollo graphql"]},
    {"name": "WebSockets", "category": "Web Development", "aliases": ["socket.io", "websocket"]},
    {"name": "OAuth", "category": "Web Development", "aliases": ["oauth2", "oauth 2.0", "oidc"]},
    {"name": "JSON", "category": "Web Development", "aliases": []},
    {"name": "XML", "category": "Web Development", "aliases": []},
    {"name": "HTTP", "category": "Web Development", "aliases": ["https"]},

    # Frontend Frameworks
    {"name": "React", "category": "Frontend Frameworks", "aliases": ["reactjs", "react.js"]},
    {"name": "Next.js", "category": "Frontend Frameworks", "aliases": ["nextjs", "next"]},
    {"name": "Angular", "category": "Frontend Frameworks", "aliases": ["angularjs", "angular 2+"]},
    {"name": "Vue.js", "category": "Frontend Frameworks", "aliases": ["vue", "vuejs", "vue 3"]},
    {"name": "Svelte", "category": "Frontend Frameworks", "aliases": ["sveltekit"]},
    {"name": "Redux", "category": "Frontend Frameworks", "aliases": ["redux toolkit", "rtk"]},
    {"name": "Zustand", "category": "Frontend Frameworks", "aliases": []},
    {"name": "Tailwind CSS", "category": "Frontend Frameworks", "aliases": ["tailwind", "tailwindcss"]},
    {"name": "Bootstrap", "category": "Frontend Frameworks", "aliases": ["bootstrap 5"]},
    {"name": "Material UI", "category": "Frontend Frameworks", "aliases": ["mui"]},
    {"name": "shadcn/ui", "category": "Frontend Frameworks", "aliases": ["shadcn"]},
    {"name": "Vite", "category": "Frontend Frameworks", "aliases": []},
    {"name": "Webpack", "category": "Frontend Frameworks", "aliases": []},
    {"name": "Jest", "category": "Frontend Frameworks", "aliases": []},
    {"name": "Vitest", "category": "Frontend Frameworks", "aliases": []},
    {"name": "Playwright", "category": "Frontend Frameworks", "aliases": []},
    {"name": "Cypress", "category": "Frontend Frameworks", "aliases": []},

    # Backend Frameworks
    {"name": "Node.js", "category": "Backend Frameworks", "aliases": ["nodejs", "node"]},
    {"name": "Express.js", "category": "Backend Frameworks", "aliases": ["express", "expressjs"]},
    {"name": "NestJS", "category": "Backend Frameworks", "aliases": ["nest.js", "nest"]},
    {"name": "Django", "category": "Backend Frameworks", "aliases": ["django rest framework", "drf"]},
    {"name": "Flask", "category": "Backend Frameworks", "aliases": []},
    {"name": "FastAPI", "category": "Backend Frameworks", "aliases": ["fast-api"]},
    {"name": "Spring Boot", "category": "Backend Frameworks", "aliases": ["springboot", "spring-boot", "spring framework", "spring"]},
    {"name": "ASP.NET Core", "category": "Backend Frameworks", "aliases": ["asp.net", ".net core", "dotnet core", ".net"]},
    {"name": "Laravel", "category": "Backend Frameworks", "aliases": []},
    {"name": "Symfony", "category": "Backend Frameworks", "aliases": []},
    {"name": "Ruby on Rails", "category": "Backend Frameworks", "aliases": ["rails"]},
    {"name": "Gin", "category": "Backend Frameworks", "aliases": ["gin-gonic"]},
    {"name": "Fiber", "category": "Backend Frameworks", "aliases": []},

    # Databases
    {"name": "MySQL", "category": "Databases", "aliases": []},
    {"name": "PostgreSQL", "category": "Databases", "aliases": ["postgres", "pgsql", "postgresql"]},
    {"name": "SQL Server", "category": "Databases", "aliases": ["mssql", "microsoft sql server"]},
    {"name": "Oracle", "category": "Databases", "aliases": ["oracle db", "oracle database"]},
    {"name": "SQLite", "category": "Databases", "aliases": ["sqlite3"]},
    {"name": "MongoDB", "category": "Databases", "aliases": ["mongo"]},
    {"name": "Redis", "category": "Databases", "aliases": []},
    {"name": "Cassandra", "category": "Databases", "aliases": ["apache cassandra"]},
    {"name": "DynamoDB", "category": "Databases", "aliases": ["amazon dynamodb"]},
    {"name": "Elasticsearch", "category": "Databases", "aliases": ["elastic search", "opensearch"]},
    {"name": "Neo4j", "category": "Databases", "aliases": []},
    {"name": "Firebase", "category": "Databases", "aliases": ["firestore"]},
    {"name": "Supabase", "category": "Databases", "aliases": []},

    # Data Engineering and Processing
    {"name": "Pandas", "category": "Data Engineering", "aliases": []},
    {"name": "NumPy", "category": "Data Engineering", "aliases": ["numpy"]},
    {"name": "Apache Spark", "category": "Data Engineering", "aliases": ["spark", "pyspark"]},
    {"name": "Hadoop", "category": "Data Engineering", "aliases": ["hdfs"]},
    {"name": "Kafka", "category": "Data Engineering", "aliases": ["apache kafka"]},
    {"name": "Airflow", "category": "Data Engineering", "aliases": ["apache airflow"]},
    {"name": "dbt", "category": "Data Engineering", "aliases": ["data build tool"]},
    {"name": "Flink", "category": "Data Engineering", "aliases": ["apache flink"]},
    {"name": "ETL", "category": "Data Engineering", "aliases": ["elt", "data pipelines", "data ingestion"]},
    {"name": "Data Modeling", "category": "Data Engineering", "aliases": ["dimensional modeling", "star schema", "snowflake schema"]},
    {"name": "Data Warehousing", "category": "Data Engineering", "aliases": ["snowflake", "bigquery", "redshift"]},
    {"name": "Delta Lake", "category": "Data Engineering", "aliases": ["lakehouse"]},

    # Data Analytics and Visualization
    {"name": "Excel", "category": "Data Analytics", "aliases": ["ms excel", "microsoft excel", "spreadsheets"]},
    {"name": "Power Query", "category": "Data Analytics", "aliases": []},
    {"name": "Power Pivot", "category": "Data Analytics", "aliases": []},
    {"name": "Power BI", "category": "Data Analytics", "aliases": ["powerbi", "power-bi"]},
    {"name": "DAX", "category": "Data Analytics", "aliases": []},
    {"name": "Tableau", "category": "Data Analytics", "aliases": ["tableau desktop"]},
    {"name": "Looker", "category": "Data Analytics", "aliases": ["looker studio", "google data studio"]},
    {"name": "Qlik", "category": "Data Analytics", "aliases": ["qlik sense", "qlikview"]},
    {"name": "Matplotlib", "category": "Data Analytics", "aliases": ["seaborn"]},
    {"name": "Plotly", "category": "Data Analytics", "aliases": []},
    {"name": "Statistical Analysis", "category": "Data Analytics", "aliases": ["statistics", "hypothesis testing"]},
    {"name": "A/B Testing", "category": "Data Analytics", "aliases": ["split testing", "experimentation"]},
    {"name": "KPI Reporting", "category": "Data Analytics", "aliases": ["dashboard design", "metric reporting"]},

    # AI and Machine Learning
    {"name": "Machine Learning", "category": "AI and Machine Learning", "aliases": ["ml"]},
    {"name": "Scikit-learn", "category": "AI and Machine Learning", "aliases": ["sklearn", "scikit learn"]},
    {"name": "TensorFlow", "category": "AI and Machine Learning", "aliases": ["tensorflow", "tensor flow", "tf"]},
    {"name": "PyTorch", "category": "AI and Machine Learning", "aliases": ["torch"]},
    {"name": "Keras", "category": "AI and Machine Learning", "aliases": []},
    {"name": "XGBoost", "category": "AI and Machine Learning", "aliases": ["lightgbm", "catboost"]},
    {"name": "Feature Engineering", "category": "AI and Machine Learning", "aliases": []},
    {"name": "Model Evaluation", "category": "AI and Machine Learning", "aliases": ["cross-validation", "hyperparameter tuning"]},
    {"name": "MLOps", "category": "AI and Machine Learning", "aliases": ["mlflow", "kubeflow"]},

    # Generative AI and NLP
    {"name": "Large Language Models", "category": "Generative AI and NLP", "aliases": ["llm", "llms", "generative ai", "genai"]},
    {"name": "Prompt Engineering", "category": "Generative AI and NLP", "aliases": ["few-shot prompting", "chain of thought"]},
    {"name": "Embeddings", "category": "Generative AI and NLP", "aliases": ["sentence embeddings", "vector embeddings"]},
    {"name": "Transformers", "category": "Generative AI and NLP", "aliases": ["hugging face", "huggingface", "bert"]},
    {"name": "LangChain", "category": "Generative AI and NLP", "aliases": []},
    {"name": "LlamaIndex", "category": "Generative AI and NLP", "aliases": []},
    {"name": "Retrieval-Augmented Generation (RAG)", "category": "Generative AI and NLP", "aliases": ["rag", "retrieval augmented generation"]},
    {"name": "Vector Databases", "category": "Generative AI and NLP", "aliases": ["pinecone", "chromadb", "weaviate", "qdrant", "milvus"]},
    {"name": "Natural Language Processing", "category": "Generative AI and NLP", "aliases": ["nlp", "text mining", "ner", "named entity recognition"]},
    {"name": "spaCy", "category": "Generative AI and NLP", "aliases": ["spacy", "nltk"]},

    # Computer Vision
    {"name": "OpenCV", "category": "Computer Vision", "aliases": ["cv2"]},
    {"name": "Computer Vision", "category": "Computer Vision", "aliases": ["cv", "image classification", "object detection", "yolo"]},
    {"name": "OCR", "category": "Computer Vision", "aliases": ["tesseract", "optical character recognition"]},

    # Cloud Platforms
    {"name": "AWS", "category": "Cloud Platforms", "aliases": ["amazon web services", "ec2", "s3", "lambda", "ecs"]},
    {"name": "Azure", "category": "Cloud Platforms", "aliases": ["microsoft azure", "azure devops"]},
    {"name": "Google Cloud Platform", "category": "Cloud Platforms", "aliases": ["gcp", "google cloud"]},
    {"name": "IAM", "category": "Cloud Platforms", "aliases": ["identity and access management"]},
    {"name": "Serverless Computing", "category": "Cloud Platforms", "aliases": ["serverless", "aws lambda", "cloud functions"]},
    {"name": "Infrastructure as Code", "category": "Cloud Platforms", "aliases": ["iac"]},

    # DevOps and Platform Engineering
    {"name": "Git", "category": "DevOps", "aliases": ["github", "gitlab", "bitbucket", "version control"]},
    {"name": "Docker", "category": "DevOps", "aliases": ["containerization", "containers"]},
    {"name": "Kubernetes", "category": "DevOps", "aliases": ["k8s"]},
    {"name": "Terraform", "category": "DevOps", "aliases": []},
    {"name": "Ansible", "category": "DevOps", "aliases": []},
    {"name": "CI/CD", "category": "DevOps", "aliases": ["continuous integration", "continuous deployment", "github actions", "gitlab ci", "jenkins"]},
    {"name": "Prometheus", "category": "DevOps", "aliases": ["grafana", "monitoring", "observability"]},
    {"name": "Linux", "category": "DevOps", "aliases": ["linux administration", "ubuntu", "centos", "redhat", "debian"]},
    {"name": "Nginx", "category": "DevOps", "aliases": ["reverse proxy"]},

    # Cybersecurity
    {"name": "OWASP", "category": "Cybersecurity", "aliases": ["owasp top 10"]},
    {"name": "Application Security", "category": "Cybersecurity", "aliases": ["appsec"]},
    {"name": "Threat Modeling", "category": "Cybersecurity", "aliases": []},
    {"name": "SIEM", "category": "Cybersecurity", "aliases": ["splunk", "qradar"]},
    {"name": "Vulnerability Assessment", "category": "Cybersecurity", "aliases": ["vulnerability scanning", "nessus"]},
    {"name": "Penetration Testing", "category": "Cybersecurity", "aliases": ["pen testing", "ethical hacking"]},
    {"name": "Incident Response", "category": "Cybersecurity", "aliases": ["incident handling"]},
    {"name": "Encryption", "category": "Cybersecurity", "aliases": ["cryptography", "tls", "ssl", "pki"]},
    {"name": "Network Security", "category": "Cybersecurity", "aliases": ["firewalls", "ids/ips", "vpn"]},
    {"name": "Secure Coding", "category": "Cybersecurity", "aliases": ["sast", "dast"]},

    # Testing and QA
    {"name": "Pytest", "category": "Testing", "aliases": []},
    {"name": "JUnit", "category": "Testing", "aliases": ["testng"]},
    {"name": "Selenium", "category": "Testing", "aliases": ["selenium webdriver"]},
    {"name": "Unit Testing", "category": "Testing", "aliases": ["integration testing", "system testing", "test driven development", "tdd"]},
    {"name": "Regression Testing", "category": "Testing", "aliases": []},
    {"name": "Performance Testing", "category": "Testing", "aliases": ["load testing", "jmeter", "k6"]},
    {"name": "API Testing", "category": "Testing", "aliases": ["postman", "rest assured"]},
    {"name": "Test Automation", "category": "Testing", "aliases": ["automated testing"]},

    # Software Engineering Principles
    {"name": "Data Structures & Algorithms", "category": "Software Engineering", "aliases": ["dsa", "algorithms", "data structures"]},
    {"name": "Object-Oriented Programming", "category": "Software Engineering", "aliases": ["oop", "object oriented programming"]},
    {"name": "System Design", "category": "Software Engineering", "aliases": ["distributed systems", "software architecture"]},
    {"name": "Clean Architecture", "category": "Software Engineering", "aliases": ["solid", "design patterns"]},
    {"name": "Microservices", "category": "Software Engineering", "aliases": ["microservice architecture"]},
    {"name": "Code Review", "category": "Software Engineering", "aliases": ["peer review"]},

    # Enterprise Platforms
    {"name": "Salesforce", "category": "Enterprise Platforms", "aliases": ["salesforce crm", "apex", "visualforce"]},
    {"name": "SAP", "category": "Enterprise Platforms", "aliases": ["sap abap", "sap erp", "sap hana"]},
    {"name": "ServiceNow", "category": "Enterprise Platforms", "aliases": []},
    {"name": "UiPath", "category": "Enterprise Platforms", "aliases": ["rpa", "robotic process automation"]},
    {"name": "Power Automate", "category": "Enterprise Platforms", "aliases": ["ms flow"]},

    # Design and Product
    {"name": "Figma", "category": "Design and Product", "aliases": []},
    {"name": "UI Design", "category": "Design and Product", "aliases": ["user interface design"]},
    {"name": "UX Research", "category": "Design and Product", "aliases": ["user experience research", "usability testing"]},
    {"name": "Wireframing", "category": "Design and Product", "aliases": ["prototyping", "mockups"]},
    {"name": "Design Systems", "category": "Design and Product", "aliases": ["design tokens"]},

    # Professional & Business Skills
    {"name": "Agile/Scrum", "category": "Professional Skills", "aliases": ["agile", "scrum", "kanban", "sprint planning"]},
    {"name": "Stakeholder Management", "category": "Professional Skills", "aliases": ["client communication", "stakeholder communication"]},
    {"name": "Problem-Solving", "category": "Professional Skills", "aliases": ["analytical thinking", "critical thinking"]},
    {"name": "Technical Presentation", "category": "Professional Skills", "aliases": ["technical writing", "documentation"]}
]

# 3. Aliases Mapping for quick normalization
aliases_map = {}
for skill in skills_taxonomy:
    canonical = skill["name"]
    # map lowercase canonical
    aliases_map[canonical.lower()] = canonical
    for alias in skill.get("aliases", []):
        aliases_map[alias.lower()] = canonical

# Write files
with open(os.path.join(output_dir, "job_roles.json"), "w", encoding="utf-8") as f:
    json.dump(job_roles, f, indent=2)

with open(os.path.join(output_dir, "skills_taxonomy.json"), "w", encoding="utf-8") as f:
    json.dump(skills_taxonomy, f, indent=2)

with open(os.path.join(output_dir, "aliases.json"), "w", encoding="utf-8") as f:
    json.dump(aliases_map, f, indent=2)

print(f"Generated {len(job_roles)} job roles, {len(skills_taxonomy)} canonical skills, and {len(aliases_map)} alias entries.")
