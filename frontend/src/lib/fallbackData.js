/**
 * Complete fallback & gallery dataset mirroring the seeded Wagtail CMS content
 * for Robotics Lab (Maadi) — featuring 3 Official Robotics Levels, 3 Python Levels,
 * and authentic Maadi classroom photos.
 */

export const GALLERY_PHOTOS = [
  {
    id: 'g1',
    url: '/images/gallery/hero-fun-robotics.jpg',
    title: 'Fun With Robotics — 2WD Arduino Ultrasonic Car',
    category: 'robots',
    tag: 'Robotics Kit',
    description: 'Our signature 2WD Arduino robot car with ultrasonic eyes and yellow geared wheels.',
  },
  {
    id: 'g2',
    url: '/images/gallery/students-thumbs-up-lab.jpg',
    title: 'Thumbs Up in Our Maadi Robotics Classroom!',
    category: 'kids',
    tag: 'Maadi Classroom',
    description: 'Young engineers testing breadboards, glowing LEDs, and robot chassis together.',
  },
  {
    id: 'g3',
    url: '/images/gallery/student-proud-chassis.jpg',
    title: 'Proud Builder With His Red 2WD Robot Chassis',
    category: 'kids',
    tag: 'Level 1 Build',
    description: 'Nothing beats the smile of assembling your very first robot body by hand!',
  },
  {
    id: 'g4',
    url: '/images/gallery/bluetooth-cars-team.jpg',
    title: '3 Completed Smartphone Bluetooth RC Cars!',
    category: 'robots',
    tag: 'Level 1 Finale',
    description: 'Students and mentor celebrating three working Android Bluetooth-controlled RC cars.',
  },
  {
    id: 'g5',
    url: '/images/gallery/ultrasonic-breadboard.jpg',
    title: 'Ultrasonic Distance Radar & 16x2 LCD Circuit',
    category: 'circuits',
    tag: 'Level 2 Sensors',
    description: 'Color-coded breadboard wiring with HC-SR04 ultrasonic sensor, potentiometer, and LCD.',
  },
  {
    id: 'g6',
    url: '/images/gallery/maadi-team-selfie.jpg',
    title: 'Mentors & Young Makers Demo Day Smile',
    category: 'kids',
    tag: 'Team Spirit',
    description: 'Friendly instructors and happy students showing off their custom Arduino circuits.',
  },
  {
    id: 'g7',
    url: '/images/gallery/student-peace-robot.jpg',
    title: 'Victory Sign After Mechanical Chassis Assembly',
    category: 'kids',
    tag: 'Hands-On STEM',
    description: 'Mounting caster wheels, standoffs, and motor brackets during Session 7.',
  },
  {
    id: 'g8',
    url: '/images/gallery/hbridge-wiring-teen.jpg',
    title: 'Wiring the L298N Dual H-Bridge Motor Driver',
    category: 'robots',
    tag: 'Motor Control',
    description: 'Connecting DC geared motors to the L298N H-Bridge for 4-direction driving.',
  },
  {
    id: 'g9',
    url: '/images/gallery/chassis-assembly-class.jpg',
    title: 'Small-Group Mechanical Building Session',
    category: 'kids',
    tag: 'Teamwork',
    description: 'Every student builds with their own tools and kit at our bright Maadi tables.',
  },
  {
    id: 'g10',
    url: '/images/gallery/pair-programming-arduino.jpg',
    title: 'Collaborative Coding & Circuit Debugging',
    category: 'circuits',
    tag: 'Coding Together',
    description: 'Testing live code uploads from laptop to breadboard.',
  },
  {
    id: 'g11',
    url: '/images/gallery/student-lcd-lab.jpg',
    title: 'Testing Live 16x2 LCD Display Output',
    category: 'circuits',
    tag: 'Level 2 & 3',
    description: 'Displaying custom text and real-time sensor readings on an Arduino LCD screen.',
  },
  {
    id: 'g12',
    url: '/images/gallery/arduino-code-screen.jpg',
    title: 'Real C++ Analog Sensor Mapping Written by Kids',
    category: 'circuits',
    tag: 'Real Coding',
    description: 'Students write real analogRead(), map(), and analogWrite() code—not just toy blocks!',
  },
];

export const FALLBACK_CONTACT = {
  title: 'Contact & Visit Robotics Lab Maadi',
  subtitle:
    'Want to help your child pick the right Robotics or Python level—or discuss a custom hardware prototype? Message us on WhatsApp or visit our Facebook page!',
  branch_name: 'Robotics Lab — Maadi Branch',
  address: 'Maadi, Cairo, Egypt',
  phone: '+20 100 000 0000',
  whatsapp_number: '201000000000',
  whatsapp_default_message:
    "Hello Robotics Lab Maadi! I'd like to ask about your Kids Robotics & Python courses!",
  email: 'info@roboticslabmaadi.com',
  working_hours:
    'Saturday – Thursday: 10:00 AM – 9:00 PM | Friday: 1:00 PM – 9:00 PM',
  facebook_handle: 'RoboticsLabMaadi',
  facebook_url: 'https://www.facebook.com/RoboticsLabMaadi',
  instagram_handle: 'Robotics_lab_maadi',
  instagram_url: 'https://www.instagram.com/Robotics_lab_maadi',
  google_maps_url: 'https://maps.google.com/?q=Maadi,Cairo,Egypt',
  google_maps_embed_url:
    'https://www.google.com/maps?q=Maadi,Cairo,Egypt&output=embed',
};

