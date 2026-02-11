from sambanova import SambaNova

client = SambaNova(
    api_key="59b640f1-85dd-4105-96e4-85fe0b52efaf",
    base_url="https://api.sambanova.ai/v1",
)

response = client.chat.completions.create(
    model="ALLaM-7B-Instruct-preview",
    messages=[{"role":"system","content":"You are a virtual assistant named jarvis skilled in general tasks like alexa"},
              {"role":"user","content":"what is coding"}],
    temperature=0.1,
    top_p=0.1
)

print(response.choices[0].message.content)