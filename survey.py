class Annonymous_Survey:
    def __init__(self,question):
        self.question = question
        self.response = []

    def show_question(self):
        print(f"{self.question}")

    def store_response(self,new_response):
        self.response.append(new_response)

    def show_results(self):
        print("Survey Results: ")
        for response in self.response:
            print(f"- {response}")

# Exercise A: Smart Thermostat