export const FALLBACK_COURSES = [
  {
    id: 101,
    track_category: 'robotics',
    level_badge: 'Robotics • Level 1',
    title: 'Robotics Level 1: Smart Home & Bluetooth RC Robot Car',
    slug: 'robotics-level-1-arduino-bluetooth-car',
    subtitle:
      'Electric Circuits, LEDs, Ambulance Siren, Soldering Motors & Android Bluetooth Car!',
    age_group: 'Ages 7-11',
    skill_level: 'Level 1 - Beginner',
    duration: '12 Sessions',
    session_format: 'Weekly Hands-On Lab Session • Individual RL Level 1 Hardware Kit',
    price: 'Ask on WhatsApp',
    hardware_kit:
      'Arduino UNO R3, 2WD 2-Floor Car Chassis, L298N H-Bridge, HC-05 Bluetooth, LDR, Potentiometer, Buzzer, 830-pt Breadboard & 20 LEDs',
    coding_environment:
      'Arduino IDE (Easy C/C++), Serial Monitor & Android Bluetooth Controller App',
    cover_image_url: '/images/gallery/hero-fun-robotics.jpg',
    short_summary:
      'Our official Level 1 Robotics adventure! Kids learn real electronics from lighting their very first LED and building an ambulance siren to soldering motors, automating smart-home lights, and driving their own Android Bluetooth RC Robot Car!',
    description:
      '<p>Welcome to <strong>Robotics Lab Maadi’s flagship Level 1 Curriculum</strong>! Designed for complete beginners, this 12-session journey introduces young engineers to electricity, breadboards, Arduino coding, sensors, and motor control in a super fun, step-by-step way.</p><p>Each student works with the complete <strong>RL Level 1 Kit</strong> and finishes the course with a working smartphone-controlled RC car!</p>',
    is_featured: true,
    learning_outcomes: [
      'Understand electric circuits, breadboards, resistors, and safe hands-on wiring',
      'Write Arduino code to control multiple LED patterns, buzzers, and keyboard Serial Monitor commands',
      'Learn DC motor theory, real motor wire soldering, and L298N H-Bridge directional control',
      'Use analog sensors (Potentiometer & LDR Light Sensor) and build Smart Home phone-controlled lighting',
      'Assemble and code a complete 2WD Bluetooth RC Robot Car controlled from an Android smartphone!',
    ],
    syllabus_modules: [
      {
        week_number: 1,
        week_label: 'Sessions 1–2',
        title: 'Intro to Engineering, Robotics & First LEDs',
        lesson_summary:
          'Discover what engineers and robots do, learn electric circuit basics on a breadboard, and write your own Arduino code to light 1, 2, and 3 LEDs.',
        hands_on_build: 'Build: Single & Multi-LED Flashing Circuits',
        key_concepts: 'Engineering Basics, Breadboards, Digital Output',
      },
      {
        week_number: 2,
        week_label: 'Sessions 3–4',
        title: 'Ambulance Siren Project & Keyboard Control',
        lesson_summary:
          'Code exciting multi-LED patterns, wire a 5V buzzer to build a real Ambulance Siren independently, and control LEDs live from computer keyboard keys!',
        hands_on_build: 'Build: Student-Built Ambulance Siren & Keyboard LED Controller',
        key_concepts: 'Buzzer Tones, Serial Monitor Input, Pattern Loops',
      },
      {
        week_number: 3,
        week_label: 'Sessions 5–6',
        title: 'Motors Theory, Soldering & H-Bridge Maze Game',
        lesson_summary:
          'Learn the difference between motors and engines, practice supervised motor wire soldering, connect the L298N H-Bridge, and code Forward, Backward, Left & Right to beat the Maze Game!',
        hands_on_build: 'Build: Soldered Dual-Motor H-Bridge Driver & Maze Challenge',
        key_concepts: 'DC Motors, Soldering, L298N H-Bridge, 4-Way Motion',
      },
      {
        week_number: 4,
        week_label: 'Sessions 7–8',
        title: 'Building the Car Body & Potentiometer Dimmer',
        lesson_summary:
          'Assemble the mechanical 2WD two-floor car chassis, mount and test the motors, and explore analog signals by dimming LEDs smoothly with a potentiometer knob.',
        hands_on_build: 'Build: Assembled 2WD Robot Chassis + Analog LED Dimmer',
        key_concepts: 'Mechanical Assembly, Potentiometers, Analog PWM',
      },
      {
        week_number: 5,
        week_label: 'Sessions 9–10',
        title: 'LDR Automatic Light Sensor & Bluetooth Module',
        lesson_summary:
          'Build an automatic streetlight using an LDR (Light Dependent Resistor), then wire the HC-05 Bluetooth module to control LEDs wirelessly from a smartphone!',
        hands_on_build: 'Build: Smart Automatic Night-Light & Phone-Controlled LEDs',
        key_concepts: 'LDR Light Sensor, Wireless HC-05 Bluetooth, Serial Rx/Tx',
      },
      {
        week_number: 6,
        week_label: 'Sessions 11–12',
        title: 'Smart Home Automation & Full Bluetooth RC Car!',
        lesson_summary:
          'Write Smart Home automation code, wire the full electronics onto your car chassis, and race your Android smartphone-controlled RC Robot Car!',
        hands_on_build: 'Capstone Build: Full Android Smartphone-Controlled RC Robot Car',
        key_concepts: 'Smart Home Logic, Full System Integration, Final Robot Race',
      },
    ],
  },
  {
    id: 102,
    track_category: 'robotics',
    level_badge: 'Robotics • Level 2',
    title: 'Robotics Level 2: Smart Security, Ultrasonic Radar & LCD Systems',
    slug: 'robotics-level-2-sensors-smart-locks',
    subtitle:
      'C++ Loops, Servo Motors, Ultrasonic Distance Radar, LCD Screens & Secret Knock Smart Lock!',
    age_group: 'Ages 9-14',
    skill_level: 'Level 2 - Intermediate',
    duration: '12 Sessions',
    session_format: 'Weekly Hands-On Lab Session • Sensors, Servo & LCD Kit',
    price: 'Ask on WhatsApp',
    hardware_kit:
      'Arduino UNO, 16x2 LCD Display, HC-SR04 Ultrasonic Sensor, Servo Motor, Potentiometer, Knock Sensor, Push Buttons & Bluetooth Lock',
    coding_environment:
      'Arduino C/C++ (for/while Loops, Strings, Floats, Libraries & Schematics)',
    cover_image_url: '/images/gallery/ultrasonic-breadboard.jpg',
    short_summary:
      'Level up your robotics and coding! Students master C++ loops, user data types, servo robotics joints, ultrasonic distance radar, 16x2 LCD screens, Bluetooth door locks, and build a Secret Knock-Detecting Smart Lock!',
    description:
      '<p>In <strong>Robotics Level 2</strong>, students go deeper into both C/C++ programming concepts and interactive smart-device engineering—culminating in a <strong>Bluetooth Smartphone Door Lock</strong> and the famous <strong>Secret Knock-Detecting Safe Lock</strong>!</p>',
    is_featured: true,
    learning_outcomes: [
      'Master C/C++ programming structures: for loops, while loops, Strings, integers, and floats',
      'Control precision Servo Motors smoothly using potentiometers and mapped angles',
      'Measure real-time obstacle distance in centimeters using Ultrasonic (HC-SR04) sensors',
      'Read circuit schematics and wire 16x2 LCD Displays to show custom messages and live sensor readings',
      'Build both a Bluetooth Smartphone Door Lock and a Secret Knock-Detecting Smart Lock!',
    ],
    syllabus_modules: [
      {
        week_number: 1,
        week_label: 'Sessions 1–2',
        title: 'Power Coding: For Loops, Strings & User Input',
        lesson_summary:
          'Write clean C++ code using for-loops to control 11+ LEDs effortlessly, handle text Strings, and take live user input from the Serial Monitor.',
        hands_on_build: 'Build: 11-LED Sequencer & Interactive Serial Command Console',
        key_concepts: 'for Loops, Strings, Taking User Input',
      },
      {
        week_number: 2,
        week_label: 'Sessions 3–4',
        title: 'While Loops, Reading Data Types & Dimmable LEDs',
        lesson_summary:
          'Master while-loops, read String/int/float values accurately, and build smooth PWM dimmable lighting circuits from real schematics.',
        hands_on_build: 'Build: Multi-Mode Smart Dimmer Lamp',
        key_concepts: 'while Loops, int/float Parsing, Theoretical Schematics',
      },
      {
        week_number: 3,
        week_label: 'Sessions 5–6',
        title: 'Servo Motors & Potentiometer Robotic Joints',
        lesson_summary:
          'Learn how robotic arms and steering mechanisms rotate to exact angles using Servo motors controlled by a hand dial potentiometer.',
        hands_on_build: 'Build: Knob-Controlled Precision Servo Dial & Gate Arm',
        key_concepts: 'Servo Library, Angle Mapping (0°–180°), Analog ADC',
      },
      {
        week_number: 4,
        week_label: 'Sessions 7–8',
        title: 'Ultrasonic Distance Sensor & Radar Alarm',
        lesson_summary:
          'Use high-frequency sound waves with the HC-SR04 Ultrasonic Sensor to measure object distance and trigger proximity alerts.',
        hands_on_build: 'Build: Ultrasonic Parking & Obstacle Distance Radar',
        key_concepts: 'Speed of Sound Math, Trigger/Echo Pins, Distance Thresholds',
      },
      {
        week_number: 5,
        week_label: 'Sessions 9–10',
        title: '16x2 LCD Display Wiring & Bluetooth Door Lock',
        lesson_summary:
          'Follow LCD schematics to display custom text and live distance data on a 16x2 screen, then build a motorized Door Lock unlocked via Bluetooth!',
        hands_on_build: 'Build: LCD Dashboard + Smartphone Bluetooth Door Lock',
        key_concepts: 'LiquidCrystal Library, LCD Schematics, Servo Latch',
      },
      {
        week_number: 6,
        week_label: 'Sessions 11–12',
        title: 'Capstone: Secret Knock-Detecting Door Lock!',
        lesson_summary:
          'Combine vibration sensing, timing arrays, push-buttons, and servo locks to create a gadget that only unlocks when it hears your secret rhythm knock!',
        hands_on_build: 'Capstone Build: Secret Knock-Detecting Smart Door Lock',
        key_concepts: 'Pattern Timing, Sensor Calibration, Full Security Prototype',
      },
    ],
  },
  {
    id: 103,
    track_category: 'robotics',
    level_badge: 'Robotics • Level 3',
    title: 'Robotics Level 3: IoT Smart Sensors & Multi-DOF Robotic Arm',
    slug: 'robotics-level-3-iot-robotic-arm',
    subtitle:
      'RGB Mixing, LCD Climate Station, Internet PIR Security & Color-Sorting 6-DOF Robotic Arm!',
    age_group: 'Ages 11-17',
    skill_level: 'Level 3 - Advanced',
    duration: '12 Sessions',
    session_format: 'Weekly Hands-On Lab Session • Advanced Mechatronics & IoT Kit',
    price: 'Ask on WhatsApp',
    hardware_kit:
      'Multi-DOF Servo Robotic Arm, Arduino / IoT Wi-Fi Board, DHT Temp & Humidity Sensor, LCD Screen, PIR Motion Sensor & RGB/Color Modules',
    coding_environment:
      'Advanced Arduino C++, Multi-Servo Coordination, IoT Alerts & Smartphone Arm App',
    cover_image_url: '/images/gallery/student-lcd-lab.jpg',
    short_summary:
      'Our advanced youth robotics level! Build digital temperature & humidity LCD weather stations, internet-connected PIR motion alarms, and assemble & program a smartphone-controlled Color-Sorting Robotic Arm!',
    description:
      '<p><strong>Robotics Level 3</strong> turns young makers into true mechatronics and IoT innovators—culminating in a <strong>Multi-DOF Robotic Arm</strong> with smartphone control and automated color sorting!</p>',
    is_featured: true,
    learning_outcomes: [
      'Generate millions of custom colors using 3-channel PWM RGB LED mixing',
      'Build a real-time Digital Temperature & Humidity Weather Station with live LCD readout',
      'Engineer smart security systems using PIR infrared motion sensors (local & Internet IoT versions)',
      'Assemble mechanical links, grippers, and multi-axis servos for a multi-DOF Robotic Arm',
      'Program smartphone robotic arm control and automated Color-Sorting pick-and-place routines!',
    ],
    syllabus_modules: [
      {
        week_number: 1,
        week_label: 'Sessions 1–2',
        title: 'RGB Color Mixing & Multi-Channel PWM',
        lesson_summary:
          'Blend red, green, and blue PWM channels to create custom mood lighting, status indicators, and smooth color transitions.',
        hands_on_build: 'Build: Programmable RGB Smart Mood & Signal Lamp',
        key_concepts: '3-Channel PWM, Color Mixing Math, Custom Functions',
      },
      {
        week_number: 2,
        week_label: 'Sessions 3–4',
        title: 'Temperature & Humidity Station with LCD Screen',
        lesson_summary:
          'Wire digital climate sensors and 16x2 LCD screens to monitor room temperature and humidity with automatic alerts.',
        hands_on_build: 'Build: Live LCD Digital Weather & Lab Climate Monitor',
        key_concepts: 'DHT Sensor Protocol, Real-Time LCD Formatting, Heat Alerts',
      },
      {
        week_number: 3,
        week_label: 'Sessions 5–6',
        title: 'PIR Motion Security & Internet IoT Intruder Alarm',
        lesson_summary:
          'Detect human movement with Passive Infrared (PIR) sensors and upgrade your alarm to an Internet-connected smart notification node!',
        hands_on_build: 'Build: Smart Home PIR Intruder Alarm (Local + Internet Version)',
        key_concepts: 'Infrared Motion Detection, IoT Connectivity, State Triggers',
      },
      {
        week_number: 4,
        week_label: 'Sessions 7–8',
        title: 'Multi-DOF Robotic Arm Mechanical Assembly',
        lesson_summary:
          'Construct a multi-degree-of-freedom robotic arm—base waist, shoulder, elbow, wrist, and mechanical claw gripper—and calibrate servo centers.',
        hands_on_build: 'Build: Assembled Multi-Axis Servo Robotic Arm',
        key_concepts: 'Degrees of Freedom (DOF), Torque Balance, Servo Calibration',
      },
      {
        week_number: 5,
        week_label: 'Sessions 9–10',
        title: 'Smartphone-Controlled Pick & Place Robot Arm',
        lesson_summary:
          'Connect wireless Bluetooth/Wi-Fi control to command every joint of your robotic arm smoothly from a smartphone slider interface.',
        hands_on_build: 'Build: Smartphone-Controlled Pick-and-Place Robot Arm',
        key_concepts: 'Multi-Servo Smooth Sweep, Serial Packet Parsing, Gripper Control',
      },
      {
        week_number: 6,
        week_label: 'Sessions 11–12',
        title: 'Capstone: Automated Color-Sorting Robotic Arm!',
        lesson_summary:
          'Integrate color detection with memorized joint trajectories so your robotic arm automatically picks objects and sorts them by color!',
        hands_on_build: 'Capstone Build: Autonomous Color-Sorting Industrial Robot Arm',
        key_concepts: 'Color Sensing, Motion Sequences, Autonomous Pick-and-Place',
      },
    ],
  },
  {
    id: 104,
    track_category: 'python',
    level_badge: 'Python • Level 1',
    title: 'Python Level 1: Junior Coders, Logic Puzzles & Mini-Games',
    slug: 'python-level-1-kids-coding-foundations',
    subtitle:
      'Variables, Loops, Lists Problem-Solving, Colorful Turtle Art & Fun Python Mini-Games!',
    age_group: 'Ages 8-12',
    skill_level: 'Level 1 - Beginner',
    duration: '12 Sessions',
    session_format: 'Weekly Hands-On Coding Lab • Fun Problem Solving & Mini-Games',
    price: 'Ask on WhatsApp',
    hardware_kit: 'Laptop / PC Lab Workstation + Visual Python Handouts & Challenge Cards',
    coding_environment: 'Python 3, Thonny / VS Code, Python Turtle Graphics & Interactive Console',
    cover_image_url: '/images/gallery/junior-coding-kids.jpg',
    short_summary:
      'The friendliest way to start real text coding! Kids master Python step-by-step through colorful Turtle drawings, interactive stories, Lists problem-solving challenges, and exciting mini-games.',
    description:
      '<p>Modeled directly alongside our 12-session Robotics Level 1 structure, <strong>Python Level 1</strong> transitions kids smoothly into writing real Python—the world’s #1 language for AI, games, and robotics!</p>',
    is_featured: true,
    learning_outcomes: [
      'Write real Python 3 programs confidently using variables, math, strings, and user input()',
      'Build smart decision-making programs with if, elif, and else logic',
      'Draw colorful geometric patterns and animations using loops and Python Turtle graphics',
      'Solve real coding challenges using Python Lists, indexing, sorting, and functions',
      'Design and present a complete playable Python Quiz & Arcade Mini-Game!',
    ],
    syllabus_modules: [
      {
        week_number: 1,
        week_label: 'Sessions 1–2',
        title: 'Hello Python! Variables, Chatbots & Mad-Libs',
        lesson_summary:
          'Meet Python, print cool ASCII art, store numbers and text in variables, and build a talking chatbot that asks your name and hobbies!',
        hands_on_build: 'Project: Interactive Talking Robot Chatbot & Story Maker',
        key_concepts: 'print(), input(), Variables, Strings & Numbers',
      },
      {
        week_number: 2,
        week_label: 'Sessions 3–4',
        title: 'Smart Decisions: If / Else & Trivia Quiz Game',
        lesson_summary:
          'Teach your code how to think and compare answers using if, elif, and else—with live score tracking!',
        hands_on_build: 'Project: Multi-Level Science & Space Quiz Game',
        key_concepts: 'Booleans, Comparisons, if / elif / else, Score Counters',
      },
      {
        week_number: 3,
        week_label: 'Sessions 5–6',
        title: 'Loops Superpower & Colorful Turtle Graphics',
        lesson_summary:
          'Repeat actions effortlessly with for and while loops while commanding a robotic Turtle pen to draw stars, spirals, and race tracks!',
        hands_on_build: 'Project: Rainbow Spirograph Artist & Turtle Race Game',
        key_concepts: 'for Loops, while Loops, range(), Turtle Coordinates',
      },
      {
        week_number: 4,
        week_label: 'Sessions 7–8',
        title: 'Python Lists & Problem-Solving Challenges',
        lesson_summary:
          'Store backpacks of items, high scores, and secret codes inside Python Lists—solving fun step-by-step list puzzles!',
        hands_on_build: 'Project: Smart Inventory Manager & List Puzzle Solver',
        key_concepts: 'Python Lists, Indexing, append/pop, Sorting & Loops',
      },
      {
        week_number: 5,
        week_label: 'Sessions 9–10',
        title: 'Functions, Randomness & Secret Number Arcade',
        lesson_summary:
          "Organize code into reusable Functions and use Python's random module to build classic arcade challenges.",
        hands_on_build: 'Project: Rock-Paper-Scissors vs. Computer & Mystery Number Game',
        key_concepts: 'def Functions, Parameters, random Module, Game Replay Loops',
      },
      {
        week_number: 6,
        week_label: 'Sessions 11–12',
        title: 'Capstone: Build Your Own Python Mini-Game!',
        lesson_summary:
          'Combine loops, lists, functions, and Turtle graphics to design, polish, and demo your own original game on Demo Day!',
        hands_on_build: 'Capstone Project: Student-Designed Python Adventure / Turtle Game',
        key_concepts: 'Game Design, Debugging Skills, Live Student Presentation',
      },
    ],
  },
  {
    id: 105,
    track_category: 'python',
    level_badge: 'Python • Level 2',
    title: 'Python Level 2: 2D Game Development, OOP & Desktop Apps',
    slug: 'python-level-2-game-dev-oop',
    subtitle:
      'Pygame 2D Arcade Games, Kid-Friendly Classes (OOP), Dictionaries & Tkinter Desktop Apps!',
    age_group: 'Ages 10-15',
    skill_level: 'Level 2 - Intermediate',
    duration: '12 Sessions',
    session_format: 'Weekly Hands-On Coding Lab • Build Desktop Apps & 2D Video Games',
    price: 'Ask on WhatsApp',
    hardware_kit: 'Laptop / PC Lab Workstation + Custom 2D Game Sprites & Sound Pack',
    coding_environment: 'Python 3, VS Code, Pygame / Pygame Zero & Tkinter GUI Toolkit',
    cover_image_url: '/images/gallery/pair-programming-arduino.jpg',
    short_summary:
      'Move from console scripts to real 2D video games and windowed desktop apps! Students learn Dictionaries, Object-Oriented Programming (Classes), Tkinter GUIs, and Pygame sprites & physics.',
    description:
      '<p><strong>Python Level 2</strong> empowers kids and teens who know Python basics to build real graphical desktop apps and 60-FPS 2D video games using Pygame!</p>',
    is_featured: true,
    learning_outcomes: [
      'Use Python Dictionaries and files to save player profiles and permanent high scores',
      'Understand Object-Oriented Programming (Classes & Objects) in an intuitive, game-focused way',
      'Build real windowed Desktop GUI applications with buttons and inputs using Tkinter',
      'Master 2D game loops, keyboard/mouse movement, animated sprites, and collision detection in Pygame',
      'Ship a complete 2D Arcade Game with levels, sound effects, health bars, and scoreboards!',
    ],
    syllabus_modules: [
      {
        week_number: 1,
        week_label: 'Sessions 1–2',
        title: 'Dictionaries, Secret Ciphers & Saving High Scores',
        lesson_summary:
          'Map keys to values with Dictionaries, build a secret message encoder, and save data permanently to files.',
        hands_on_build: 'Project: Secret Code Cipher & Persistent Leaderboard',
        key_concepts: 'Dictionaries, File Read/Write, Error Handling',
      },
      {
        week_number: 2,
        week_label: 'Sessions 3–4',
        title: 'Object-Oriented Programming (OOP) for Young Makers',
        lesson_summary:
          'Create custom Python Classes for Robot Heroes, Cars, and Monsters—giving each object its own attributes and superpowers!',
        hands_on_build: 'Project: Battle-Bots Arena Simulator Using Classes',
        key_concepts: 'Classes, __init__, Methods, Inheritance Made Simple',
      },
      {
        week_number: 3,
        week_label: 'Sessions 5–6',
        title: 'Graphical Desktop Apps with Tkinter GUI',
        lesson_summary:
          'Design clickable desktop windows with buttons, labels, color pickers, and input boxes.',
        hands_on_build: 'Project: Smart Study Timer & Graphical Converter App',
        key_concepts: 'Tkinter Windows, Event Callbacks, Grid/Pack Layouts',
      },
      {
        week_number: 4,
        week_label: 'Sessions 7–8',
        title: 'Welcome to Pygame: 2D Worlds, Sprites & Controls',
        lesson_summary:
          'Open a 60-FPS game window, load custom character art, and code smooth 8-direction keyboard movement.',
        hands_on_build: 'Project: Smooth Spaceship / Robot Explorer Stage',
        key_concepts: '60-FPS Game Loop, RGB Surfaces, Keyboard State',
      },
      {
        week_number: 5,
        week_label: 'Sessions 9–10',
        title: 'Collisions, Lasers, Sound Effects & Power-Ups',
        lesson_summary:
          'Add bounding-box collision physics, collectible coins, enemy waves, laser beams, and arcade sound effects!',
        hands_on_build: 'Project: Coin Collector & Meteor Dodge Engine',
        key_concepts: 'Rect Collisions, Sprite Lists, Audio Mixer, Health Bars',
      },
      {
        week_number: 6,
        week_label: 'Sessions 11–12',
        title: 'Capstone: Full 2D Space Defender / Robot Maze Game!',
        lesson_summary:
          'Design custom levels, start/game-over screens, boss challenges, and present your playable 2D video game!',
        hands_on_build: 'Capstone Project: Complete Multi-Level 2D Pygame Video Game',
        key_concepts: 'Game State Screens, Level Balancing, Demo Showcase',
      },
    ],
  },
  {
    id: 106,
    track_category: 'python',
    level_badge: 'Python • Level 3',
    title: 'Python Level 3: AI, Computer Vision & Python-for-Robotics',
    slug: 'python-level-3-ai-vision-robotics',
    subtitle:
      'OpenCV Camera Vision, Hand-Gesture Tracking, Smart AI & Controlling Arduino Robots with Python!',
    age_group: 'Ages 12-18',
    skill_level: 'Level 3 - Advanced',
    duration: '12 Sessions',
    session_format: 'Weekly Hands-On Lab • Connect Python AI Directly to Real Hardware!',
    price: 'Ask on WhatsApp',
    hardware_kit: 'Webcam + Arduino UNO / Servo & LED Hardware Bridge Kit',
    coding_environment:
      'Python 3, OpenCV, MediaPipe Hand Tracking, PySerial, Requests & AI Libraries',
    cover_image_url: '/images/gallery/arduino-code-screen.jpg',
    short_summary:
      'Where Python meets AI and Robotics! Teens connect Python to live web APIs, track faces, colors, and hand gestures on camera with OpenCV, and command real Arduino motors & LEDs using AI!',
    description:
      '<p><strong>Python Level 3</strong> brings our two worlds—<strong>Python Coding</strong> and <strong>Robotics Lab Hardware</strong>—together in one unforgettable teen innovation track!</p>',
    is_featured: true,
    learning_outcomes: [
      'Connect Python to live internet REST APIs and parse JSON data for smart dashboards',
      'Bridge Python and Arduino hardware using PySerial to control physical LEDs, buzzers, and servo motors',
      'Process live webcam video streams with OpenCV to detect colors, shapes, and motion',
      'Use AI Face & Hand-Landmark tracking to recognize finger counts and hand gestures in real time',
      'Build an AI Vision-Controlled Hardware Capstone (control real robot actions with camera gestures)!',
    ],
    syllabus_modules: [
      {
        week_number: 1,
        week_label: 'Sessions 1–2',
        title: 'Live Web APIs, JSON & Smart Data Dashboards',
        lesson_summary:
          'Write Python code that talks to live internet APIs—fetching Cairo weather, ISS satellite location, and smart facts.',
        hands_on_build: 'Project: Live Space & Cairo Weather Desktop Tracker',
        key_concepts: 'HTTP Requests, JSON Parsing, Data Visualization',
      },
      {
        week_number: 2,
        week_label: 'Sessions 3–4',
        title: 'Python + Arduino Bridge (PySerial Hardware Control)',
        lesson_summary:
          'Link Python directly to an Arduino board over USB so Python buttons and scripts light real LEDs and sweep servo motors!',
        hands_on_build: 'Build: Python Desktop Control Panel for Real Arduino Hardware',
        key_concepts: 'PySerial, Baud Rates, Packet Commands, Hardware Sync',
      },
      {
        week_number: 3,
        week_label: 'Sessions 5–6',
        title: 'Computer Vision with OpenCV: Teaching Computers to See',
        lesson_summary:
          'Capture live webcam frames in Python, filter HSV colors, draw target boxes, and track colored objects moving on camera.',
        hands_on_build: 'Project: Live Color-Tracking Camera Radar',
        key_concepts: 'OpenCV VideoCapture, NumPy Arrays, HSV Color Masks',
      },
      {
        week_number: 4,
        week_label: 'Sessions 7–8',
        title: 'AI Face & Hand-Gesture Recognition',
        lesson_summary:
          'Use real-time AI landmark models to count raised fingers and detect hand gestures at 30 FPS!',
        hands_on_build: 'Project: Touchless Hand-Gesture Volume & Screen Controller',
        key_concepts: 'MediaPipe / AI Landmarks, Finger Counting Math, FPS Overlay',
      },
      {
        week_number: 5,
        week_label: 'Sessions 9–10',
        title: 'Smart Classifiers & Voice/AI Assistant Logic',
        lesson_summary:
          'Combine speech/text commands and machine-learning classification rules to build an interactive AI lab assistant.',
        hands_on_build: 'Project: Smart Voice & Vision Desk Assistant',
        key_concepts: 'Rule & ML Classification, Automation Pipelines',
      },
      {
        week_number: 6,
        week_label: 'Sessions 11–12',
        title: 'Capstone: AI Camera-Controlled Arduino Robot!',
        lesson_summary:
          'Hold up 1, 2, or 3 fingers—or track an object on camera—to command real Arduino servos, locks, or robot wheels live!',
        hands_on_build: 'Capstone Build: AI Hand-Gesture Controlled Arduino Robot',
        key_concepts: 'Vision-to-Hardware Pipeline, Real-Time Integration, Demo Day',
      },
    ],
  },
];

