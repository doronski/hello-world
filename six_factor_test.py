# Six Factor Personality Test (HEXACO)
# This script administers a short questionnaire
# and computes average scores for each of the six factors.

QUESTIONS = {
    'Honesty-Humility': [
        "I wouldn't use flattery to get a raise or promotion at work.",
        "I rarely hold a grudge, even against people who have badly wronged me.",
        "I wouldn't pretend to like someone just to get that person to do favors for me.",
        "If I knew that I could never get caught, I would be willing to steal a million dollars.",
        "I think that I am entitled to more respect than the average person is."
    ],
    'Emotionality': [
        "I would feel afraid if I had to travel in bad weather conditions.",
        "I sometimes can't help worrying about little things.",
        "I get very anxious when waiting to hear about an important decision.",
        "I sometimes feel that I'm a worthless person.",
        "I feel like crying when I see other people crying."
    ],
    'eXtraversion': [
        "I feel reasonably satisfied with myself overall.",
        "I feel that I am an unpopular person.",
        "On most days, I feel cheerful and optimistic.",
        "I often feel as though I'm bursting with energy.",
        "I like to talk with people."  
    ],
    'Agreeableness': [
        "I rarely hold a grudge, even against people who have badly wronged me.",
        "People sometimes tell me that I am too critical of others.",
        "I tend to be lenient in judging other people.",
        "I have sympathy for people who are less fortunate than I am.",
        "I am usually quite flexible in my opinions when people disagree with me."
    ],
    'Conscientiousness': [
        "I plan ahead and organize things, to avoid scrambling at the last minute.",
        "When working, I often set ambitious goals for myself.",
        "I often push myself very hard when trying to achieve a goal.",
        "I make decisions based on the feeling of the moment rather than on careful thought.",
        "I work very hard to avoid making mistakes." 
    ],
    'Openness to Experience': [
        "I have a lot of creativity.",
        "I prefer jobs that are simple and straightforward over jobs that require complex thought.",
        "I enjoy intellectual discussions.",
        "I consider myself somewhat of an intellectual.",
        "I would like to learn many things, for the fun of it."  
    ]
}

SCALE_PROMPT = "Please answer on a scale from 1 (Strongly Disagree) to 5 (Strongly Agree).\n"


def ask_question(question: str) -> int:
    while True:
        try:
            response = int(input(question + " "))
            if 1 <= response <= 5:
                return response
            else:
                print("Enter a number from 1 to 5.")
        except ValueError:
            print("Enter a valid integer from 1 to 5.")


def run_test():
    print("Six Factor Personality Test")
    print(SCALE_PROMPT)
    scores = {factor: [] for factor in QUESTIONS}
    for factor, items in QUESTIONS.items():
        print(f"\nFactor: {factor}")
        for item in items:
            answer = ask_question(item)
            scores[factor].append(answer)
    print("\nResults:")
    for factor, answers in scores.items():
        avg = sum(answers) / len(answers)
        print(f"{factor}: {avg:.2f} / 5")


if __name__ == "__main__":
    run_test()
