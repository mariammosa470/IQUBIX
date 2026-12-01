questions = {

    "Python": [
        {
            "question": "What is Python?",
            "options": ["Programming Language", "Operating System", "Browser", "Database"],
            "answer": "Programming Language"
        },
        {
            "question": "Which function displays output?",
            "options": ["input()", "print()", "show()", "display()"],
            "answer": "print()"
        },
        {
            "question": "Which symbol is used for comments?",
            "options": ["//", "#", "/*", "&"],
            "answer": "#"
        },
        {
            "question": "Which keyword defines a function?",
            "options": ["for", "def", "if", "while"],
            "answer": "def"
        },
        {
            "question": "Which data type stores whole numbers?",
            "options": ["String", "Float", "Integer", "Boolean"],
            "answer": "Integer"
        },
        {
            "question": "Which brackets are used for lists?",
            "options": ["()", "{}", "[]", "<>"],
            "answer": "[]"
        },
        {
            "question": "Which operator checks equality?",
            "options": ["=", "==", "!=", "+"],
            "answer": "=="
        },
        {
            "question": "Which function gets user input?",
            "options": ["print()", "input()", "len()", "type()"],
            "answer": "input()"
        },
        {
            "question": "Which keyword is used for conditions?",
            "options": ["if", "def", "break", "import"],
            "answer": "if"
        },
        {
            "question": "Which loop iterates over a sequence?",
            "options": ["for", "print", "input", "return"],
            "answer": "for"
        }
    ],

    "Technology": [
        {
            "question": "What does CPU stand for?",
            "options": ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Control Processing User"],
            "answer": "Central Processing Unit"
        },
        {
            "question": "Which device is used to store data?",
            "options": ["Monitor", "Hard Disk", "Keyboard", "Mouse"],
            "answer": "Hard Disk"
        },
        {
            "question": "What does RAM stand for?",
            "options": ["Random Access Memory", "Read Access Memory", "Run All Memory", "Rapid Action Module"],
            "answer": "Random Access Memory"
        },
        {
            "question": "Which of these is an operating system?",
            "options": ["Python", "Windows", "Google", "HTML"],
            "answer": "Windows"
        },
        {
            "question": "What does USB stand for?",
            "options": ["Universal Serial Bus", "United System Board", "User Service Box", "Universal Storage Base"],
            "answer": "Universal Serial Bus"
        },
        {
            "question": "Which device is used to display images?",
            "options": ["Printer", "Monitor", "Scanner", "Keyboard"],
            "answer": "Monitor"
        },
        {
            "question": "What is the main function of a router?",
            "options": ["Print documents", "Connect networks", "Store files", "Play music"],
            "answer": "Connect networks"
        },
        {
            "question": "Which one is a web browser?",
            "options": ["Google Chrome", "Windows", "Python", "Excel"],
            "answer": "Google Chrome"
        },
        {
            "question": "What does AI stand for?",
            "options": ["Automatic Internet", "Artificial Intelligence", "Advanced Input", "Applied Information"],
            "answer": "Artificial Intelligence"
        },
        {
            "question": "Which component is known as the brain of the computer?",
            "options": ["RAM", "CPU", "Monitor", "Mouse"],
            "answer": "CPU"
        }
    ],

    "General Knowledge": [
        {
            "question": "What is the capital of Egypt?",
            "options": ["Cairo", "Alexandria", "Giza", "Luxor"],
            "answer": "Cairo"
        },
        {
            "question": "How many days are in a week?",
            "options": ["5", "6", "7", "8"],
            "answer": "7"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["Earth", "Mars", "Venus", "Jupiter"],
            "answer": "Mars"
        },
        {
            "question": "How many months are in a year?",
            "options": ["10", "11", "12", "13"],
            "answer": "12"
        },
        {
            "question": "What is the largest ocean?",
            "options": ["Atlantic", "Indian", "Pacific", "Arctic"],
            "answer": "Pacific"
        },
        {
            "question": "Which animal is known as the King of the Jungle?",
            "options": ["Tiger", "Lion", "Elephant", "Bear"],
            "answer": "Lion"
        },
        {
            "question": "Which is the largest continent?",
            "options": ["Africa", "Europe", "Asia", "Australia"],
            "answer": "Asia"
        },
        {
            "question": "How many legs does a spider have?",
            "options": ["4", "6", "8", "10"],
            "answer": "8"
        },
        {
            "question": "Which language is spoken in Brazil?",
            "options": ["English", "Spanish", "Portuguese", "French"],
            "answer": "Portuguese"
        },
        {
            "question": "What is the largest planet in our solar system?",
            "options": ["Earth", "Mars", "Jupiter", "Venus"],
            "answer": "Jupiter"
        }
    ]
}


def get_questions(category):
    return questions.get(category, [])