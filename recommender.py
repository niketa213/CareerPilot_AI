def recommend_courses(missing_skills):
    course_map = {
        "python": {
            "course": "Python for Everybody",
            "platform": "Coursera",
            "level": "Beginner",
            "duration": "35 Hours"
        },
        "sql": {
            "course": "The Complete SQL Bootcamp",
            "platform": "Udemy",
            "level": "Beginner",
            "duration": "10 Hours"
        },
        "excel": {
            "course": "Excel Skills for Business",
            "platform": "Coursera",
            "level": "Beginner",
            "duration": "25 Hours"
        },
        "power bi": {
            "course": "Microsoft Power BI Data Analyst",
            "platform": "Microsoft Learn",
            "level": "Intermediate",
            "duration": "30 Hours"
        },
        "tableau": {
            "course": "Tableau Desktop Specialist",
            "platform": "Coursera",
            "level": "Intermediate",
            "duration": "20 Hours"
        },
        "pandas": {
            "course": "Data Analysis with Pandas",
            "platform": "DataCamp",
            "level": "Intermediate",
            "duration": "8 Hours"
        },
        "numpy": {
            "course": "NumPy Essentials",
            "platform": "DataCamp",
            "level": "Beginner",
            "duration": "6 Hours"
        },
        "matplotlib": {
            "course": "Data Visualization with Matplotlib",
            "platform": "Coursera",
            "level": "Intermediate",
            "duration": "8 Hours"
        },
        "seaborn": {
            "course": "Python Data Visualization",
            "platform": "DataCamp",
            "level": "Intermediate",
            "duration": "5 Hours"
        },
        "machine learning": {
            "course": "Machine Learning Specialization",
            "platform": "Coursera",
            "level": "Intermediate",
            "duration": "60 Hours"
        },
        "deep learning": {
            "course": "Deep Learning Specialization",
            "platform": "Coursera",
            "level": "Advanced",
            "duration": "80 Hours"
        },
        "tensorflow": {
            "course": "TensorFlow Developer",
            "platform": "Coursera",
            "level": "Intermediate",
            "duration": "45 Hours"
        },
        "keras": {
            "course": "Deep Learning with Keras",
            "platform": "Udemy",
            "level": "Intermediate",
            "duration": "15 Hours"
        },
        "scikit-learn": {
            "course": "Scikit-Learn Practical Guide",
            "platform": "Udemy",
            "level": "Intermediate",
            "duration": "12 Hours"
        },
        "nlp": {
            "course": "Natural Language Processing",
            "platform": "Coursera",
            "level": "Advanced",
            "duration": "40 Hours"
        },
        "computer vision": {
            "course": "Computer Vision Basics",
            "platform": "Coursera",
            "level": "Intermediate",
            "duration": "35 Hours"
        },
        "opencv": {
            "course": "OpenCV Bootcamp",
            "platform": "Udemy",
            "level": "Intermediate",
            "duration": "18 Hours"
        },
        "streamlit": {
            "course": "Build Data Apps with Streamlit",
            "platform": "Streamlit Academy",
            "level": "Beginner",
            "duration": "5 Hours"
        },
        "flask": {
            "course": "Flask Web Development",
            "platform": "Udemy",
            "level": "Intermediate",
            "duration": "18 Hours"
        },
        "django": {
            "course": "Django for Beginners",
            "platform": "Coursera",
            "level": "Intermediate",
            "duration": "25 Hours"
        },
        "html": {
            "course": "HTML Essentials",
            "platform": "freeCodeCamp",
            "level": "Beginner",
            "duration": "10 Hours"
        },
        "css": {
            "course": "CSS Complete Guide",
            "platform": "freeCodeCamp",
            "level": "Beginner",
            "duration": "12 Hours"
        },
        "javascript": {
            "course": "JavaScript Algorithms and Data Structures",
            "platform": "freeCodeCamp",
            "level": "Beginner",
            "duration": "40 Hours"
        },
        "react": {
            "course": "React Developer",
            "platform": "Coursera",
            "level": "Intermediate",
            "duration": "30 Hours"
        },
        "git": {
            "course": "Git & GitHub Crash Course",
            "platform": "Udemy",
            "level": "Beginner",
            "duration": "6 Hours"
        },
        "github": {
            "course": "GitHub Essentials",
            "platform": "Microsoft Learn",
            "level": "Beginner",
            "duration": "4 Hours"
        },
        "docker": {
            "course": "Docker Mastery",
            "platform": "Udemy",
            "level": "Intermediate",
            "duration": "20 Hours"
        },
        "aws": {
            "course": "AWS Cloud Practitioner",
            "platform": "AWS Skill Builder",
            "level": "Beginner",
            "duration": "15 Hours"
        },
        "azure": {
            "course": "Microsoft Azure Fundamentals",
            "platform": "Microsoft Learn",
            "level": "Beginner",
            "duration": "12 Hours"
        },
        "gcp": {
            "course": "Google Cloud Fundamentals",
            "platform": "Google Cloud Skills Boost",
            "level": "Beginner",
            "duration": "10 Hours"
        },
        "communication": {
            "course": "Effective Communication Skills",
            "platform": "Coursera",
            "level": "Beginner",
            "duration": "12 Hours"
        },
        "problem solving": {
            "course": "Problem Solving & Critical Thinking",
            "platform": "Coursera",
            "level": "Beginner",
            "duration": "8 Hours"
        },
        "data analysis": {
            "course": "Google Data Analytics",
            "platform": "Coursera",
            "level": "Beginner",
            "duration": "180 Hours"
        },
        "statistics": {
            "course": "Statistics for Data Science",
            "platform": "Coursera",
            "level": "Intermediate",
            "duration": "25 Hours"
        },
        "data visualization": {
            "course": "Data Visualization with Python",
            "platform": "Coursera",
            "level": "Intermediate",
            "duration": "18 Hours"
        }
    }

    recommendations = []

    for skill in missing_skills:
        key = skill.lower().strip()
        if key in course_map:
            recommendations.append({
                "skill": skill,
                **course_map[key]
            })

    return recommendations[:10]