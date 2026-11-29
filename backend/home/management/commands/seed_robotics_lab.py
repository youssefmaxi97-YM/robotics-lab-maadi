import os
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from wagtail.models import Page, Site

from home.models import (
    AboutLabZone,
    AboutPage,
    AboutTeamMember,
    CompletedHardwareProject,
    ContactPage,
    CourseIndexPage,
    CoursePage,
    CourseSyllabusModule,
    FAQItem,
    FAQPage,
    HomePage,
    HomePageStat,
    ProjectGalleryItem,
    ProjectIndexPage,
    ProjectPage,
    ProjectTeamMember,
    PrototypingPage,
    PrototypingProcessStep,
    PrototypingServiceItem,
    Testimonial,
)


class Command(BaseCommand):
    help = "Seeds Robotics Lab (Maadi) Wagtail CMS with the 3 Robotics courses, 3 Python courses, authentic Maadi photos, and lab pages."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Delete existing HomePage tree and Testimonials before re-seeding fresh content.",
        )

    def handle(self, *args, **options):
        User = get_user_model()
        admin_username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "admin")
        admin_email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "admin@roboticslabmaadi.com")
        admin_password = os.environ.get("DJANGO_SUPERUSER_PASSWORD", "admin1234")

        if not User.objects.filter(username=admin_username).exists():
            User.objects.create_superuser(
                username=admin_username,
                email=admin_email,
                password=admin_password,
            )
            self.stdout.write(
                self.style.SUCCESS(
                    f"Created default Wagtail Admin user -> username: {admin_username} | password: {admin_password}"
                )
            )

        if options.get("reset"):
            self.stdout.write("Resetting existing Robotics Lab pages and testimonials...")
            Testimonial.objects.all().delete()
            for hp in HomePage.objects.all():
                hp.delete()

        if HomePage.objects.exists():
            self.stdout.write(
                self.style.SUCCESS("Robotics Lab (Maadi) content already seeded. Use --reset to refresh.")
            )
            return

        self.stdout.write("Seeding Robotics Lab (Maadi) Wagtail CMS content...")

        root_page = Page.get_first_root_node()
        Page.objects.filter(depth=2).exclude(content_type__model="homepage").delete()
        root_page.refresh_from_db()

        home_page = HomePage(
            title="Robotics Lab (Maadi)",
            slug="home",
            hero_badge="FUN WITH ROBOTICS & PYTHON IN MAADI!",
            hero_title="Build Real Robots, Write Cool Python Code & Bring Ideas to Life!",
            hero_subtitle=(
                "Welcome to Robotics Lab Maadi! A fun, hands-on academy where kids & teens (Ages 7–18) "
                "build smartphone-controlled cars, smart locks, robotic arms, and Python games & AI—backed "
                "by our custom hardware prototyping studio."
            ),
            hero_primary_cta_text="Explore Robotics & Python Courses",
            hero_primary_cta_url="/courses",
            hero_secondary_cta_text="Hardware Prototyping Lab",
            hero_secondary_cta_url="/prototyping",
            hero_image_url="/images/gallery/hero-fun-robotics.jpg",
            mission_heading="Where Fun Meets Real Engineering in Maadi",
            mission_summary=(
                "<p>At Robotics Lab Maadi, kids don't just watch slides—every student wires real circuits, "
                "solders motors, writes Arduino C++ and Python code, and takes pride in robots they build with their own hands!</p>"
            ),
            stem_pillar_title="3 Robotics Levels + 3 Python Levels (Ages 7–18)",
            stem_pillar_description=(
                "Step-by-step 12-session levels! Start from your very first glowing LED or Python game in Level 1 "
                "all the way to IoT Robotic Arms and AI Computer Vision in Level 3."
            ),
            hardware_pillar_title="Custom Hardware R&D & Rapid Prototyping",
            hardware_pillar_description=(
                "Need a custom PCB, 3D-printed enclosure, or Arduino/STM32/ESP32 prototype? "
                "Our Maadi engineering team builds functional hardware for startups, graduation projects, and inventors."
            ),
            prototyping_capabilities=[
                (
                    "capability",
                    {
                        "title": "Custom PCB Design & Soldering",
                        "spec_tag": "Altium / KiCad • Multi-Layer",
                        "description": "Schematic capture, clean PCB layout, BOM sourcing, and in-house SMD/through-hole board assembly.",
                        "icon": "cpu",
                    },
                ),
                (
                    "capability",
                    {
                        "title": "3D Printing & Robot Chassis Fabrication",
                        "spec_tag": "FDM • SLA Resin • Laser Cut",
                        "description": "Custom mechanical brackets, robot arms, gears, and durable enclosures printed right in Maadi.",
                        "icon": "layers",
                    },
                ),
                (
                    "capability",
                    {
                        "title": "Arduino, ESP32 & Embedded Firmware",
                        "spec_tag": "C/C++ • Python • Bluetooth & IoT",
                        "description": "Reliable sensor integration, motor control, smartphone Bluetooth apps, and Wi-Fi IoT dashboards.",
                        "icon": "terminal",
                    },
                ),
            ],
        )
        root_page.add_child(instance=home_page)
        home_page.save_revision().publish()

        Site.objects.update_or_create(
            is_default_site=True,
            defaults={
                "hostname": "localhost",
                "port": 8000,
                "site_name": "Robotics Lab (Maadi)",
                "root_page": home_page,
            },
        )

        stats_data = [
            ("6 Levels", "Robotics & Python Tracks", "3 Robotics Levels + 3 Python Levels"),
            ("12 Sessions", "Hands-On Per Level", "Every student builds real projects in class"),
            ("100%", "Practical Building", "Real Arduino kits, sensors, motors & coding"),
            ("Small Groups", "Friendly Mentorship", "Personal attention for every child in Maadi"),
        ]
        for idx, (val, label, detail) in enumerate(stats_data):
            HomePageStat.objects.create(
                page=home_page,
                sort_order=idx,
                stat_value=val,
                stat_label=label,
                stat_detail=detail,
            )

        # =====================================================================
        # CourseIndexPage + 6 Courses (3 Official Robotics + 3 Matching Python)
        # =====================================================================
        course_index = CourseIndexPage(
            title="Robotics & Python Courses for Kids & Teens",
            slug="courses",
            subtitle=(
                "Search and explore our 3 progressive Robotics Levels and 3 Python Coding Levels at Robotics Lab Maadi. "
                "Easy to start for beginners, exciting for teen innovators!"
            ),
        )
        home_page.add_child(instance=course_index)
        course_index.save_revision().publish()

        courses_seed = [
            # ---------------- ROBOTICS LEVEL 1 ----------------
            {
                "track_category": "robotics",
                "level_badge": "Robotics • Level 1",
                "title": "Robotics Level 1: Smart Home & Bluetooth RC Robot Car",
                "slug": "robotics-level-1-arduino-bluetooth-car",
                "subtitle": "Electric Circuits, LEDs, Ambulance Siren, Soldering Motors & Android Bluetooth Car!",
                "age_group": "Ages 7-11",
                "skill_level": "Level 1 - Beginner",
                "duration": "12 Sessions",
                "session_format": "Weekly Hands-On Lab Session • Individual RL Level 1 Hardware Kit",
                "price": "Ask on WhatsApp",
                "hardware_kit": "Arduino UNO R3, 2WD 2-Floor Car Chassis, L298N H-Bridge, HC-05 Bluetooth, LDR, Potentiometer, Buzzer, 830-pt Breadboard & 20 LEDs",
                "coding_environment": "Arduino IDE (Easy C/C++), Serial Monitor & Android Bluetooth Controller App",
                "cover_image_url": "/images/gallery/hero-fun-robotics.jpg",
                "short_summary": "Our official Level 1 Robotics adventure! Kids learn real electronics from lighting their very first LED and building an ambulance siren to soldering motors, automating smart-home lights, and driving their own Android Bluetooth RC Robot Car!",
                "description": (
                    "<p>Welcome to <strong>Robotics Lab Maadi’s flagship Level 1 Curriculum</strong>! Designed for complete beginners, "
                    "this 12-session journey introduces young engineers to electricity, breadboards, Arduino coding, sensors, and motor control in a super fun, step-by-step way.</p>"
                    "<p>Each student works with the complete <strong>RL Level 1 Kit</strong> (Arduino UNO R3, 2WD two-floor chassis with speed encoder wheels, L298N dual H-bridge, HC-05 Bluetooth module, LDR sensor, buzzer, and LEDs) and finishes the course with a working smartphone-controlled RC car!</p>"
                ),
                "outcomes": [
                    "Understand electric circuits, breadboards, resistors, and safe hands-on wiring",
                    "Write Arduino code to control multiple LED patterns, buzzers, and keyboard Serial Monitor commands",
                    "Learn DC motor theory, real motor wire soldering, and L298N H-Bridge directional control",
                    "Use analog sensors (Potentiometer & LDR Light Sensor) and build Smart Home phone-controlled lighting",
                    "Assemble and code a complete 2WD Bluetooth RC Robot Car controlled from an Android smartphone!",
                ],
                "modules": [
                    (1, "Sessions 1–2", "Intro to Engineering, Robotics & First LEDs", "Discover what engineers and robots do, learn electric circuit basics on a breadboard, and write your own Arduino code to light 1, 2, and 3 LEDs.", "Build: Single & Multi-LED Flashing Circuits", "Engineering Basics, Breadboards, Digital Output"),
                    (2, "Sessions 3–4", "Ambulance Siren Project & Keyboard Control", "Code exciting multi-LED patterns, wire a 5V buzzer to build a real Ambulance Siren independently, and control LEDs live from computer keyboard keys!", "Build: Student-Built Ambulance Siren & Keyboard LED Controller", "Buzzer Tones, Serial Monitor Input, Pattern Loops"),
                    (3, "Sessions 5–6", "Motors Theory, Soldering & H-Bridge Maze Game", "Learn the difference between motors and engines, practice supervised motor wire soldering, connect the L298N H-Bridge, and code Forward, Backward, Left & Right to beat the Maze Game!", "Build: Soldered Dual-Motor H-Bridge Driver & Maze Challenge", "DC Motors, Soldering, L298N H-Bridge, 4-Way Motion"),
                    (4, "Sessions 7–8", "Building the Car Body & Potentiometer Dimmer", "Assemble the mechanical 2WD two-floor car chassis, mount and test the motors, and explore analog signals by dimming LEDs smoothly with a potentiometer knob.", "Build: Assembled 2WD Robot Chassis + Analog LED Dimmer", "Mechanical Assembly, Potentiometers, Analog PWM"),
                    (5, "Sessions 9–10", "LDR Automatic Light Sensor & Bluetooth Module", "Build an automatic streetlight using an LDR (Light Dependent Resistor), then wire the HC-05 Bluetooth module to control LEDs wirelessly from a smartphone!", "Build: Smart Automatic Night-Light & Phone-Controlled LEDs", "LDR Light Sensor, Wireless HC-05 Bluetooth, Serial Rx/Tx"),
                    (6, "Sessions 11–12", "Smart Home Automation & Full Bluetooth RC Car!", "Write Smart Home automation code, wire the full electronics onto your car chassis, and race your Android smartphone-controlled RC Robot Car!", "Capstone Build: Full Android Smartphone-Controlled RC Robot Car", "Smart Home Logic, Full System Integration, Final Robot Race"),
                ],
            },
            # ---------------- ROBOTICS LEVEL 2 ----------------
            {
                "track_category": "robotics",
                "level_badge": "Robotics • Level 2",
                "title": "Robotics Level 2: Smart Security, Ultrasonic Radar & LCD Systems",
                "slug": "robotics-level-2-sensors-smart-locks",
                "subtitle": "C++ Loops, Servo Motors, Ultrasonic Distance Radar, LCD Screens & Secret Knock Smart Lock!",
                "age_group": "Ages 9-14",
                "skill_level": "Level 2 - Intermediate",
                "duration": "12 Sessions",
                "session_format": "Weekly Hands-On Lab Session • Sensors, Servo & LCD Kit",
                "price": "Ask on WhatsApp",
                "hardware_kit": "Arduino UNO, 16x2 LCD Display, HC-SR04 Ultrasonic Sensor, Servo Motor, Potentiometer, Knock Sensor, Push Buttons & Bluetooth Lock",
                "coding_environment": "Arduino C/C++ (for/while Loops, Strings, Floats, Libraries & Schematics)",
                "cover_image_url": "/images/gallery/ultrasonic-breadboard.jpg",
                "short_summary": "Level up your robotics and coding! Students master C++ loops, user data types, servo robotics joints, ultrasonic distance radar, 16x2 LCD screens, Bluetooth door locks, and build a Secret Knock-Detecting Smart Lock!",
                "description": (
                    "<p>In <strong>Robotics Level 2</strong>, students go deeper into both C/C++ programming concepts and interactive smart-device engineering. "
                    "Instead of simple on/off circuits, kids learn how to read schematics, process strings and numbers from users, aim servo motors, measure distance with sound waves, and print live data on LCD screens.</p>"
                    "<p>The level culminates in two thrilling security builds: a <strong>Smartphone Bluetooth Door Lock</strong> and the famous <strong>Secret Knock-Detecting Safe Lock</strong>!</p>"
                ),
                "outcomes": [
                    "Master C/C++ programming structures: for loops, while loops, Strings, integers, and floats",
                    "Control precision Servo Motors smoothly using potentiometers and mapped angles",
                    "Measure real-time obstacle distance in centimeters using Ultrasonic (HC-SR04) sensors",
                    "Read circuit schematics and wire 16x2 LCD Displays to show custom messages and live sensor readings",
                    "Build both a Bluetooth Smartphone Door Lock and a Secret Knock-Detecting Smart Lock!",
                ],
                "modules": [
                    (1, "Sessions 1–2", "Power Coding: For Loops, Strings & User Input", "Write clean C++ code using for-loops to control 11+ LEDs effortlessly, handle text Strings, and take live user input from the Serial Monitor.", "Build: 11-LED Sequencer & Interactive Serial Command Console", "for Loops, Strings, Taking User Input"),
                    (2, "Sessions 3–4", "While Loops, Reading Data Types & Dimmable LEDs", "Master while-loops, read String/int/float values accurately, and build smooth PWM dimmable lighting circuits from real schematics.", "Build: Multi-Mode Smart Dimmer Lamp", "while Loops, int/float Parsing, Theoretical Schematics"),
                    (3, "Sessions 5–6", "Servo Motors & Potentiometer Robotic Joints", "Learn how robotic arms and steering mechanisms rotate to exact angles using Servo motors controlled by a hand dial potentiometer.", "Build: Knob-Controlled Precision Servo Dial & Gate Arm", "Servo Library, Angle Mapping (0°–180°), Analog ADC"),
                    (4, "Sessions 7–8", "Ultrasonic Distance Sensor & Radar Alarm", "Use high-frequency sound waves with the HC-SR04 Ultrasonic Sensor to measure object distance and trigger proximity alerts.", "Build: Ultrasonic Parking & Obstacle Distance Radar", "Speed of Sound Math, Trigger/Echo Pins, Distance Thresholds"),
                    (5, "Sessions 9–10", "16x2 LCD Display Wiring & Bluetooth Door Lock", "Follow LCD schematics to display custom text and live distance data on a 16x2 screen, then build a motorized Door Lock unlocked via Bluetooth!", "Build: LCD Dashboard + Smartphone Bluetooth Door Lock", "LiquidCrystal Library, LCD Schematics, Servo Latch"),
                    (6, "Sessions 11–12", "Capstone: Secret Knock-Detecting Door Lock!", "Combine vibration sensing, timing arrays, push-buttons, and servo locks to create a gadget that only unlocks when it hears your secret rhythm knock!", "Capstone Build: Secret Knock-Detecting Smart Door Lock", "Pattern Timing, Sensor Calibration, Full Security Prototype"),
                ],
            },
            # ---------------- ROBOTICS LEVEL 3 ----------------
            {
                "track_category": "robotics",
                "level_badge": "Robotics • Level 3",
                "title": "Robotics Level 3: IoT Smart Sensors & Multi-DOF Robotic Arm",
                "slug": "robotics-level-3-iot-robotic-arm",
                "subtitle": "RGB Mixing, LCD Climate Station, Internet PIR Security & Color-Sorting 6-DOF Robotic Arm!",
                "age_group": "Ages 11-17",
                "skill_level": "Level 3 - Advanced",
                "duration": "12 Sessions",
                "session_format": "Weekly Hands-On Lab Session • Advanced Mechatronics & IoT Kit",
                "price": "Ask on WhatsApp",
                "hardware_kit": "Multi-DOF Servo Robotic Arm, Arduino / IoT Wi-Fi Board, DHT Temp & Humidity Sensor, LCD Screen, PIR Motion Sensor & RGB/Color Modules",
                "coding_environment": "Advanced Arduino C++, Multi-Servo Coordination, IoT Alerts & Smartphone Arm App",
                "cover_image_url": "/images/gallery/student-lcd-lab.jpg",
                "short_summary": "Our advanced youth robotics level! Build digital temperature & humidity LCD weather stations, internet-connected PIR motion alarms, and assemble & program a smartphone-controlled Color-Sorting Robotic Arm!",
                "description": (
                    "<p><strong>Robotics Level 3</strong> turns young makers into true mechatronics and IoT innovators! "
                    "Students combine environmental sensors, internet-connected security detectors, and multi-joint mechanical assemblies.</p>"
                    "<p>In the second half of the course, students assemble and wire a <strong>Multi-DOF Industrial-Style Robotic Arm</strong> capable of both smartphone joystick control and automated color-sorting pick-and-place missions!</p>"
                ),
                "outcomes": [
                    "Generate millions of custom colors using 3-channel PWM RGB LED mixing",
                    "Build a real-time Digital Temperature & Humidity Weather Station with live LCD readout",
                    "Engineer smart security systems using PIR infrared motion sensors (local & Internet IoT versions)",
                    "Assemble mechanical links, grippers, and multi-axis servos for a multi-DOF Robotic Arm",
                    "Program smartphone robotic arm control and automated Color-Sorting pick-and-place routines!",
                ],
                "modules": [
                    (1, "Sessions 1–2", "RGB Color Mixing & Multi-Channel PWM", "Blend red, green, and blue PWM channels to create custom mood lighting, status indicators, and smooth color transitions.", "Build: Programmable RGB Smart Mood & Signal Lamp", "3-Channel PWM, Color Mixing Math, Custom Functions"),
                    (2, "Sessions 3–4", "Temperature & Humidity Station with LCD Screen", "Wire digital climate sensors and 16x2 LCD screens to monitor room temperature and humidity with automatic fan/heat alerts.", "Build: Live LCD Digital Weather & Lab Climate Monitor", "DHT Sensor Protocol, Real-Time LCD Formatting, Heat Alerts"),
                    (3, "Sessions 5–6", "PIR Motion Security & Internet IoT Intruder Alarm", "Detect human movement with Passive Infrared (PIR) sensors and upgrade your alarm to an Internet-connected smart notification node!", "Build: Smart Home PIR Intruder Alarm (Local + Internet Version)", "Infrared Motion Detection, IoT Connectivity, State Triggers"),
                    (4, "Sessions 7–8", "Multi-DOF Robotic Arm Mechanical Assembly", "Construct a multi-degree-of-freedom robotic arm—base waist, shoulder, elbow, wrist, and mechanical claw gripper—and calibrate servo centers.", "Build: Assembled Multi-Axis Servo Robotic Arm", "Degrees of Freedom (DOF), Torque Balance, Servo Calibration"),
                    (5, "Sessions 9–10", "Smartphone-Controlled Pick & Place Robot Arm", "Connect wireless Bluetooth/Wi-Fi control to command every joint of your robotic arm smoothly from a smartphone slider interface.", "Build: Smartphone-Controlled Pick-and-Place Robot Arm", "Multi-Servo Smooth Sweep, Serial Packet Parsing, Gripper Control"),
                    (6, "Sessions 11–12", "Capstone: Automated Color-Sorting Robotic Arm!", "Integrate color detection with memorized joint trajectories so your robotic arm automatically picks objects and sorts them by color!", "Capstone Build: Autonomous Color-Sorting Industrial Robot Arm", "Color Sensing, Motion Sequences, Autonomous Pick-and-Place"),
                ],
            },
            # ---------------- PYTHON LEVEL 1 ----------------
            {
                "track_category": "python",
                "level_badge": "Python • Level 1",
                "title": "Python Level 1: Junior Coders, Logic Puzzles & Mini-Games",
                "slug": "python-level-1-kids-coding-foundations",
                "subtitle": "Variables, Loops, Lists Problem-Solving, Colorful Turtle Art & Fun Python Mini-Games!",
                "age_group": "Ages 8-12",
                "skill_level": "Level 1 - Beginner",
                "duration": "12 Sessions",
                "session_format": "Weekly Hands-On Coding Lab • Fun Problem Solving & Mini-Games",
                "price": "Ask on WhatsApp",
                "hardware_kit": "Laptop / PC Lab Workstation + Visual Python Handouts & Challenge Cards",
                "coding_environment": "Python 3, Thonny / VS Code, Python Turtle Graphics & Interactive Console",
                "cover_image_url": "/images/gallery/junior-coding-kids.jpg",
                "short_summary": "The friendliest way to start real text coding! Kids master Python step-by-step through colorful Turtle drawings, interactive stories, Lists problem-solving challenges, and exciting mini-games.",
                "description": (
                    "<p>Modeled directly alongside our 12-session Robotics Level 1 structure, <strong>Python Level 1</strong> transitions kids smoothly into writing real Python—the world’s #1 language for AI, games, and robotics!</p>"
                    "<p>Every single session includes fun visual output, hands-on coding puzzles (including structured Python Lists problem solving), and playable games kids love showing their parents.</p>"
                ),
                "outcomes": [
                    "Write real Python 3 programs confidently using variables, math, strings, and user input()",
                    "Build smart decision-making programs with if, elif, and else logic",
                    "Draw colorful geometric patterns and animations using loops and Python Turtle graphics",
                    "Solve real coding challenges using Python Lists, indexing, sorting, and functions",
                    "Design and present a complete playable Python Quiz & Arcade Mini-Game!",
                ],
                "modules": [
                    (1, "Sessions 1–2", "Hello Python! Variables, Chatbots & Mad-Libs", "Meet Python, print cool ASCII art, store numbers and text in variables, and build a talking chatbot that asks your name and hobbies!", "Project: Interactive Talking Robot Chatbot & Story Maker", "print(), input(), Variables, Strings & Numbers"),
                    (2, "Sessions 3–4", "Smart Decisions: If / Else & Trivia Quiz Game", "Teach your code how to think and compare answers using if, elif, and else—with live score tracking!", "Project: Multi-Level Science & Space Quiz Game", "Booleans, Comparisons, if / elif / else, Score Counters"),
                    (3, "Sessions 5–6", "Loops Superpower & Colorful Turtle Graphics", "Repeat actions effortlessly with for and while loops while commanding a robotic Turtle pen to draw stars, spirals, and race tracks!", "Project: Rainbow Spirograph Artist & Turtle Race Game", "for Loops, while Loops, range(), Turtle Coordinates"),
                    (4, "Sessions 7–8", "Python Lists & Problem-Solving Challenges", "Store backpacks of items, high scores, and secret codes inside Python Lists—solving fun step-by-step list puzzles!", "Project: Smart Inventory Manager & List Puzzle Solver", "Python Lists, Indexing, append/pop, Sorting & Loops"),
                    (5, "Sessions 9–10", "Functions, Randomness & Secret Number Arcade", "Organize code into reusable Functions and use Python's random module to build classic arcade challenges.", "Project: Rock-Paper-Scissors vs. Computer & Mystery Number Game", "def Functions, Parameters, random Module, Game Replay Loops"),
                    (6, "Sessions 11–12", "Capstone: Build Your Own Python Mini-Game!", "Combine loops, lists, functions, and Turtle graphics to design, polish, and demo your own original game on Demo Day!", "Capstone Project: Student-Designed Python Adventure / Turtle Game", "Game Design, Debugging Skills, Live Student Presentation"),
                ],
            },
            # ---------------- PYTHON LEVEL 2 ----------------
            {
                "track_category": "python",
                "level_badge": "Python • Level 2",
                "title": "Python Level 2: 2D Game Development, OOP & Desktop Apps",
                "slug": "python-level-2-game-dev-oop",
                "subtitle": "Pygame 2D Arcade Games, Kid-Friendly Classes (OOP), Dictionaries & Tkinter Desktop Apps!",
                "age_group": "Ages 10-15",
                "skill_level": "Level 2 - Intermediate",
                "duration": "12 Sessions",
                "session_format": "Weekly Hands-On Coding Lab • Build Desktop Apps & 2D Video Games",
                "price": "Ask on WhatsApp",
                "hardware_kit": "Laptop / PC Lab Workstation + Custom 2D Game Sprites & Sound Pack",
                "coding_environment": "Python 3, VS Code, Pygame / Pygame Zero & Tkinter GUI Toolkit",
                "cover_image_url": "/images/gallery/pair-programming-arduino.jpg",
                "short_summary": "Move from console scripts to real 2D video games and windowed desktop apps! Students learn Dictionaries, Object-Oriented Programming (Classes), Tkinter GUIs, and Pygame sprites & physics.",
                "description": (
                    "<p><strong>Python Level 2</strong> empowers kids and teens who know Python basics to build real graphical software! "
                    "Students learn how professional developers structure larger programs using Dictionaries, files, and Object-Oriented Programming (creating blueprints for Spaceships, Robots, and Coins).</p>"
                    "<p>By Session 12, every student builds both a windowed desktop utility app and their own 60-FPS 2D Pygame arcade game with sound effects and high-score saving!</p>"
                ),
                "outcomes": [
                    "Use Python Dictionaries and JSON/text files to save player profiles and permanent high scores",
                    "Understand Object-Oriented Programming (Classes & Objects) in an intuitive, game-focused way",
                    "Build real windowed Desktop GUI applications with buttons, inputs, and themes using Tkinter",
                    "Master 2D game loops, keyboard/mouse movement, animated sprites, and collision detection in Pygame",
                    "Ship a complete 2D Arcade Game with levels, sound effects, health bars, and scoreboards!",
                ],
                "modules": [
                    (1, "Sessions 1–2", "Dictionaries, Secret Ciphers & Saving High Scores", "Map keys to values with Dictionaries, build a Caesar secret message encoder, and save data permanently to files.", "Project: Secret Code Cipher & Persistent Leaderboard", "Dictionaries, File Read/Write, Error Handling"),
                    (2, "Sessions 3–4", "Object-Oriented Programming (OOP) for Young Makers", "Create custom Python Classes for Robot Heroes, Cars, and Monsters—giving each object its own attributes and superpowers!", "Project: Battle-Bots Arena Simulator Using Classes", "Classes, __init__, Methods, Inheritance Made Simple"),
                    (3, "Sessions 5–6", "Graphical Desktop Apps with Tkinter GUI", "Design clickable desktop windows with buttons, labels, color pickers, and input boxes.", "Project: Smart Study Timer &Graphical Unit Converter App", "Tkinter Windows, Event Callbacks, Grid/Pack Layouts"),
                    (4, "Sessions 7–8", "Welcome to Pygame: 2D Worlds, Sprites & Controls", "Open a 60-FPS game window, load custom character art, and code smooth 8-direction keyboard movement.", "Project: Smooth Spaceship / Robot Explorer Stage", "60-FPS Game Loop, RGB Surfaces, Keyboard State"),
                    (5, "Sessions 9–10", "Collisions, Lasers, Sound Effects & Power-Ups", "Add bounding-box collision physics, collectible coins, enemy waves, laser beams, and arcade sound effects!", "Project: Coin Collector & Meteor Dodge Engine", "Rect Collisions, Sprite Lists, Audio Mixer, Health Bars"),
                    (6, "Sessions 11–12", "Capstone: Full 2D Space Defender / Robot Maze Game!", "Design custom levels, start/game-over screens, boss challenges, and present your playable 2D video game!", "Capstone Project: Complete Multi-Level 2D Pygame Video Game", "Game State Screens, Level Balancing, Demo Showcase"),
                ],
            },
            # ---------------- PYTHON LEVEL 3 ----------------
            {
                "track_category": "python",
                "level_badge": "Python • Level 3",
                "title": "Python Level 3: AI, Computer Vision & Python-for-Robotics",
                "slug": "python-level-3-ai-vision-robotics",
                "subtitle": "OpenCV Camera Vision, Hand-Gesture Tracking, Smart AI & Controlling Arduino Robots with Python!",
                "age_group": "Ages 12-18",
                "skill_level": "Level 3 - Advanced",
                "duration": "12 Sessions",
                "session_format": "Weekly Hands-On Lab • Connect Python AI Directly to Real Hardware!",
                "price": "Ask on WhatsApp",
                "hardware_kit": "Webcam + Arduino UNO / Servo & LED Hardware Bridge Kit",
                "coding_environment": "Python 3, OpenCV, MediaPipe Hand Tracking, PySerial, Requests & AI Libraries",
                "cover_image_url": "/images/gallery/arduino-code-screen.jpg",
                "short_summary": "Where Python meets AI and Robotics! Teens connect Python to live web APIs, track faces, colors, and hand gestures on camera with OpenCV, and command real Arduino motors & LEDs using AI!",
                "description": (
                    "<p><strong>Python Level 3</strong> brings our two worlds—<strong>Python Coding</strong> and <strong>Robotics Lab Hardware</strong>—together in one unforgettable teen innovation track!</p>"
                    "<p>Students write Python scripts that fetch live data from the internet, see through a webcam using <strong>OpenCV & Hand-Landmark AI</strong>, and send live serial commands over USB to move physical Arduino servos, LEDs, and robot mechanisms when they wave their hand!</p>"
                ),
                "outcomes": [
                    "Connect Python to live internet REST APIs and parse JSON data for smart dashboards",
                    "Bridge Python and Arduino hardware using PySerial to control physical LEDs, buzzers, and servo motors",
                    "Process live webcam video streams with OpenCV to detect colors, shapes, and motion",
                    "Use AI Face & Hand-Landmark tracking to recognize finger counts and hand gestures in real time",
                    "Build an AI Vision-Controlled Hardware Capstone (control real robot actions with camera gestures)!",
                ],
                "modules": [
                    (1, "Sessions 1–2", "Live Web APIs, JSON & Smart Data Dashboards", "Write Python code that talks to live internet APIs—fetching Cairo weather, ISS satellite location, and smart facts.", "Project: Live Space & Cairo Weather Desktop Tracker", "HTTP Requests, JSON Parsing, Data Visualization"),
                    (2, "Sessions 3–4", "Python + Arduino Bridge (PySerial Hardware Control)", "Link Python directly to an Arduino board over USB so Python buttons and scripts light real LEDs and sweep servo motors!", "Build: Python Desktop Control Panel for Real Arduino Hardware", "PySerial, Baud Rates, Packet Commands, Hardware Sync"),
                    (3, "Sessions 5–6", "Computer Vision with OpenCV: Teaching Computers to See", "Capture live webcam frames in Python, filter HSV colors, draw target boxes, and track colored objects moving on camera.", "Project: Live Color-Tracking Camera Radar", "OpenCV VideoCapture, NumPy Arrays, HSV Color Masks"),
                    (4, "Sessions 7–8", "AI Face & Hand-Gesture Recognition", "Use real-time AI landmark models to count raised fingers and detect hand gestures at 30 FPS!", "Project: Touchless Hand-Gesture Volume & Screen Controller", "MediaPipe / AI Landmarks, Finger Counting Math, FPS Overlay"),
                    (5, "Sessions 9–10", "Smart Classifiers & Voice/AI Assistant Logic", "Combine speech/text commands and simple machine-learning classification rules to build an interactive AI lab assistant.", "Project: Smart Voice & Vision Desk Assistant", "Rule & ML Classification, Automation Pipelines"),
                    (6, "Sessions 11–12", "Capstone: AI Camera-Controlled Arduino Robot!", "Hold up 1, 2, or 3 fingers—or track an object on camera—to command real Arduino servos, locks, or robot wheels live!", "Capstone Build: AI Hand-Gesture Controlled Arduino Robot", "Vision-to-Hardware Pipeline, Real-Time Integration, Demo Day"),
                ],
            },
        ]

        for c_data in courses_seed:
            modules = c_data.pop("modules")
            outcomes = c_data.pop("outcomes", [])
            course_page = CoursePage(
                **c_data,
                learning_outcomes=[("outcome", item) for item in outcomes],
            )
            course_index.add_child(instance=course_page)
            course_page.save_revision().publish()
            for idx, (wk_num, wk_lbl, mod_title, summary, build, concepts) in enumerate(modules):
                CourseSyllabusModule.objects.create(
                    page=course_page,
                    sort_order=idx,
                    week_number=wk_num,
                    week_label=wk_lbl,
                    title=mod_title,
                    lesson_summary=summary,
                    hands_on_build=build,
                    key_concepts=concepts,
                )

        # PrototypingPage
        proto_page = PrototypingPage(
            title="Hardware Development & Rapid Prototyping",
            slug="prototyping",
        )
        home_page.add_child(instance=proto_page)
        proto_page.save_revision().publish()

        services_seed = [
            (
                "PCB-01",
                "Custom PCB Design, Layout & Soldering Assembly",
                "Full electronic hardware engineering from schematic capture to multi-layer PCB layout, DFM checks, and in-house assembly.",
                "Altium Designer & KiCad 8 • 2 to 8 Layers • Sensor, Motor Driver & IoT Boards",
                "Schematics, Gerber Files, Bill of Materials (BOM), Assembled & Tested PCBs",
                "5–10 Business Days",
                "cpu",
            ),
            (
                "FAB-02",
                "3D Printing & Custom Robot Parts (FDM & SLA)",
                "Rapid 3D printing for custom robot chassis, gears, brackets, graduation projects, and durable electronics enclosures.",
                "PLA-Pro, PETG, Carbon-Fiber, TPU & Smooth Engineering Resins",
                "Precision 3D-Printed Parts, Post-Processing & Threaded Inserts",
                "24–72 Hours",
                "layers",
            ),
            (
                "EMB-03",
                "Arduino, ESP32 & STM32 Firmware Development",
                "Clean, reliable embedded C/C++ and Python code for microcontrollers, wireless Bluetooth/Wi-Fi apps, and industrial sensors.",
                "Arduino, ESP32, STM32, Raspberry Pi • Bluetooth, Wi-Fi, MQTT, LoRa",
                "Documented Source Code, Wiring Diagrams & Live Hardware Testing",
                "1–2 Weeks",
                "terminal",
            ),
            (
                "CAD-04",
                "3D CAD Mechanical Modeling & Enclosures",
                "3D SolidWorks & Fusion 360 design for custom mechanical linkages, robotic arms, laser-cut acrylic, and product housings.",
                "SolidWorks & Fusion 360 • Ready for 3D Printing, Laser Cutting & CNC",
                "3D STEP / STL Files, 2D Drawings & Fit-Tested Prototypes",
                "3–7 Business Days",
                "box",
            ),
        ]
        for idx, (code, title, summary, caps, deliv, turn, icon) in enumerate(services_seed):
            PrototypingServiceItem.objects.create(
                page=proto_page,
                sort_order=idx,
                service_code=code,
                title=title,
                summary=summary,
                technical_capabilities=caps,
                deliverables=deliv,
                typical_turnaround=turn,
                icon_name=icon,
            )

        steps_seed = [
            (1, "Share Your Idea", "Tell us what your device or graduation/startup project needs to do over WhatsApp or at our Maadi lab.", "Clear System Plan & Parts List"),
            (2, "Circuit & 3D CAD Design", "We design both the electronic schematic/PCB and the 3D mechanical body so everything fits cleanly.", "PCB Layout + 3D CAD Model"),
            (3, "3D Print & Electronics Build", "We 3D print the body, solder and wire the electronics, and power-test every sensor and motor.", "Working Physical Prototype"),
            (4, "Code Testing & Handover", "We upload and test the firmware with you in Maadi and hand over your prototype + all design files.", "Tested Hardware + Full Files"),
        ]
        for idx, (num, title, desc, out) in enumerate(steps_seed):
            PrototypingProcessStep.objects.create(
                page=proto_page,
                sort_order=idx,
                step_number=num,
                phase_title=title,
                description=desc,
                key_output=out,
            )

        portfolio_seed = [
            (
                "Bluetooth Smartphone-Controlled 2WD & 4WD Robotics Kits",
                "STEM Education & Custom Kits (Maadi)",
                "Needed a durable, kid-safe, easy-to-assemble Arduino robot car platform with reliable Android Bluetooth control.",
                "Designed modular 2-floor acrylic chassis kits paired with L298N motor drivers, speed encoders, HC-05 Bluetooth, and ultrasonic mounts.",
                "Arduino UNO R3, L298N Dual H-Bridge, HC-05 Bluetooth, Ultrasonic Radar",
                "/images/gallery/hero-fun-robotics.jpg",
            ),
            (
                "Multi-Sensor Ultrasonic & LCD Smart Lab Bench Trainer",
                "Interactive Electronics & Security Prototyping",
                "Required a compact breadboard-to-PCB prototyping rig combining distance radar, analog dimming, and live 16x2 LCD feedback.",
                "Built an integrated Arduino sensor array featuring HC-SR04 ultrasonic ranging, potentiometer calibration, and live LCD telemetry.",
                "Arduino UNO, HC-SR04 Ultrasonic, 16x2 LCD, Analog Potentiometer",
                "/images/gallery/ultrasonic-breadboard.jpg",
            ),
        ]
        for idx, (title, ind, chal, sol, tech, img_url) in enumerate(portfolio_seed):
            CompletedHardwareProject.objects.create(
                page=proto_page,
                sort_order=idx,
                title=title,
                client_industry=ind,
                challenge=chal,
                solution=sol,
                technologies_used=tech,
                image_url=img_url,
            )

        # =====================================================================
        # ProjectIndexPage & Authentic Robotics Lab Maadi Student Builds
        # =====================================================================
        project_index = ProjectIndexPage(
            title="Maadi Student Builds & Photo Gallery",
            slug="projects",
            subtitle=(
                "See real robots, Bluetooth cars, smart locks, and circuits built by our awesome kids & teens right here at Robotics Lab Maadi!"
            ),
        )
        home_page.add_child(instance=project_index)
        project_index.save_revision().publish()

        projects_seed = [
            {
                "title": "Android Smartphone Bluetooth RC Robot Cars",
                "slug": "android-bluetooth-rc-robot-cars",
                "project_category": "student_build",
                "award_title": "Level 1 Finale Build — 100% Built & Coded by Students!",
                "competition_name": "Robotics Lab Maadi — Level 1 Showcase",
                "age_or_track": "Ages 7–12 • Robotics Level 1",
                "mcu_platform": "Arduino UNO R3 + HC-05 Bluetooth Module",
                "sensors_and_actuators": "L298N Dual H-Bridge, 2x Geared DC Motors, LDR Light Sensor & Horn Buzzer",
                "fabrication_tech": "2-Floor Laser-Cut Red Chassis, Soldered Motor Leads & Caster Wheel",
                "video_embed_url": "",
                "cover_image_url": "/images/gallery/bluetooth-cars-team.jpg",
                "short_summary": "Our Level 1 champions proudly showing off the custom 2WD Bluetooth Robot Cars they assembled, soldered, wired, and programmed to drive from Android phones!",
                "description": (
                    "<p>At the end of <strong>Robotics Level 1</strong>, every student builds their own complete two-floor robot car from scratch—bolting the chassis, soldering motor wires, connecting the L298N H-Bridge, and pairing an HC-05 Bluetooth module with a smartphone controller app!</p>"
                ),
                "gallery": [
                    ("/images/gallery/bluetooth-cars-team.jpg", "Level 1 team celebrating with three completed smartphone-controlled Bluetooth robot cars!"),
                    ("/images/gallery/student-proud-chassis.jpg", "Young engineer proudly holding his newly assembled red 2WD robot chassis"),
                    ("/images/gallery/student-peace-robot.jpg", "Peace sign after mounting the caster wheel and 2-floor deck!"),
                    ("/images/gallery/hbridge-wiring-teen.jpg", "Wiring the L298N H-Bridge motor driver to the yellow geared motors"),
                ],
                "team": [
                    ("Robotics Level 1 Squad", "Chassis Assembly, Soldering & Arduino Coding", "Maadi Heroes"),
                ],
            },
            {
                "title": "Ultrasonic Distance Radar & 16x2 LCD Smart Console",
                "slug": "ultrasonic-radar-lcd-smart-console",
                "project_category": "student_build",
                "award_title": "Featured Level 2 Smart Sensor Build",
                "competition_name": "Robotics Lab Maadi — Level 2 Showcase",
                "age_or_track": "Ages 9–14 • Robotics Level 2",
                "mcu_platform": "Arduino UNO + LiquidCrystal 16x2 Display",
                "sensors_and_actuators": "HC-SR04 Ultrasonic Sensor, 10k Potentiometer, Status LEDs & Buzzer",
                "fabrication_tech": "830-Point Breadboard Prototyping with Color-Coded Jumper Harness",
                "video_embed_url": "",
                "cover_image_url": "/images/gallery/ultrasonic-breadboard.jpg",
                "short_summary": "An interactive ultrasonic distance radar and LCD readout circuit wired pin-by-pin from schematics by our Level 2 students in Maadi.",
                "description": (
                    "<p>Built during <strong>Robotics Level 2</strong>, this smart console measures exact distance to nearby objects using ultrasonic sound pulses, adjusts screen contrast via a potentiometer, and displays live centimeter readings on a 16x2 LCD!</p>"
                ),
                "gallery": [
                    ("/images/gallery/ultrasonic-breadboard.jpg", "Close-up of student-wired HC-SR04 ultrasonic sensor, potentiometer, and LCD display"),
                    ("/images/gallery/student-lcd-lab.jpg", "Testing live LCD output in front of the Robotics Lab Maadi workstation"),
                    ("/images/gallery/arduino-code-screen.jpg", "Writing analogRead() and map() C++ code in the Arduino IDE"),
                ],
                "team": [
                    ("Robotics Level 2 Explorers", "Circuit Schematics, Ultrasonic Math & LCD Coding", "Ages 9–14"),
                ],
            },
            {
                "title": "Hands-On Lab Teamwork & Breadboard Prototyping",
                "slug": "maadi-collaborative-robotics-lab-builds",
                "project_category": "competition_award",
                "award_title": "Weekly Best Teamwork & Circuit Debugging",
                "competition_name": "Robotics Lab Maadi Classroom Gallery",
                "age_or_track": "Ages 7–15 • Maadi Weekend & Summer Batches",
                "mcu_platform": "Arduino UNO + Multi-LED & Sensor Kits",
                "sensors_and_actuators": "Push Buttons, Pull-Up Resistors, Buzzers, Servos & DC Motors",
                "fabrication_tech": "Hands-On Breadboard Wiring & Mechanical Screwdriver Assembly",
                "video_embed_url": "",
                "cover_image_url": "/images/gallery/students-thumbs-up-lab.jpg",
                "short_summary": "Inside our bright, friendly Maadi classroom where kids collaborate in small groups, debug C++ code together, and celebrate every working circuit!",
                "description": (
                    "<p>Learning engineering is best with friends and supportive mentors! At Robotics Lab Maadi, small groups ensure every child gets hands-on guidance, builds confidence, and loves STEM.</p>"
                ),
                "gallery": [
                    ("/images/gallery/students-thumbs-up-lab.jpg", "Thumbs up from our Maadi young engineers during robot car & breadboard testing!"),
                    ("/images/gallery/maadi-team-selfie.jpg", "Instructors and students smiling together with their finished Arduino circuits"),
                    ("/images/gallery/chassis-assembly-class.jpg", "Focused mechanical assembly session building 2WD robot frames"),
                    ("/images/gallery/pair-programming-arduino.jpg", "Students collaborating on Arduino code and circuit testing"),
                ],
                "team": [
                    ("Maadi Lab Cohorts", "Electronics, Coding & Mechanical Assembly", "Ages 7–15"),
                ],
            },
        ]

        for p_data in projects_seed:
            gallery = p_data.pop("gallery")
            team = p_data.pop("team")
            project_page = ProjectPage(**p_data)
            project_index.add_child(instance=project_page)
            project_page.save_revision().publish()

            for idx, (img_url, cap) in enumerate(gallery):
                ProjectGalleryItem.objects.create(
                    page=project_page,
                    sort_order=idx,
                    image_url=img_url,
                    caption=cap,
                    alt_text=cap,
                )
            for idx, (m_name, m_role, m_age) in enumerate(team):
                ProjectTeamMember.objects.create(
                    page=project_page,
                    sort_order=idx,
                    member_name=m_name,
                    role=m_role,
                    age_or_division=m_age,
                )

        # AboutPage
        about_page = AboutPage(
            title="About Robotics Lab Maadi",
            slug="about",
            subtitle=(
                "A welcoming, hands-on STEM & Robotics center in Maadi where kids and teens fall in love with engineering, Arduino robotics, and Python coding!"
            ),
        )
        home_page.add_child(instance=about_page)
        about_page.save_revision().publish()

        zones_seed = [
            (
                "Kids Robotics & Coding Classroom",
                "Bright, friendly collaborative tables where small groups of students wire breadboards, assemble robot cars, and write Arduino & Python code.",
                "Individual RL Hardware Kits, Laptops, Screwdrivers, Soldering Tools & Demo Mats",
                "/images/gallery/students-thumbs-up-lab.jpg",
            ),
            (
                "Sensors, LCD & Smart Projects Bench",
                "Dedicated testing station for Level 2 & Level 3 projects including ultrasonic radars, secret knock locks, climate monitors, and robotic arms.",
                "Ultrasonic & PIR Sensors, 16x2 LCDs, Servo Motors, Multimeters & Power Supplies",
                "/images/gallery/ultrasonic-breadboard.jpg",
            ),
            (
                "Custom Hardware & 3D Prototyping Corner",
                "Where our engineers design PCBs, 3D print custom robot parts, and help teens and startups turn inventions into real prototypes.",
                "3D Printers, Soldering & Rework Station, KiCad/Altium PCB Design & CAD Tools",
                "/images/gallery/hero-fun-robotics.jpg",
            ),
        ]
        for idx, (z_name, z_desc, z_eq, z_img) in enumerate(zones_seed):
            AboutLabZone.objects.create(
                page=about_page,
                sort_order=idx,
                zone_name=z_name,
                description=z_desc,
                key_equipment=z_eq,
                image_url=z_img,
            )

        team_seed = [
            (
                "Robotics Lab Maadi Instructors",
                "Passionate Mechatronics & Coding Mentors",
                "Hands-On Youth STEM Education • Arduino & Python Specialists",
                "Our friendly engineering instructors guide every child step-by-step—making complex electronics, soldering, and Python coding safe, exciting, and easy to understand!",
                "/images/gallery/maadi-team-selfie.jpg",
            ),
        ]
        for idx, (name, role, spec, bio, av) in enumerate(team_seed):
            AboutTeamMember.objects.create(
                page=about_page,
                sort_order=idx,
                name=name,
                role=role,
                specialty=spec,
                bio=bio,
                avatar_url=av,
            )

        # FAQPage
        faq_page = FAQPage(title="Frequently Asked Questions", slug="faq")
        home_page.add_child(instance=faq_page)
        faq_page.save_revision().publish()

        faqs_seed = [
            (
                "Kids & Teens Courses",
                "Should my child start with Robotics Level 1 or Python Level 1?",
                "Both are beginner-friendly with zero prior experience needed! If your child loves building physical gadgets, wiring LEDs, and driving a Bluetooth car, start with Robotics Level 1. If they love games, puzzles, and computer coding, start with Python Level 1—many of our Maadi students take both!",
            ),
            (
                "Kids & Teens Courses",
                "How many sessions is each level, and what do students build?",
                "Each level (Robotics Levels 1, 2, 3 and Python Levels 1, 2, 3) is 12 hands-on sessions. In Robotics Level 1 they build an Ambulance Siren, Smart Home lights, and a Bluetooth RC Car; in Level 2 an Ultrasonic Radar & Secret Knock Lock; and in Level 3 an IoT Weather Station & Color-Sorting Robotic Arm!",
            ),
            (
                "Kids & Teens Courses",
                "Does each student get their own robotics components kit?",
                "Yes! Every student works hands-on with our RL Robotics Kit (Arduino UNO, breadboard, motors, H-Bridge, Bluetooth module, sensors, and chassis) so they build and wire everything themselves.",
            ),
            (
                "Booking & Pricing",
                "How do I book a class or ask about the next starting group in Maadi?",
                "Click any 'Book on WhatsApp' button on the site or visit our Facebook page (facebook.com/RoboticsLabMaadi) to message us directly—we'll help pick the right age group and schedule for your child!",
            ),
            (
                "Hardware Prototyping",
                "Do you also build custom hardware prototypes and graduation/startup projects?",
                "Yes! Alongside our kids & teens courses, our engineering team offers custom PCB design, 3D printing, CAD enclosures, and Arduino/ESP32/STM32 prototyping in Maadi.",
            ),
        ]
        for idx, (cat, q, a) in enumerate(faqs_seed):
            FAQItem.objects.create(
                page=faq_page,
                sort_order=idx,
                category=cat,
                question=q,
                answer=a,
            )

        # ContactPage (with exact https://www.facebook.com/RoboticsLabMaadi link!)
        contact_page = ContactPage(
            title="Contact & Visit Robotics Lab Maadi",
            slug="contact",
            facebook_handle="RoboticsLabMaadi",
            facebook_url="https://www.facebook.com/RoboticsLabMaadi",
            instagram_handle="Robotics_lab_maadi",
            instagram_url="https://www.instagram.com/Robotics_lab_maadi",
        )
        home_page.add_child(instance=contact_page)
        contact_page.save_revision().publish()

        # Testimonials (is_approved=True)
        testimonials_seed = [
            (
                "Proud Maadi Parent",
                "Parent of 9yo Student — Robotics Level 1",
                "stem_kids",
                "My son came home beaming with pride holding the Bluetooth RC car he wired and coded himself! The instructors at Robotics Lab Maadi are so patient, encouraging, and great with kids.",
                5,
                "Robotics Level 1: Bluetooth RC Car",
            ),
            (
                "Parent of 11yo & 13yo Students",
                "Robotics Level 2 & Python Level 1",
                "stem_kids",
                "Both my kids wait all week for their session! They learned real C++ loops, LCD wiring, and Python coding without ever feeling overwhelmed—it's fun, safe, and truly educational.",
                5,
                "Robotics Level 2 & Python Level 1",
            ),
            (
                "Engineering Startup Client",
                "Hardware Prototyping & 3D Printing",
                "prototyping",
                "Fast, helpful, and super knowledgeable team in Maadi. They helped us turn our sensor circuit and 3D enclosure into a clean working prototype right on schedule.",
                5,
                "Custom Arduino/ESP32 & 3D Prototype",
            ),
        ]
        for author, role, cat, quote, rating, prog in testimonials_seed:
            Testimonial.objects.create(
                author_name=author,
                role=role,
                category=cat,
                quote=quote,
                rating=rating,
                project_or_course=prog,
                is_approved=True,
            )

        self.stdout.write(
            self.style.SUCCESS("Successfully seeded Robotics Lab (Maadi) with 3 Robotics + 3 Python courses and authentic gallery photos!")
        )
