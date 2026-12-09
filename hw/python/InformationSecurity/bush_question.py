import fitz  # PyMuPDF
import re
import sys

def extract_text_from_pdf(pdf_path):
    
    pdf_document = fitz.open(pdf_path)

    all_pages_text = ""
    for page_num in range(len(pdf_document)):
        page = pdf_document[page_num]
        all_pages_text += page.get_text()
    
    pdf_document.close()
    return all_pages_text

def extract_questions_and_answers(text):
    questions_with_answers = re.findall(r'(\d+\..+?\n(?:\(A\).+?\n)+)([A-D])', text, re.DOTALL)
    
    questions = [qa_pair[0].strip() for qa_pair in questions_with_answers]
    answers = [qa_pair[1].strip() for qa_pair in questions_with_answers]
    return questions, answers

def quiz_tool(questions, answers):
    
    total_questions = len(questions)
    correct_answers_count = 0
    incorrect_answers_info = []
    user_answers = []
    
    print(f"There are {total_questions} questions available.")
    
    questions.remove(questions[0])
    for i, question in enumerate(questions, start=1):
        ques = question.lstrip('0123456789. ')
        print(f"\n問題 {i}:\n{ques}\n")
        user_answer = input("輸入答案或跳過 (A/B/C/D/skip): ").strip().upper()
        
        if user_answer == 'SKIP':
            print("\n\n\t結算")
            break
        
        user_answers.append(user_answer)
        if user_answer == answers[i-1]:
            print("\nCorrect!\n---\n")
            correct_answers_count += 1
        else:
            print(f"\n答案錯誤...答案是{answers[i-1]}\n---\n")
            incorrect_answers_info.append((i, user_answer))
    
    
    print("\nQuiz Summary:")
    print(f"- 正確答案: {correct_answers_count}")
    print(f"- 錯誤答案: {len(incorrect_answers_info)}")
    print(f"- Questions not reached: {total_questions - len(user_answers)}")
    
   
    if incorrect_answers_info:
        print("\nYou answered the following questions incorrectly:")
        for question_num, user_answer in incorrect_answers_info:
            print(f"問題 {question_num}: 你的答案是: {user_answer}.")


if __name__ == "__main__":
    
    if len(sys.argv) < 2:
        print("Usage: python quiz_script.py /path/to/your/pdf")
        sys.exit(1)
        
    pdf_path = sys.argv[1]
    text = extract_text_from_pdf(pdf_path)
    
    questions, answers = extract_questions_and_answers(text)
    quiz_tool(questions, answers)

# C:/Python3/python.exe  bush_question.py {PDF path}