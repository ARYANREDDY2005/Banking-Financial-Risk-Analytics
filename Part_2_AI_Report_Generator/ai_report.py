import ollama

from prompt_templates import (
    executive_summary_prompt,
    insights_prompt,
    qa_prompt
)


def generate_executive_summary(kpis):

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": executive_summary_prompt(kpis)
            }
        ]
    )

    return response["message"]["content"]


def generate_insights_and_recommendations(kpis):

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": insights_prompt(kpis)
            }
        ]
    )

    return response["message"]["content"]


def ask_ai_question(question, kpis):

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": qa_prompt(
                    question,
                    kpis
                )
            }
        ]
    )

    return response["message"]["content"]