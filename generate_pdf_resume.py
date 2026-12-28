import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

pdf_filename = "Alex_C_Varghese_Resume.pdf"
doc = SimpleDocTemplate(pdf_filename, pagesize=letter, rightMargin=32, leftMargin=32, topMargin=24, bottomMargin=24)
story = []

styles = getSampleStyleSheet()
normal = styles['Normal']

title_style = ParagraphStyle('TitleStyle', parent=normal, fontName='Helvetica-Bold', fontSize=19, leading=23, textColor=colors.HexColor('#0f172a'))
subtitle_style = ParagraphStyle('SubTitleStyle', parent=normal, fontName='Helvetica-Bold', fontSize=10.5, leading=14, textColor=colors.HexColor('#0284c7'))
contact_style = ParagraphStyle('ContactStyle', parent=normal, fontName='Helvetica', fontSize=8, leading=11, textColor=colors.HexColor('#475569'))
heading_style = ParagraphStyle('HeadingStyle', parent=normal, fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=colors.HexColor('#0f172a'))
body_style = ParagraphStyle('BodyStyle', parent=normal, fontName='Helvetica', fontSize=7.5, leading=10.5, textColor=colors.HexColor('#334155'))
bold_style = ParagraphStyle('BoldStyle', parent=normal, fontName='Helvetica-Bold', fontSize=7.5, leading=10.5, textColor=colors.HexColor('#0f172a'))

story.append(Paragraph("ALEX C VARGHESE", title_style))
story.append(Paragraph("MCA STUDENT | SOFTWARE & APPLICATION DEVELOPER", subtitle_style))
story.append(Paragraph("Email: <a href='mailto:alexcvarghese777@gmail.com' color='#0284c7'>alexcvarghese777@gmail.com</a> | Phone: +91 9747315186 | Location: Alappuzha, Kuttanad, Kerala<br/>LinkedIn: <a href='https://www.linkedin.com/in/alex-c-varghese-038581358/' color='#0284c7'>linkedin.com/in/alex-c-varghese-038581358</a> | GitHub: <a href='https://github.com/Alexcvarghese' color='#0284c7'>github.com/Alexcvarghese</a> | Portfolio: <a href='https://alexcvarghese.github.io' color='#0284c7'>alexcvarghese.github.io</a>", contact_style))
story.append(Spacer(1, 2))

story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))
story.append(Paragraph("SUMMARY", heading_style))
story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))
story.append(Paragraph("Motivated MCA student at Amal Jyothi College of Engineering (BCA Graduate from Saintgits College of Applied Science). Winner of i_hack 4.0 Hackathon at Saintgits College. Experienced in AI computer vision, software & mobile game development, audio MIR applications, ML web apps, and predictive data models. Musician (Keyboardist & Cajón percussionist) and visual storyteller.", body_style))
story.append(Spacer(1, 2))

story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))
story.append(Paragraph("EDUCATION", heading_style))
story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))

edu_data = [
    [Paragraph("<b>Master of Computer Applications (MCA)</b><br/>Amal Jyothi College of Engineering, Kanjirappally", body_style), Paragraph("<b>2026 – Present</b>", ParagraphStyle('R', parent=body_style, alignment=2))],
    [Paragraph("<b>Bachelor of Computer Application (BCA)</b> – CGPA: 7.07<br/>Saintgits College of Applied Science, Kottayam<br/>🏆 <i>Winner / 1st Rank Champion — i_hack 4.0 Hackathon</i>", body_style), Paragraph("<b>2023 – 2026</b>", ParagraphStyle('R', parent=body_style, alignment=2))],
    [Paragraph("<b>Higher Secondary Education</b> – Score: 83.9%<br/>St George HSS, Muttar", body_style), Paragraph("<b>2021 – 2023</b>", ParagraphStyle('R', parent=body_style, alignment=2))],
    [Paragraph("<b>10th Standard (SSLC)</b> – Score: Full A+<br/>St George HSS, Muttar", body_style), Paragraph("<b>2020 – 2021</b>", ParagraphStyle('R', parent=body_style, alignment=2))]
]
edu_table = Table(edu_data, colWidths=[420, 128])
edu_table.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 1),
]))
story.append(edu_table)
story.append(Spacer(1, 2))

story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))
story.append(Paragraph("PROJECTS", heading_style))
story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))

story.append(Paragraph("<b>1. SchoolSphere — Multi-School Website Platform & Admin CMS 🏫</b> [<a href='https://github.com/Alexcvarghese/SchoolSphere' color='#0284c7'><u>GitHub</u></a>]", bold_style))
story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Multi-tenant CMS built with React 18, Vite, Bootstrap 5, Node.js, Express, and a 33-table MySQL 8 schema featuring RBAC, strict school_id isolation, HTTP-only sessions, CSRF protection, and Multer media management.", body_style))
story.append(Spacer(1, 1))