export const FALLBACK_PROTOTYPING = {
  title: 'Hardware Development & Rapid Prototyping',
  hero_badge: 'CUSTOM HARDWARE R&D & 3D PROTOTYPING — MAADI',
  subtitle:
    'Need a custom PCB, 3D-printed robot or product enclosure, or Arduino/ESP32/STM32 firmware? Our Maadi engineers turn ideas, graduation projects, and startup concepts into working hardware.',
  overview:
    '<p>Alongside our youth academy, Robotics Lab Maadi operates an in-house electronics and digital fabrication studio—handling schematic capture, PCB layout, 3D CAD modeling, FDM/SLA 3D printing, and embedded code.</p>',
  whatsapp_inquiry_message:
    "Hello Robotics Lab Maadi! I'd like to discuss a custom hardware prototyping / PCB / 3D printing project.",
  prototyping_services: [
    {
      service_code: 'PCB-01',
      title: 'Custom PCB Design, Layout & Soldering Assembly',
      summary:
        'Full electronic hardware design from schematic capture to multi-layer PCB layout and soldered prototypes.',
      technical_capabilities:
        'Altium Designer & KiCad 8 • 2 to 8 Layers • Sensor, Motor Driver & IoT Boards',
      deliverables: 'Schematics, Gerber Files, BOM & Assembled Boards',
      typical_turnaround: '5–10 Business Days',
      icon_name: 'cpu',
    },
    {
      service_code: 'FAB-02',
      title: '3D Printing & Custom Robot Parts (FDM & SLA)',
      summary:
        'Rapid 3D printing for custom robot chassis, gears, brackets, graduation projects, and durable enclosures.',
      technical_capabilities: 'PLA-Pro, PETG, Carbon-Fiber, TPU & Smooth Engineering Resins',
      deliverables: 'Precision 3D-Printed Parts & Post-Processed Assemblies',
      typical_turnaround: '24–72 Hours',
      icon_name: 'layers',
    },
    {
      service_code: 'EMB-03',
      title: 'Arduino, ESP32 & STM32 Firmware Development',
      summary:
        'Clean, reliable C/C++ and Python firmware for microcontrollers, wireless Bluetooth/Wi-Fi apps, and sensors.',
      technical_capabilities: 'Arduino, ESP32, STM32, Raspberry Pi • Bluetooth, Wi-Fi, MQTT',
      deliverables: 'Documented Code, Wiring Diagrams & Live Bench Testing',
      typical_turnaround: '1–2 Weeks',
      icon_name: 'terminal',
    },
    {
      service_code: 'CAD-04',
      title: '3D CAD Mechanical Modeling & Enclosures',
      summary:
        'SolidWorks & Fusion 360 design for custom mechanical linkages, robotic arms, laser-cut acrylic, and product housings.',
      technical_capabilities: 'SolidWorks & Fusion 360 • Ready for 3D Printing & Laser Cutting',
      deliverables: '3D STEP / STL Files, 2D Drawings & Fit-Tested Prototypes',
      typical_turnaround: '3–7 Business Days',
      icon_name: 'box',
    },
  ],
  process_steps: [
    {
      step_number: 1,
      phase_title: 'Share Your Idea',
      description: 'Tell us what your device or project needs to do over WhatsApp or at our Maadi lab.',
      key_output: 'System Plan & Parts List',
    },
    {
      step_number: 2,
      phase_title: 'Circuit & 3D CAD Design',
      description: 'We design both the PCB schematic and 3D mechanical body so everything fits cleanly.',
      key_output: 'PCB Layout + 3D CAD Model',
    },
    {
      step_number: 3,
      phase_title: '3D Print & Electronics Build',
      description: 'We 3D print the body, solder the electronics, and test every sensor and motor.',
      key_output: 'Working Physical Prototype',
    },
    {
      step_number: 4,
      phase_title: 'Code Testing & Handover',
      description: 'We test the firmware with you in Maadi and hand over your prototype + all design files.',
      key_output: 'Tested Hardware + Full Files',
    },
  ],
  completed_hardware_projects: [
    {
      title: 'Bluetooth Smartphone-Controlled 2WD & 4WD Robotics Kits',
      client_industry: 'STEM Education & Custom Kits (Maadi)',
      challenge:
        'Needed a durable, kid-safe, easy-to-assemble Arduino robot car platform with reliable Android Bluetooth control.',
      solution:
        'Designed modular 2-floor acrylic chassis kits paired with L298N motor drivers, speed encoders, HC-05 Bluetooth, and ultrasonic mounts.',
      technologies_used: 'Arduino UNO R3, L298N Dual H-Bridge, HC-05 Bluetooth, Ultrasonic Radar',
      image_url: '/images/gallery/hero-fun-robotics.jpg',
    },
    {
      title: 'Multi-Sensor Ultrasonic & LCD Smart Lab Bench Trainer',
      client_industry: 'Interactive Electronics & Security Prototyping',
      challenge:
        'Required a compact breadboard-to-PCB prototyping rig combining distance radar, analog dimming, and live 16x2 LCD feedback.',
      solution:
        'Built an integrated Arduino sensor array featuring HC-SR04 ultrasonic ranging, potentiometer calibration, and live LCD telemetry.',
      technologies_used: 'Arduino UNO, HC-SR04 Ultrasonic, 16x2 LCD, Analog Potentiometer',
      image_url: '/images/gallery/ultrasonic-breadboard.jpg',
    },
  ],
  lab_machinery: [],
};

