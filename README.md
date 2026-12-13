# AI-context-handling
This project allows us to have longer chats without needing to have big context windows

Let me explain, we all know that if we're doing a long complex project. Either it be coding, simulation or anything, if we are doing it with AI agent/assistant, it needs to remember everything we have done so far and follow it, but that needs big context window.
And with big context window comes big RAM requirements, with the RAM shortage we have, we all can't afford for a massive RAM upgrade.
People use AI agents with cloud AIs, there you don't have context window problem, but here I am dealing with local AIs
So I implemented this "Summarization" method, you are doing your usual chat, you're in flow, when your context window is about to get full, this code will track the token usage, and as to how close you're to "context window full".
When you're close  to it, it will stop, take the chat, summarize it, clear the context window, loads up the system prompt and the summary, and you're good to go! You can continue talking without AI forgetting what you said/were doing.

I have only 16GB RAM, and enabled only 8K context window, if you have a more powerful PC, with more capacity, or don't like so many print statements, make the changes as per your needs.