story.append(Paragraph("<b>2. AirChord Studio — Real-Time Hand Gesture Synthesizer 🖐️</b> [<a href='https://alexcvarghese.github.io/open_cam_music/' color='#059669'><u>Live Demo</u></a> | <a href='https://github.com/Alexcvarghese/open_cam_music' color='#0284c7'><u>GitHub</u></a>]", bold_style))
story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Computer vision musical instrument tracking 21 skeletal hand landmarks via MediaPipe Hands to synthesize polyphonic chords and filters using Web Audio API.", body_style))
story.append(Spacer(1, 1))

story.append(Paragraph("<b>3. Alexa Player — Smart Audio Analyzer & Keyboard Guide 🎹</b> [<a href='https://alexcvarghese.github.io/alexa-player/' color='#059669'><u>Live Demo</u></a> | <a href='https://github.com/Alexcvarghese/alexa-player' color='#0284c7'><u>GitHub</u></a>]", bold_style))
story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Intelligent audio MIR web app extracting song BPM, time signature, and chord progressions with a 3D interactive virtual piano keyboard visualizer.", body_style))
story.append(Spacer(1, 1))

story.append(Paragraph("<b>4. VibePlayer — Media & Audio Player Application 🎵</b> (<a href='https://github.com/Alexcvarghese/vibeplayer' color='#0284c7'><u>github.com/Alexcvarghese/vibeplayer</u></a>)", bold_style))
story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Modern audio player with playlist management, custom audio visualizer, and multi-format playback controls.", body_style))
story.append(Spacer(1, 1))

story.append(Paragraph("<b>5. Air Quality Index (AQI) Prediction Web App 🍃</b> — <i>Akira Software Solutions</i> (<a href='https://github.com/Alexcvarghese/Air-Quality-Model-' color='#0284c7'><u>github.com/Alexcvarghese/Air-Quality-Model-</u></a>)", bold_style))
story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;ML web application to predict AQI using Python, data preprocessing, and Streamlit UI.", body_style))
story.append(Spacer(1, 1))

story.append(Paragraph("<b>6. AGRIGO — Agricultural Management Web App 🌾</b>", bold_style))
story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Dynamic agricultural management platform with real-time weather APIs and secure multi-role authentication.", body_style))
story.append(Spacer(1, 1))

story.append(Paragraph("<b>7. Fly-Vezhambal — Android 2D Arcade Game App 🎮</b> (<a href='https://github.com/Alexcvarghese/fly-vezhambal' color='#0284c7'><u>github.com/Alexcvarghese/fly-vezhambal</u></a>)", bold_style))
story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Android 2D arcade game application inspired by Flappy Bird, featuring custom player physics, collision detection, and high score system.", body_style))
story.append(Spacer(1, 2))

story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))
story.append(Paragraph("TECHNICAL SKILLS & ACHIEVEMENTS", heading_style))
story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))

story.append(Paragraph("<b>• Programming Languages:</b> Python, JavaScript, Java, C++, SQL, HTML5/CSS3", body_style))
story.append(Paragraph("<b>• Full-Stack & Databases:</b> React 18, Vite, Bootstrap 5, Node.js, Express, MySQL 8, REST APIs, RBAC", body_style))
story.append(Paragraph("<b>• Computer Vision & Audio:</b> MediaPipe Hands, Web Audio API, Audio MIR & DSP (Librosa), Streamlit, Predictive Modeling", body_style))
story.append(Paragraph("<b>• Soft Skills:</b> Teamwork & Collaboration, Responsibility, Self Learner, Problem Solving", body_style))
story.append(Paragraph("<b>• Hackathon Achievement:</b> 🏆 <b>Winner of i_hack 4.0</b> @ Saintgits College", body_style))
story.append(Spacer(1, 2))

story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))
story.append(Paragraph("CREATIVE PURSUITS & DIFFERENTIATORS", heading_style))
story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))

story.append(Paragraph("• <b>Music:</b> Keyboardist & Cajón / Clapbox percussionist (inspired the development of AirChord Studio & Alexa Player audio tools)", body_style))
story.append(Paragraph("• <b>Photography:</b> Landscape & visual storyteller (<a href='https://www.instagram.com/click_by_alex/' color='#0284c7'><u>instagram.com/click_by_alex</u></a>)", body_style))
story.append(Spacer(1, 2))

story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))
story.append(Paragraph("CERTIFICATIONS", heading_style))
story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=2))

story.append(Paragraph("• <b>Build a Machine Learning Web App with Streamlit & Python</b> — <i>Coursera</i>", body_style))
story.append(Paragraph("• <b>Introduction to Artificial Intelligence (AI)</b> — <i>IBM</i> | <b>Basics of Python</b> — <i>Infosys Springboard</i>", body_style))

doc.build(story)
print(f"Regenerated {pdf_filename} with SchoolSphere successfully!")