export const FALLBACK_PROJECTS = [
  {
    id: 201,
    title: 'Android Smartphone Bluetooth RC Robot Cars',
    slug: 'android-bluetooth-rc-robot-cars',
    project_category: 'student_build',
    project_category_display: 'Student Robotics Build',
    award_title: 'Level 1 Finale Build — 100% Built & Coded by Students!',
    competition_name: 'Robotics Lab Maadi — Level 1 Showcase',
    age_or_track: 'Ages 7–12 • Robotics Level 1',
    mcu_platform: 'Arduino UNO R3 + HC-05 Bluetooth Module',
    sensors_and_actuators:
      'L298N Dual H-Bridge, 2x Geared DC Motors, LDR Light Sensor & Horn Buzzer',
    fabrication_tech:
      '2-Floor Laser-Cut Red Chassis, Soldered Motor Leads & Caster Wheel',
    video_embed_url: '',
    cover_image_url: '/images/gallery/bluetooth-cars-team.jpg',
    short_summary:
      'Our Level 1 champions proudly showing off the custom 2WD Bluetooth Robot Cars they assembled, soldered, wired, and programmed to drive from Android phones!',
    description:
      '<p>At the end of <strong>Robotics Level 1</strong>, every student builds their own complete two-floor robot car from scratch—bolting the chassis, soldering motor wires, connecting the L298N H-Bridge, and pairing an HC-05 Bluetooth module with a smartphone controller app!</p>',
    hardware_specs: [
      { label: 'Controller', value: 'Arduino UNO R3 + Breadboard Shield' },
      { label: 'Wireless Link', value: 'HC-05 Bluetooth Module + Android Controller App' },
      { label: 'Motor Driver', value: 'L298N Dual H-Bridge + 2x Yellow Geared DC Motors' },
    ],
    project_gallery: [
      {
        id: 1,
        image_url: '/images/gallery/bluetooth-cars-team.jpg',
        caption: 'Level 1 team celebrating with three completed smartphone-controlled Bluetooth robot cars!',
        alt_text: 'Bluetooth RC robot cars built by kids in Maadi',
      },
      {
        id: 2,
        image_url: '/images/gallery/student-proud-chassis.jpg',
        caption: 'Young engineer proudly holding his newly assembled red 2WD robot chassis',
        alt_text: 'Smiling boy holding red robot chassis',
      },
      {
        id: 3,
        image_url: '/images/gallery/student-peace-robot.jpg',
        caption: 'Peace sign after mounting the caster wheel and 2-floor deck!',
        alt_text: 'Student showing peace sign with robot car',
      },
      {
        id: 4,
        image_url: '/images/gallery/hbridge-wiring-teen.jpg',
        caption: 'Wiring the L298N H-Bridge motor driver to the yellow geared motors',
        alt_text: 'Wiring L298N motor driver',
      },
    ],
    team_members: [
      {
        member_name: 'Robotics Level 1 Squad',
        role: 'Chassis Assembly, Soldering & Arduino Coding',
        age_or_division: 'Maadi Heroes',
      },
    ],
  },
  {
    id: 202,
    title: 'Ultrasonic Distance Radar & 16x2 LCD Smart Console',
    slug: 'ultrasonic-radar-lcd-smart-console',
    project_category: 'student_build',
    project_category_display: 'Student Robotics Build',
    award_title: 'Featured Level 2 Smart Sensor Build',
    competition_name: 'Robotics Lab Maadi — Level 2 Showcase',
    age_or_track: 'Ages 9–14 • Robotics Level 2',
    mcu_platform: 'Arduino UNO + LiquidCrystal 16x2 Display',
    sensors_and_actuators:
      'HC-SR04 Ultrasonic Sensor, 10k Potentiometer, Status LEDs & Buzzer',
    fabrication_tech:
      '830-Point Breadboard Prototyping with Color-Coded Jumper Harness',
    video_embed_url: '',
    cover_image_url: '/images/gallery/ultrasonic-breadboard.jpg',
    short_summary:
      'An interactive ultrasonic distance radar and LCD readout circuit wired pin-by-pin from schematics by our Level 2 students in Maadi.',
    description:
      '<p>Built during <strong>Robotics Level 2</strong>, this smart console measures exact distance to nearby objects using ultrasonic sound pulses and displays live centimeter readings on a 16x2 LCD!</p>',
    hardware_specs: [
      { label: 'Sensor', value: 'HC-SR04 Ultrasonic Distance Ranging Module' },
      { label: 'Display', value: '16x2 Character LCD with Potentiometer Contrast Dial' },
    ],
    project_gallery: [
      {
        id: 5,
        image_url: '/images/gallery/ultrasonic-breadboard.jpg',
        caption: 'Close-up of student-wired HC-SR04 ultrasonic sensor, potentiometer, and LCD display',
        alt_text: 'Ultrasonic breadboard circuit',
      },
      {
        id: 6,
        image_url: '/images/gallery/student-lcd-lab.jpg',
        caption: 'Testing live LCD output in front of the Robotics Lab Maadi workstation',
        alt_text: 'Student testing LCD circuit',
      },
      {
        id: 7,
        image_url: '/images/gallery/arduino-code-screen.jpg',
        caption: 'Writing analogRead() and map() C++ code in the Arduino IDE',
        alt_text: 'Arduino IDE code written by student',
      },
    ],
    team_members: [
      {
        member_name: 'Robotics Level 2 Explorers',
        role: 'Circuit Schematics, Ultrasonic Math & LCD Coding',
        age_or_division: 'Ages 9–14',
      },
    ],
  },
  {
    id: 203,
    title: 'Hands-On Lab Teamwork & Breadboard Prototyping',
    slug: 'maadi-collaborative-robotics-lab-builds',
    project_category: 'competition_award',
    project_category_display: 'Classroom Highlights',
    award_title: 'Weekly Best Teamwork & Circuit Debugging',
    competition_name: 'Robotics Lab Maadi Classroom Gallery',
    age_or_track: 'Ages 7–15 • Maadi Weekend & Summer Batches',
    mcu_platform: 'Arduino UNO + Multi-LED & Sensor Kits',
    sensors_and_actuators: 'Push Buttons, Pull-Up Resistors, Buzzers, Servos & DC Motors',
    fabrication_tech: 'Hands-On Breadboard Wiring & Mechanical Screwdriver Assembly',
    video_embed_url: '',
    cover_image_url: '/images/gallery/students-thumbs-up-lab.jpg',
    short_summary:
      'Inside our bright, friendly Maadi classroom where kids collaborate in small groups, debug C++ code together, and celebrate every working circuit!',
    description:
      '<p>Learning engineering is best with friends and supportive mentors! At Robotics Lab Maadi, small groups ensure every child gets hands-on guidance, builds confidence, and loves STEM.</p>',
    hardware_specs: [],
    project_gallery: [
      {
        id: 8,
        image_url: '/images/gallery/students-thumbs-up-lab.jpg',
        caption: 'Thumbs up from our Maadi young engineers during robot car & breadboard testing!',
        alt_text: 'Smiling students giving thumbs up in Maadi robotics lab',
      },
      {
        id: 9,
        image_url: '/images/gallery/maadi-team-selfie.jpg',
        caption: 'Instructors and students smiling together with their finished Arduino circuits',
        alt_text: 'Robotics Lab Maadi mentors and kids',
      },
      {
        id: 10,
        image_url: '/images/gallery/chassis-assembly-class.jpg',
        caption: 'Focused mechanical assembly session building 2WD robot frames',
        alt_text: 'Kids assembling robot car chassis',
      },
      {
        id: 11,
        image_url: '/images/gallery/pair-programming-arduino.jpg',
        caption: 'Students collaborating on Arduino code and circuit testing',
        alt_text: 'Pair programming with Arduino',
      },
    ],
    team_members: [
      {
        member_name: 'Maadi Lab Cohorts',
        role: 'Electronics, Coding & Mechanical Assembly',
        age_or_division: 'Ages 7–15',
      },
    ],
  },
];

