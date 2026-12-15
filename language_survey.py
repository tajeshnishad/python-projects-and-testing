from survey import Annonymous_Survey
question = "\nWhat language did you first learn to speak?"
language_survey = Annonymous_Survey(question)

language_survey.show_question()
print("Enter 'q' anytime to quit.\n")
while True:
    response = input("Language: ")
    if response == 'q':
        break
    language_survey.store_response(response)

print(f"\nThank you to everyone who participated in the survey.")
language_survey.show_results()