# Assignment 2

This assigmnet is just a questionaire.

A = can code independently
B = can code under supervision
C = have little or no understanding

## Where would you rate yourself on (LLM, Deep Learning, AI, ML):

Answer: A.

I have built applications that use LLM, including a very recent project
I undertook. It is an AI harness for LLMs, where user can fully define their
own agent with it's own loop and heartbeat systems, custom tools, etc.

## What are the key architectural components to create a chatbot based on LLM? Please explain the approach on a high-level

Answer: To create LLM based chatbot, developer needs an API to embed it on
the chatbot's loop. Depending on the capability, it can vary in complexity.
For example, a simple chatbot with no tool calls doesn't require anything more
than a loop that keeps track of the previous messages and send them with the new
message in the correct JSON format. The API call depends on the type of API
the developer is using, whether it's OpenAI compatible, Gemini Compatible or
Claude compatible.

LLM requires sending the entire thread of conversation for it to generate answer
and if the chat exceeds the context window of the given LLM, the previous conversation
must be compressed to retain usability.

A complex chatbot with tool calls will require defining tools the LLM can call and
making it available to the LLM. It is required not just for complex toolcalls but
for simple ones, such as web search.

## Please explain vector databases. If you were to select a vector database for a hypothetical problem (you may define the problem) which one will you choose, and why

Answer: Vector Database is a kind of database which, instead of storing data
directly, stores the vector representation of the data, which is basically an array.
This allows quick lookup of data, not by searching directly for the keywords, instead
by meaning and intent. I would prefer using pgvector extension over PostgreSQL due
to it's already mature structure. This also reduces the overhead of managing multiple
database management systems. Developer can keep one DBMS, which is PostgreSQL and
extend it via pgvector.
