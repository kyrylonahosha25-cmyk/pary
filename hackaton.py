from base64 import encode
from functools import cmp_to_key
from tokenize import cookie_re
import google.generativeai as genai
import random
import json
import time
import math
import webbrowser
import pyautogui
from tiktokauto import scrolling
import generator

genai.configure(api_key='AIzaSyCvmhsaVShdEe_Ia5y3ZydJ0bwr8qqGhlI')

logins = []
data_users = {}
result_tests = {}
QUESIONS = 10
BOTS = 2

def gener_hash(idex, i, j):
    some = round(math.log(len(str(i)), 0.8))
    cnt = some * ((pow(2, idex) + (ord(i) * pow(63, ord(i)) + (j % 59))) % 3)
    return cnt

def gener_rules(login):
    for j in range(50):
        new_login = ""
        for idex, i in enumerate(login):
            new_login += i
            try:
                if (gener_hash(idex, i, j)) == 1:
                    new_login += chr(random.randint(30, 80))
            except:
                pass
    return new_login

def registry():
    login,pasword,Ip=str(input()).split()
    while True:
        if login in logins:
            print("This login was already used :(")
            login = gener_rules(login)
    logins.append(login)
    data_users[login] = {"password": password, "ip": IP}
    result_tests[login] = []

def enumerate_names():
    data_names = []
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                clean_name = m.name.replace('models/', '')
                data_names.append(clean_name)
        return data_names[:BOTS]
    except Exception as e:
        return []

def scroll():
    scrolling()

def start_bots():
    with open('questions.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        number = 1
        for item in data:
            if number == QUESIONS:
                break
            prompt = (
                f"Question: {item['question']}\n"
                f"A: {item['A']}\n"
                f"B: {item['B']}\n"
                f"C: {item['C']}\n"
                f"D: {item['D']}\n\n"
                "INSTRUCTION: Return ONLY the letter of the correct answer (A, B, C, or D). Do not write definitions."
            )
            for name in enumerate_names():
                model = genai.GenerativeModel(name)
                start_time = time.time()
                try:
                    response = model.generate_content(prompt)
                    end_time = time.time()
                    duration = end_time - start_time
                    response_text = response.text.strip()
                except:
                    response_text = "WRONG"
                    duration = 0

                is_ok = False
                correct_letter = item["answer"]
                if response_text == correct_letter:
                    is_ok = True

                if name not in result_tests:
                    result_tests[name] = []

                result_tests[name].append((is_ok, duration, number))
                print(name, result_tests[name])
            number = number + 1

def show(login):
    if login not in result_tests: return
    login_total_time = 0
    login_good_answeers = 0
    N = len(result_tests[login])
    names = enumerate_names()
    if not names: return
    leader = []
    for bot in names:
        bot_total_time = 0
        bot_good_answera = 0
        if bot in result_tests:
            for i in result_tests[bot]:
                bot_total_time += i[1]
                if i[0]: bot_good_answera += 1
                if i[2] == N:
                    break
        leader.append((bot, bot_total_time, bot_good_answera))

    for i in result_tests[login]:
        login_total_time += i[1]
        if i[0]: login_good_answeers += 1
    leader.append((login, login_total_time, login_good_answeers))

    def cmp(a, b):
        if a[1] == b[1]:
            return a[2] < b[2]
        return a[2] > b[2]
    leader = sorted(leader, key=cmp_to_key(cmp))

    print("leaderboad:")
    p = 1
    for i in leader:
        print(f"{p}. {i[0]}  {i[1]}  {i[2]}")
        p += 1

correct_cnt = 0

def to_questions(login):
    global correct_cnt
    number_cnt = 1
    stats = []
    mas = []
    with open('questions.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        for item in data:
            question_text = item["question"]
            option_a = item["A"]
            option_b = item["B"]
            option_c = item["C"]
            option_d = item["D"]
            correct_letter = item["answer"]

            print(f"{number_cnt}, {question_text}")
            print(f"A - {option_a}")
            print(f"B - {option_b}")
            print(f"C - {option_c}")
            print(f"D - {option_d}")

            start_time = time.time()
            end_time = None
            try:
                inp = input("Write your answer to the question above: ").strip().upper()
                end_time = time.time()
                if inp != 'A' and inp != 'B' and inp != 'C' and inp != 'D':
                    raise ValueError("You are monkey")
            except ValueError as e:
                print(f"Error spotted by us! : {e}")
                continue

            is_ok = False
            if inp == correct_letter:
                is_ok = True
                correct_cnt = correct_cnt + 1

            if is_ok == False:
                generator.gener()

            if is_ok:
                mas.append(number_cnt)

            if len(mas) > 0 and (number_cnt - mas[-1] >= 10):
                print("You need some rest Brother !!!!")
                scroll()

            duration = end_time - start_time
            stats.append((is_ok, duration, number_cnt))
            number_cnt = number_cnt + 1
            result_tests[login] = stats
            show(login)

LIBRARY = {
    "Python Basics (Variables, Loops, Functions)": "https://perso.limsi.fr/pointal/_media/python:cours:mementopython3-english.pdf",
    "Discrete Math & Set Theory": "https://people.math.ethz.ch/~halorenz/4students/Literatur/BookHrbacekJech.pdf",
    "World Geography (Maps & Capitals)": "https://www.cia.gov/the-world-factbook/static/9d57a22455799738c8c5c7d08c58066e/world-map-political.pdf",
    "English Grammar Guide": "https://www.talkenglish.com/grammar/grammar-chart.aspx"
}

def get_ai_recommendation(question, wrong_answer, correct_answer):
    genai.configure(api_key='AIzaSyCvmhsaVShdEe_Ia5y3ZydJ0bwr8qqGhlI')
    model = genai.GenerativeModel('gemini-1.5-flash')
    print(f"\n🤔 Аналізую твою помилку за допомогою Gemini...")
    books_list_text = "\n".join(LIBRARY.keys())
    prompt = f"""
    The student failed a quiz question.
    Question: "{question}"
    Student's Wrong Answer: "{wrong_answer}"
    Correct Answer: "{correct_answer}"
    Here is the list of available books in our library:
    {books_list_text}
    TASK: Analyze the mistake. Which SINGLE book from the list above is the best resource to help the student?
    CRITICAL: Return ONLY the exact name of the book as it appears in the list. Do not write any other text.
    """
    try:
        response = model.generate_content(prompt)
        suggested_book = response.text.strip()
        return suggested_book
    except Exception as e:
        print(f"AI ERROR: {e}")
        return None

def open_book_url(book_name):
    print("You are a failure, you need to read books!")
    for book_name in LIBRARY.keys():
        url = LIBRARY[book_name]
        print(f"'{book_name}'")
        time.sleep(2)
    print("Learn python bro)")

to_questions(registry())

if correct_cnt == 0:
    print("File is deleted :)")
    with open('questions.json', 'w', encoding='utf-8') as f:
        json.dump([], f)
    open_book_url(None)