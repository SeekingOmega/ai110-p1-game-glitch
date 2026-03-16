# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

- What did the game look like the first time you ran it?
- List at least two concrete bugs you noticed at the start  
  (for example: "the hints were backwards").

1. The `new game` button only refresh the `attempts left` and `secret` but doesn't let me play the game again. Unless I refresh the webpage
2. When I start the app, the app already count 1 attempt I didn't make
3. The hints are the opposite of the direction I need to guess
4. for certain input like `100` or `9`, the app will give random hint and doesn't stay consistent even though the input is unchanging
5. When I switch between mode, only the `attempts left` number reset, not the range or the secret or the attempts I have made.
6. History in the dev debug info section doesn't record my first guess

---

## 2. How did you use AI as a teammate?

- Which AI tools did you use on this project (for example: ChatGPT, Gemini, Copilot)?
- Give one example of an AI suggestion that was correct (including what the AI suggested and how you verified the result).
- Give one example of an AI suggestion that was incorrect or misleading (including what the AI suggested and how you verified the result).

I used claude code for this project. One example of the AI was correct was that it correctly initialize the attempts number to `0`. However, the test it gave was incorrect because in the test function, it just initialize a local varaible and test against that local variable. I have to prompt it to actually run the streamlit app and test the app session state.

Another thing that broke was the commit messages the AI gave. When there's a `""` in the commit message. The AI doesn't escape the quotation mark, which stop my from running the commit command if I just blindly copy and paste.

---

## 3. Debugging and testing your fixes

- How did you decide whether a bug was really fixed?
- Describe at least one test you ran (manual or using pytest)  
  and what it showed you about your code.
- Did AI help you design or understand any tests? How?

I did 3 things to examine if the bug is fixed: 
1. closely examine the logic of the code changes that claude suggested
2. study the logic of the test cases claude suggested to see if it actually tests the thing it's supposed to and then run the test
3. end to end test: run the app and test the feature manually

AI helped me with the tests that deal with sesstion states because I didn't know how to write test code that runs a test instance of the app and inspect session state of that instance.

---

## 4. What did you learn about Streamlit and state?

- How would you explain Streamlit "reruns" and session state to a friend who has never used Streamlit?

Every time you interact with a Streamlit app, the entire script re-runs from top to bottom. Normal variables get wiped, so Streamlit gives you session_state to hold onto values across those reruns. The tricky part is that the order your code runs matters: if you read session_state before you update it in the same run, you'll see stale data, which is exactly why the debug panel wasn't showing the first guess mentioned in bug #6.

---

## 5. Looking ahead: your developer habits

- What is one habit or strategy from this project that you want to reuse in future labs or projects?
  - This could be a testing habit, a prompting strategy, or a way you used Git.
- What is one thing you would do differently next time you work with AI on a coding task?
- In one or two sentences, describe how this project changed the way you think about AI generated code.

I will start follow the flow I mentioned in section 3 religiously to make sure I don't blindly trust AI code. Also, I didn't have a habit of making 1 commits per bug fixes or feature before. I'll start doing that now. And `escape quotation marks in the commit messages you give me` is making it to all my future `CLAUDE.md`

AI code, while can seem impressive, at times can be misleading and have superfical affect like how it claim to test a feature in the app, but all it did was initialize a local variable in the test function that has no connection to the app, test against that local var, and claimed that it has tested the app

---

## Please check my commit history to see the work for optional extensions challenge #3.