export const FALLBACK_TESTIMONIALS = [
  {
    id: 1,
    author_name: 'Proud Maadi Parent',
    role: 'Parent of 9yo Student — Robotics Level 1',
    category: 'stem_kids',
    category_display: 'Kids & Teens STEM Track',
    quote:
      'My son came home beaming with pride holding the Bluetooth RC car he wired and coded himself! The instructors at Robotics Lab Maadi are so patient, encouraging, and great with kids.',
    rating: 5,
    project_or_course: 'Robotics Level 1: Bluetooth RC Car',
    is_approved: true,
  },
  {
    id: 2,
    author_name: 'Parent of 11yo & 13yo Students',
    role: 'Robotics Level 2 & Python Level 1',
    category: 'stem_kids',
    category_display: 'Kids & Teens STEM Track',
    quote:
      "Both my kids wait all week for their session! They learned real C++ loops, LCD wiring, and Python coding without ever feeling overwhelmed—it's fun, safe, and truly educational.",
    rating: 5,
    project_or_course: 'Robotics Level 2 & Python Level 1',
    is_approved: true,
  },
  {
    id: 3,
    author_name: 'Engineering Startup Client',
    role: 'Hardware Prototyping & 3D Printing',
    category: 'prototyping',
    category_display: 'Hardware Prototyping & R&D',
    quote:
      'Fast, helpful, and super knowledgeable team in Maadi. They helped us turn our sensor circuit and 3D enclosure into a clean working prototype right on schedule.',
    rating: 5,
    project_or_course: 'Custom Arduino/ESP32 & 3D Prototype',
    is_approved: true,
  },
];

