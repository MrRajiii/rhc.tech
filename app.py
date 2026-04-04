from flask import Flask, render_template

app = Flask(__name__)


PROJECTS = [
    {
        'title': 'RSB Corp',
        'desc': 'A high-performance web application designed for real estate firms to showcase property listings, manage architectural portfolios, and capture potential leads through integrated inquiry forms.',
        'tools': ['Flutter', 'Dart', 'Firebase', 'Google Maps API', 'Material Design 3'],
        'repo_url': 'https://rsb-corp.web.app'
    },
    {
        'title': 'Legacy Auto',
        'desc': 'A high-performance web application designed for real estate firms to showcase property listings, manage architectural portfolios, and capture potential leads through integrated inquiry forms.',
        'tools': ['Flutter', 'Dart', 'Firebase', 'Material Design 3'],
        'repo_url': 'https://auto-shop-web.web.app'
    }
]

SOCIALS = {
    'github': 'https://github.com/MrRajiii',
    'linkedin': 'https://www.linkedin.com/in/rajianhero',
    'facebook': 'https://www.facebook.com/rajian.castronuevo',
    'instagram': 'https://www.instagram.com/by.rajii/',
}

SKILLS = {
    'Softwares & Tools': [
        {'name': 'Notion'},
        {'name': 'Canva'},
        {'name': 'CapCut'},
        {'name': 'GoHighLevel'},
        {'name': 'Excel'},
        {'name': 'N8N'},
        {'name': 'Git / GitHub'},
        {'name': 'VS Code'},
        {'name': 'Figma'},
        {'name': 'WordPress'}
    ],
    'Programming Languages': [
        {'name': 'Python'},
        {'name': 'Dart'},
        {'name': 'HTML5'},
        {'name': 'CSS3'},
        {'name': 'SQL'}
    ]
}
EXPERIENCE = [
    {
        'role': 'Executive Virtual Assistant & Admin Assistant',
        'company': 'Australian Executive Director',
        'period': 'April 2025 - December 2025',
        'desc': [
            'Operational Support: Acted as the right hand to an Executive Director, managing high-level appointments and complex email communications.',
            'Digital Commerce: Developed and maintained an online store, overseeing the end-to-end customer order process and logistics',
            'Systems Management: Organized administrative workflows to ensure the executive could focus on high-level strategy and advisory work.'
        ]
    },
    {
        'role': 'Freelance Software Developer',
        'company': 'Independent',
        'period': 'October 2023',
        'desc': [
            'Designed and executed end-to-end software applications and web platforms using Python and modern frameworks (Django/Flask), specifically focusing on complex database management and user authentication.',
        ]
    },
    {
        'role': 'Part-time Video Editor',
        'company': 'ACADSOC LTD | CHINA',
        'period': 'January 2023 – April 2023',
        'desc': [
            'Editing RAW videos for Product Posting',
            'Cold Outreach: Identifying high-value targets and decision-makers that fit our Ideal Customer Profile (ICP).',
            'Categorizing responses into "Interested," "Not Interested," or "Referral" and responding promptly to inquiries.'
        ]
    }
]



@app.route('/')
def home():
    return render_template('index.html', projects=PROJECTS, socials=SOCIALS, skills_dict=SKILLS, experience=EXPERIENCE)


@app.route('/about')
def about():
    return render_template('about.html', skills_dict=SKILLS, experience=EXPERIENCE, socials=SOCIALS)


if __name__ == '__main__':
    app.run(debug=True)
