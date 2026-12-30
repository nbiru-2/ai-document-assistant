from ollama import chat

# response = chat(
#     model="qwen2.5:1.5b",
#     messages=[
#         {
#             "role": "user",
#             "content": "What is Python?"
#         }
#     ]
# )

# print(response.message.content)


def ask_ai(question):
    response=chat(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "user",
                "content": question

            }
        ]
    )
    return response.message.content

print(ask_ai("what is love ?"))