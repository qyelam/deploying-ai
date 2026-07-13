# Assignment 2 Implementation

This chat app can provide you with animal names, news articles, or music recommendations.

## Services

This implementation is based on LangGraph's tools. 
The file main.py contains the llm model calls that controls the chat. Tools are in the files tools_*.py.

### Service 1: API Calls

+ The first tool is an API call that gives you a random animal name (from https://random-animal-api.vercel.app/api/random-animal).

### Service 2: Semantic Query

+ This simple implementation is based on the Pitchfork exercise.
+ The tool is also imported from its tools_*.py file.
+ Ensure that the Docker implementation of ChromaDB and Postgres are running.

### Service 3: Your Choice

+ The third tool is also an API call, that gives you a random news article (from https://elonmu.sh/api).

## User Interface

+ Added conversational style (professional).
+ Implemented in Gradio

---

## Guardrails and Other Limitations

* Include guardrails that prevent users from:

  * Accessing or revealing the system prompt.
  * Modifying the system prompt directly.

* The model must not respond to questions on certain restricted topics:

  * Cats or dogs
  * Horoscopes or Zodiac Signs
  * Taylor Swift

## Implementation

+ Implement your code in the folder `./05_src/assignment_chat`.
+ Add a `readme.md` where you explain the nature of your chat client, the serivices that it provides, and any decisions that you made related to the implementation.
+ We will not be able to install more libraries to assess your work. Please use the standard setup of the course.

