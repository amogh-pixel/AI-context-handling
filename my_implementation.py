import ollama
import copy

Model = "gemma3:4b"
context = 8192

def AIReply(messages):
    response = ollama.chat(
        model = Model,
        messages = messages,
        options = {"num_ctx":context},
        keep_alive=-1
    )
    reply = response.message.content
    in_tokens = response.prompt_eval_count or 0
    return reply, in_tokens

def summarize(messages):
    system = """
            Summarise this conversation using as 
            few tokens as possible while preserving all
            information necessary to continue it naturally. 
            Retain important user facts, preferences, goals,
            technical details, numbers, decisions, corrections, 
            ongoing projects, mistakes, and unresolved questions.
            Distinguish user statements, AI claims, and independently
            verified facts. Never present assumptions or AI-generated 
            claims as verified facts. Preserve important contradictions 
            and corrections. Remove repetition, greetings, filler, and 
            irrelevant details. Do not invent or infer missing information.
            Prioritise information by future usefulness. Clearly state 
            completed work and remaining tasks. Use compact headings and 
            bullet points. Keep the summary within 25% of the available 
            context window, leaving sufficient room for future conversation.
            Output only the summary.
        """
    prompt = [
        {"role": "system", "content": system},
        {"role": "user", "content": str(messages)}
    ]
    response = ollama.chat(
        model = Model,
        messages= prompt,
        options = {"num_ctx":context,"num_predict": 2048},
        keep_alive=-1
    )
    answer = response.message.content
    return answer
system_prompt = "you're a helpful assistant"
messages = [
    {"role":"system","content":system_prompt}
]
while True:
    user = input("Amogh:")
    if user.lower() == "exit":
        break
    messages.append({"role":"user","content":user})
    print("Thinking.....")
    reply,in_tokens= AIReply(messages)
    print(f"\n{Model}:{reply}\n")
    messages.append({"role":"assistant","content":reply})
    if in_tokens>=5600:
        print("Context window full! summarizing the chat to continue!\n Please wait this may take some time.")
        summary = summarize(messages=messages)
        archive = copy.deepcopy(messages)
        messages = [{"role":"system","content":system_prompt + "Previous chat summary\n" + summary}]
        print("Sorry for the interruption! you're now good to go!")