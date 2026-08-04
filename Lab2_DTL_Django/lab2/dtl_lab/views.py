from django.shortcuts import render
import datetime


def home(request):
    """Landing/navigation page linking to the 3 projects."""
    return render(request, 'dtl_lab/home.html')


# ---------------------------------------------------------------
# Project 1: Profile Card  -> focuses on DTL VARIABLES
# ---------------------------------------------------------------
def profile_card(request):
    context = {
        'student': {
            'name': 'Mohab',
            'major': 'Computer Science',
            'university': 'Tanta University',
            'year': 2,
            'gpa': 3.2,
            'skills': ['Python', 'Machine Learning', 'Data Analysis', 'Django'],
            'is_available_for_internship': True,
        },
        'today': datetime.date.today(),
    }
    return render(request, 'dtl_lab/profile_card.html', context)


# ---------------------------------------------------------------
# Project 2: Mini Store  -> focuses on DTL FILTERS
# ---------------------------------------------------------------
def store(request):
    products = [
        {'name': 'wireless mouse', 'price': 12.5, 'stock': 34, 'desc': 'A smooth wireless mouse with adjustable DPI settings for gaming and office work.', 'added': datetime.date(2026, 1, 12)},
        {'name': 'mechanical keyboard', 'price': 45.999, 'stock': 0, 'desc': 'RGB backlit mechanical keyboard with blue switches and a detachable USB-C cable.', 'added': datetime.date(2026, 3, 5)},
        {'name': 'usb-c hub', 'price': 19.9, 'stock': 12, 'desc': 'A compact 6-in-1 USB-C hub supporting HDMI, SD card, and fast data transfer.', 'added': datetime.date(2026, 6, 20)},
        {'name': '', 'price': 9.0, 'stock': 5, 'desc': 'Unnamed accessory, needs a proper product title before publishing.', 'added': datetime.date(2026, 7, 1)},
    ]
    context = {'products': products, 'store_name': 'DTL Mini Store'}
    return render(request, 'dtl_lab/store.html', context)


# ---------------------------------------------------------------
# Project 3: Quiz Game -> focuses on DTL TAGS
# ---------------------------------------------------------------
QUESTIONS = [
    {'q': 'What does DTL stand for?', 'choices': ['Django Template Language', 'Data Transfer Layer', 'Direct Table Lookup'], 'answer': 'Django Template Language'},
    {'q': 'Which tag is used for loops in Django templates?', 'choices': ['{% loop %}', '{% for %}', '{% each %}'], 'answer': '{% for %}'},
    {'q': 'Which symbol wraps a template variable?', 'choices': ['{{ }}', '{% %}', '{# #}'], 'answer': '{{ }}'},
    {'q': 'Which filter converts text to uppercase?', 'choices': ['upper', 'capitalize', 'title'], 'answer': 'upper'},
]


def quiz(request):
    score = None
    answers = {}
    if request.method == 'POST':
        score = 0
        for i, item in enumerate(QUESTIONS):
            chosen = request.POST.get(f'q{i}')
            answers[i] = chosen
            if chosen == item['answer']:
                score += 1

    context = {
        'questions': QUESTIONS,
        'score': score,
        'answers': answers,
        'total': len(QUESTIONS),
    }
    return render(request, 'dtl_lab/quiz.html', context)
