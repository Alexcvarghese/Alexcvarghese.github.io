# Python script to generate resume files with 7 distinct projects (SchoolSphere, AirChord Studio, Alexa Player, VibePlayer, AQI Model, AGRIGO, Fly-Vezhambal)

resume_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Alex C Varghese - Resume</title>
  <style>
    body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #1e293b; max-width: 800px; margin: 40px auto; padding: 20px; background: #fff; }
    h1 { color: #0f172a; margin-bottom: 4px; font-size: 28px; }
    .subtitle { color: #0284c7; font-weight: 600; font-size: 16px; margin-bottom: 12px; }
    .contact-info { font-size: 13px; color: #475569; border-bottom: 2px solid #e2e8f0; padding-bottom: 12px; margin-bottom: 20px; }
    a { color: #0284c7; text-decoration: none; }
    h2 { color: #0f172a; border-bottom: 1px solid #cbd5e1; padding-bottom: 4px; margin-top: 24px; font-size: 18px; text-transform: uppercase; letter-spacing: 0.5px; }
    ul { padding-left: 20px; margin: 8px 0; }
    li { margin-bottom: 6px; }
    .job-title { font-weight: bold; color: #0f172a; }
    .institution { font-style: italic; color: #334155; }
    .date { float: right; color: #64748b; font-size: 14px; font-weight: 600; }
    .award { color: #b45309; font-weight: bold; font-size: 13px; margin-top: 2px; }
    @media print {
      body { margin: 0; padding: 0; }
      .no-print { display: none; }
    }
  </style>
</head>
<body>
  <div class="no-print" style="text-align: right; margin-bottom: 20px;">
    <button onclick="window.print()" style="background: #0284c7; color: white; border: none; padding: 10px 20px; border-radius: 6px; cursor: pointer; font-weight: bold;">
      🖨️ Print / Save as PDF
    </button>
  </div>

  <h1>ALEX C VARGHESE</h1>
  <div class="subtitle">MCA STUDENT | SOFTWARE & APPLICATION DEVELOPER</div>
  <div class="contact-info">
    📧 <a href="mailto:alexcvarghese777@gmail.com">alexcvarghese777@gmail.com</a> | 📞 +91 9747315186 | 📍 Alappuzha, Kuttanad, Kerala<br>
    🔗 LinkedIn: <a href="https://www.linkedin.com/in/alex-c-varghese-038581358/" target="_blank">alex-c-varghese-038581358</a> | 
    💻 GitHub: <a href="https://github.com/Alexcvarghese" target="_blank">Alexcvarghese</a> | 
    🌐 Portfolio: <a href="https://alexcvarghese.github.io" target="_blank">alexcvarghese.github.io</a>
  </div>

  <h2>Summary</h2>
  <p>
    Motivated MCA student at Amal Jyothi College of Engineering (BCA Graduate from Saintgits College of Applied Science). Winner of i_hack 4.0 Hackathon at Saintgits College. Experienced in AI computer vision, software & mobile game development, audio MIR processing, ML web applications, and predictive data models. Strong foundation in Python, C++, Java, JavaScript, MediaPipe, and Web Audio APIs.
  </p>

  <h2>Education</h2>
  <div>
    <span class="date">2026 – Present</span>
    <div class="job-title">Master of Computer Applications (MCA)</div>
    <div class="institution">Amal Jyothi College of Engineering, Kanjirappally</div>
  </div>
  <br>
  <div>
    <span class="date">2023 – 2026 (CGPA: 7.07)</span>
    <div class="job-title">Bachelor of Computer Application (BCA)</div>
    <div class="institution">Saintgits College of Applied Science, Kottayam</div>
    <div class="award">🏆 Winner & 1st Rank Champion — i_hack 4.0 Hackathon</div>
  </div>
  <br>
  <div>
    <span class="date">2021 – 2023 (Score: 83.9%)</span>
    <div class="job-title">Higher Secondary Education</div>
    <div class="institution">St George HSS, Muttar</div>
  </div>
  <br>
  <div>
    <span class="date">2020 – 2021 (Score: Full A+)</span>
    <div class="job-title">10th Standard (SSLC)</div>
    <div class="institution">St George HSS, Muttar</div>
  </div>

  <h2>Projects</h2>
  <div>
    <div class="job-title">1. SchoolSphere — Multi-School Website Platform & Admin CMS 🏫</div>
    <div class="institution">GitHub: <a href="https://github.com/Alexcvarghese/SchoolSphere" target="_blank">github.com/Alexcvarghese/SchoolSphere</a></div>
    <ul>
      <li>Full-stack multi-tenant CMS built with React 18, Vite, Bootstrap 5, Node.js, Express, and a normalized 33-table MySQL 8 schema. Supports 24+ dynamic public pages per school, live theming, RBAC (Super Admin, School Admin, Editor, Viewer), strict school_id isolation, bcrypt auth, HTTP-only sessions, CSRF protection, and Multer media management.</li>
    </ul>
  </div>
  <div>
    <div class="job-title">2. AirChord Studio — Real-Time Hand Gesture Synthesizer 🖐️🎶</div>
    <div class="institution">Live App: <a href="https://alexcvarghese.github.io/open_cam_music/" target="_blank">alexcvarghese.github.io/open_cam_music/</a> | GitHub: <a href="https://github.com/Alexcvarghese/open_cam_music" target="_blank">github.com/Alexcvarghese/open_cam_music</a></div>
    <ul>
      <li>High-performance, zero-latency computer vision musical instrument. Tracks 21 hand landmarks in real time using MediaPipe Hands and continuously synthesizes rich polyphonic chords and audio filters using Web Audio API with DroidCam phone webcam support.</li>
    </ul>
  </div>
  <div>
    <div class="job-title">3. Alexa Player — Smart Audio Analyzer & Beginner Keyboard Guide 🎹</div>
    <div class="institution">Live App: <a href="https://alexcvarghese.github.io/alexa-player/" target="_blank">alexcvarghese.github.io/alexa-player/</a> | GitHub: <a href="https://github.com/Alexcvarghese/alexa-player" target="_blank">github.com/Alexcvarghese/alexa-player</a></div>
    <ul>
      <li>Intelligent audio MIR web app that extracts song BPM, time signature, and chord progressions with a 3D interactive virtual piano keyboard visualizer highlighting key fingerings in real time.</li>
    </ul>
  </div>
  <div>
    <div class="job-title">4. VibePlayer — Media & Audio Player Application 🎵</div>
    <div class="institution">GitHub: <a href="https://github.com/Alexcvarghese/vibeplayer" target="_blank">github.com/Alexcvarghese/vibeplayer</a></div>
    <ul>
      <li>Modern audio and media player application designed for seamless playback, playlist organization, and custom audio visualizer controls.</li>
    </ul>
  </div>
  <div>
    <div class="job-title">5. Air Quality Index (AQI) Prediction Web App 🍃</div>
    <div class="institution">Akira Software Solutions Pvt Ltd, Technopark - Trivandrum | GitHub: <a href="https://github.com/Alexcvarghese/Air-Quality-Model-" target="_blank">github.com/Alexcvarghese/Air-Quality-Model-</a></div>
    <ul>
      <li>Machine learning web application to predict Air Quality Index. Implemented data preprocessing, model training, and integration with a Streamlit interface.</li>
    </ul>
  </div>
  <div>
    <div class="job-title">6. AGRIGO — Agricultural Management Web App 🌾</div>
    <div class="institution">Academic / Custom AgriTech Platform</div>
    <ul>
      <li>Dynamic agricultural management platform to help farmers track field data and optimize irrigation practices with real-time weather APIs and secure multi-role auth.</li>
    </ul>
  </div>
  <div>
    <div class="job-title">7. Fly-Vezhambal — Android 2D Arcade Game App 🎮</div>
    <div class="institution">GitHub: <a href="https://github.com/Alexcvarghese/fly-vezhambal" target="_blank">github.com/Alexcvarghese/fly-vezhambal</a></div>
    <ul>
      <li>Android 2D arcade game application inspired by Flappy Bird, featuring custom player flight physics, collision detection, and high score system.</li>
    </ul>
  </div>

  <h2>Technical Skills & Achievements</h2>
  <ul>
    <li><b>Programming Languages:</b> Python, JavaScript, Java, C++, SQL, HTML5/CSS3</li>
    <li><b>Full-Stack & Databases:</b> React 18, Vite, Bootstrap 5, Node.js, Express, MySQL 8, REST APIs, RBAC</li>
    <li><b>Computer Vision & Audio:</b> MediaPipe Hands, Web Audio API, Audio MIR & DSP (Librosa), Streamlit, Predictive ML Modeling</li>
    <li><b>Developer Tools:</b> Git, GitHub, VS Code, Android Studio</li>
    <li><b>Soft Skills:</b> Teamwork & Collaboration, Responsibility, Self Learner, Problem Solving</li>
    <li><b>Hackathon Achievement:</b> 🏆 <b>Winner of i_hack 4.0</b> @ Saintgits College</li>
  </ul>

  <h2>Certifications</h2>
  <ul>
    <li><b>Build a Machine Learning Web App with Streamlit & Python</b> — <i>Coursera</i></li>
    <li><b>Introduction to Artificial Intelligence (AI)</b> — <i>IBM</i></li>
    <li><b>Basics of Python</b> — <i>Infosys Springboard</i></li>
  </ul>

  <h2>Creative Pursuits & Differentiators</h2>
  <ul>
    <li><b>Music:</b> Keyboardist & Cajón / Clapbox acoustic percussionist (inspired the architecture of <i>AirChord Studio</i>, <i>Alexa Player</i> and <i>VibePlayer</i> audio systems).</li>
    <li><b>Photography:</b> Landscape, portrait & visual storyteller (<a href="https://www.instagram.com/click_by_alex/" target="_blank">@click_by_alex</a>).</li>
  </ul>
</body>
</html>
"""

resume_txt = """ALEX C VARGHESE
MCA STUDENT | SOFTWARE & APPLICATION DEVELOPER
Email: alexcvarghese777@gmail.com | Phone: +91 9747315186 | Location: Alappuzha, Kuttanad, Kerala
LinkedIn: linkedin.com/in/alex-c-varghese-038581358 | GitHub: github.com/Alexcvarghese | Portfolio: alexcvarghese.github.io

SUMMARY
Motivated MCA student at Amal Jyothi College of Engineering (BCA Graduate from Saintgits College of Applied Science). Winner of i_hack 4.0 Hackathon at Saintgits College. Experienced in AI computer vision, software & mobile game development, audio MIR tools, ML web applications, and predictive data models. Strong foundation in Python, JavaScript, C++, Java, MediaPipe, and Web Audio APIs.

EDUCATION
• Master of Computer Applications (MCA) — Amal Jyothi College of Engineering, Kanjirappally (2026 – Present)
• Bachelor of Computer Application (BCA) — Saintgits College of Applied Science, Kottayam (2023 – 2026, CGPA: 7.07)
  [🏆 Winner & 1st Rank Champion — i_hack 4.0 Hackathon]
• Higher Secondary Education — St George HSS, Muttar (2021 – 2023, Score: 83.9%)
• 10th Standard (SSLC) — St George HSS, Muttar (2020 – 2021, Score: Full A+)

PROJECTS
1. SchoolSphere — Multi-School Website Platform & Admin CMS (GitHub: github.com/Alexcvarghese/SchoolSphere)
   - Full-stack multi-tenant CMS built with React 18, Vite, Bootstrap 5, Node.js, Express, and a 33-table MySQL 8 schema with RBAC, strict school_id isolation, HTTP-only sessions, CSRF protection, and Multer uploads.
2. AirChord Studio — Real-Time Hand Gesture Synthesizer (Live: alexcvarghese.github.io/open_cam_music/ | GitHub: github.com/Alexcvarghese/open_cam_music)
   - Zero-latency computer vision musical instrument tracking 21 skeletal hand landmarks via MediaPipe Hands to synthesize polyphonic chord progressions via Web Audio API.
3. Alexa Player — Smart Audio Analyzer & Beginner Keyboard Guide (Live: alexcvarghese.github.io/alexa-player/ | GitHub: github.com/Alexcvarghese/alexa-player)
   - Intelligent audio MIR web app that extracts song BPM, time signature, and chord progressions with a 3D interactive virtual piano keyboard visualizer.
4. VibePlayer — Media & Audio Player Application (github.com/Alexcvarghese/vibeplayer)
   - Modern audio player with playlist management, custom audio visualizer, and multi-format playback controls.
5. Air Quality Index (AQI) Prediction Web App — Akira Software Solutions (github.com/Alexcvarghese/Air-Quality-Model-)
   - ML web application to predict AQI using Python, data preprocessing, and Streamlit UI.
6. AGRIGO — Agricultural Management Web App
   - Dynamic agricultural management platform with real-time weather APIs and secure multi-role authentication.
7. Fly-Vezhambal — Android 2D Arcade Game App (github.com/Alexcvarghese/fly-vezhambal)
   - Android 2D arcade game application inspired by Flappy Bird, featuring custom player flight physics, collision detection, and high score system.

TECHNICAL SKILLS & ACHIEVEMENTS
• Programming Languages: Python, JavaScript, Java, C++, SQL, HTML5/CSS3
• Full-Stack & Databases: React 18, Vite, Bootstrap 5, Node.js, Express, MySQL 8, REST APIs, RBAC
• Frameworks & Tech: MediaPipe Hands, Web Audio API, Audio MIR & DSP (Librosa), Streamlit, Predictive Modeling
• Soft Skills: Teamwork & Collaboration, Responsibility, Self Learner, Problem Solving
• Hackathon Achievement: Winner of i_hack 4.0 @ Saintgits College

CERTIFICATIONS
• Build a Machine Learning Web App with Streamlit & Python — Coursera
• Introduction to Artificial Intelligence (AI) — IBM
• Basics of Python — Infosys Springboard

CREATIVE PURSUITS & EXTRACURRICULAR
• Music: Keyboardist & Cajón / Clapbox percussionist (inspired the development of AirChord Studio & Alexa Player)
• Photography: Landscape, nature & visual storyteller (Instagram: @click_by_alex)
"""

with open("Alex_C_Varghese_Resume.html", "w", encoding="utf-8") as f:
    f.write(resume_html)

with open("Alex_C_Varghese_Resume.txt", "w", encoding="utf-8") as f:
    f.write(resume_txt)

print("Generated Alex_C_Varghese_Resume.html and Alex_C_Varghese_Resume.txt with SchoolSphere successfully!")