export const FALLBACK_HOME = {
  title: 'Robotics Lab (Maadi)',
  hero_badge: 'FUN WITH ROBOTICS & PYTHON IN MAADI!',
  hero_title: 'Build Real Robots, Write Cool Python Code & Bring Ideas to Life!',
  hero_subtitle:
    'Welcome to Robotics Lab Maadi! A fun, hands-on academy where kids & teens (Ages 7–18) build smartphone-controlled cars, smart locks, robotic arms, and Python games & AI—backed by our custom hardware prototyping studio.',
  hero_primary_cta_text: 'Explore Robotics & Python Courses',
  hero_primary_cta_url: '/courses',
  hero_secondary_cta_text: 'Photo Gallery',
  hero_secondary_cta_url: '/gallery',
  hero_image_url: '/images/gallery/hero-fun-robotics.jpg',
  key_stats: [
    {
      stat_value: '6 Levels',
      stat_label: 'Robotics & Python Tracks',
      stat_detail: '3 Robotics Levels + 3 Python Levels',
    },
    {
      stat_value: '12 Sessions',
      stat_label: 'Hands-On Per Level',
      stat_detail: 'Every student builds real projects in class',
    },
    {
      stat_value: '100%',
      stat_label: 'Practical Building',
      stat_detail: 'Real Arduino kits, sensors, motors & coding',
    },
    {
      stat_value: 'Small Groups',
      stat_label: 'Friendly Mentorship',
      stat_detail: 'Personal attention for every child in Maadi',
    },
  ],
  mission_heading: 'Where Fun Meets Real Engineering in Maadi',
  mission_summary:
    "<p>At Robotics Lab Maadi, kids don't just watch slides—every student wires real circuits, solders motors, writes Arduino C++ and Python code, and takes pride in robots they build with their own hands!</p>",
  stem_pillar_title: '3 Robotics Levels + 3 Python Levels (Ages 7–18)',
  stem_pillar_description:
    'Step-by-step 12-session levels! Start from your very first glowing LED or Python game in Level 1 all the way to IoT Robotic Arms and AI Computer Vision in Level 3.',
  hardware_pillar_title: 'Custom Hardware R&D & Rapid Prototyping',
  hardware_pillar_description:
    'Need a custom PCB, 3D-printed enclosure, or Arduino/STM32/ESP32 prototype? Our Maadi engineering team builds functional hardware for startups, graduation projects, and inventors.',
  prototyping_highlight_badge: 'HARDWARE PROTOTYPING STUDIO',
  prototyping_highlight_title:
    'Got a Hardware Idea or Graduation Project? Let’s Build It Together!',
  prototyping_highlight_body:
    'Beyond youth classes, our Maadi engineers design custom PCBs, 3D print enclosures & gears, and write embedded Arduino/ESP32/STM32 firmware.',
  prototyping_capabilities: [
    {
      title: 'Custom PCB Design & Soldering',
      spec_tag: 'Altium / KiCad • Multi-Layer',
      description:
        'Schematic capture, clean PCB layout, BOM sourcing, and in-house SMD/through-hole board assembly.',
      icon: 'cpu',
    },
    {
      title: '3D Printing & Robot Chassis Fabrication',
      spec_tag: 'FDM • SLA Resin • Laser Cut',
      description:
        'Custom mechanical brackets, robot arms, gears, and durable enclosures printed right in Maadi.',
      icon: 'layers',
    },
    {
      title: 'Arduino, ESP32 & Embedded Firmware',
      spec_tag: 'C/C++ • Python • Bluetooth & IoT',
      description:
        'Reliable sensor integration, motor control, smartphone Bluetooth apps, and Wi-Fi IoT dashboards.',
      icon: 'terminal',
    },
  ],
  prototyping_cta_text: 'Explore Prototyping Services',
  prototyping_cta_url: '/prototyping',
  featured_courses: FALLBACK_COURSES,
  featured_projects: FALLBACK_PROJECTS,
  approved_testimonials: FALLBACK_TESTIMONIALS,
};

