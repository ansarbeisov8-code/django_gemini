
import os
from django.shortcuts import render
from google import genai


def home(request):
    answer = ""
    question = ""

    if request.method == "POST":
        question = request.POST.get("question", "").strip()

        if question:
            try:
                client = genai.Client(
                    api_key=os.getenv("GEMINI_API_KEY")
                )

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=question
                )

                answer = response.text

            except Exception as e:
                answer = f"Ошибка Gemini: {e}"

    return render(request, "chat/index.html", {
        "answer": answer,
        "question": question
    })
	