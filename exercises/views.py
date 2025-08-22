import os
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def chemistry(request):
    generated = None
    prompt = ""
    difficulty = request.GET.get("difficulty") or request.POST.get("difficulty") or "medium"

    if request.method == "POST":
        prompt = request.POST.get("prompt", "").strip()

        # --- PLACE YOUR OWN GENERATION (OpenAI) HERE ---
        # from openai import OpenAI
        # api_key = os.getenv("OPENAI_API_KEY")
        # if api_key:
        #     client = OpenAI(api_key=api_key)
        #     msg = f"Create {difficulty} chemistry practice exercise(s) for: {prompt}. Provide questions and answers."
        #     resp = client.chat.completions.create(
        #         model="gpt-4o-mini",
        #         messages=[{"role":"user","content":msg}],
        #         max_tokens=800,
        #     )
        #     generated = resp.choices[0].message.content
        # else:
        #     generated = "Set OPENAI_API_KEY in env to enable generation."

        generated = f"[Placeholder] Generate {difficulty} chemistry exercises for: {prompt}"

    return render(request, "exercises/chemistry.html", {
        "generated": generated,
        "prompt": prompt,
        "difficulty": difficulty,
    })