export const FALLBACK_ABOUT = {
  title: 'About Robotics Lab Maadi',
  subtitle:
    'A welcoming, hands-on STEM & Robotics center in Maadi where kids and teens fall in love with engineering, Arduino robotics, and Python coding!',
  story_heading: 'Learning by Doing, Smiling & Building Together',
  story_body:
    '<p>At Robotics Lab Maadi, we believe every child is a natural inventor! When kids hold a screwdriver, wire an LED, hear their ambulance buzzer ring, or watch their Python game come alive, technology stops being a mystery and becomes their superpower.</p>',
  mission_statement:
    'To inspire kids and teens in Maadi through joyful, hands-on Robotics and Python courses while supporting local innovators with custom hardware prototyping.',
  vision_statement:
    'A friendly community lab where young makers grow from curious beginners into confident engineers and problem-solvers.',
  lab_zones: [
    {
      zone_name: 'Kids Robotics & Coding Classroom',
      description:
        'Bright, friendly collaborative tables where small groups of students wire breadboards, assemble robot cars, and write Arduino & Python code.',
      key_equipment: 'Individual RL Hardware Kits, Laptops, Screwdrivers, Soldering Tools & Demo Mats',
      image_url: '/images/gallery/students-thumbs-up-lab.jpg',
    },
    {
      zone_name: 'Sensors, LCD & Smart Projects Bench',
      description:
        'Dedicated testing station for Level 2 & Level 3 projects including ultrasonic radars, secret knock locks, climate monitors, and robotic arms.',
      key_equipment: 'Ultrasonic & PIR Sensors, 16x2 LCDs, Servo Motors & Multimeters',
      image_url: '/images/gallery/ultrasonic-breadboard.jpg',
    },
    {
      zone_name: 'Custom Hardware & 3D Prototyping Corner',
      description:
        'Where our engineers design PCBs, 3D print custom robot parts, and help teens and startups turn inventions into real prototypes.',
      key_equipment: '3D Printers, Soldering Station, KiCad/Altium PCB Design & CAD Tools',
      image_url: '/images/gallery/hero-fun-robotics.jpg',
    },
  ],
  team_members: [
    {
      name: 'Robotics Lab Maadi Instructors',
      role: 'Passionate Mechatronics & Coding Mentors',
      specialty: 'Hands-On Youth STEM Education • Arduino & Python Specialists',
      bio: 'Our friendly engineering instructors guide every child step-by-step—making electronics, soldering, and Python coding safe, exciting, and easy to understand!',
      avatar_url: '/images/gallery/maadi-team-selfie.jpg',
    },
  ],
};

