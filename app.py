from service import process_question

question = input("Ask Question: ")

response = process_question(question)

print("\nResponse:")
print(response)