export const FALLBACK_FAQ = {
  title: 'Frequently Asked Questions',
  subtitle:
    'Quick, helpful answers for parents and students about our 3 Robotics Levels, 3 Python Levels, ages, kits, and Maadi classes!',
  faq_items: [
    {
      category: 'Kids & Teens Courses',
      question: 'Should my child start with Robotics Level 1 or Python Level 1?',
      answer:
        'Both are beginner-friendly with zero prior experience needed! If your child loves building physical gadgets, wiring LEDs, and driving a Bluetooth car, start with Robotics Level 1. If they love games, puzzles, and computer coding, start with Python Level 1—many of our Maadi students take both!',
    },
    {
      category: 'Kids & Teens Courses',
      question: 'How many sessions is each level, and what do students build?',
      answer:
        'Each level (Robotics Levels 1, 2, 3 and Python Levels 1, 2, 3) is 12 hands-on sessions. In Robotics Level 1 they build an Ambulance Siren, Smart Home lights, and a Bluetooth RC Car; in Level 2 an Ultrasonic Radar & Secret Knock Lock; and in Level 3 an IoT Weather Station & Color-Sorting Robotic Arm!',
    },
    {
      category: 'Kids & Teens Courses',
      question: 'Does each student get their own robotics components kit?',
      answer:
        'Yes! Every student works hands-on with our RL Robotics Kit (Arduino UNO, breadboard, motors, H-Bridge, Bluetooth module, sensors, and chassis) so they build and wire everything themselves.',
    },
    {
      category: 'Booking & Pricing',
      question: 'How do I book a class or ask about the next starting group in Maadi?',
      answer:
        "Click any 'Book on WhatsApp' button on the site or visit our Facebook page (facebook.com/RoboticsLabMaadi) to message us directly—we'll help pick the right age group and schedule for your child!",
    },
    {
      category: 'Hardware Prototyping',
      question: 'Do you also build custom hardware prototypes and graduation/startup projects?',
      answer:
        'Yes! Alongside our kids & teens courses, our engineering team offers custom PCB design, 3D printing, CAD enclosures, and Arduino/ESP32/STM32 prototyping in Maadi.',
    },
  ],
};
