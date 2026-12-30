# Learning log

## Dec 14

### What does an LLM do?
An LLM takes an input and predicts the next token (a word or a piece of a word), based on the parameters/weights inside the model. It repeats that prediction many times, so you get back whole sentences, not just one word. The weights come from pre-training the model and correcting its mistakes with a mathematical method called backpropagation. Once training is done, the weights are frozen.

### Why does an AI agent need tools?
Because an LLM's weights are frozen, it can only do what it learned in training. Tools give the agent more context and the ability to act: reading files, running tests, and checking its own work. The agent doesn't run the tools itself. It asks for a tool, the tool runs on its own, and the agent reads the output to decide what to do next.

## Dec 15

### What is an agent loop, and what are its stop conditions?
An agent loop is the backbone of an agent. The loop has the model repeat a set of steps to work toward a goal. Through tools, LLMs can request programs to do certain tasks. The loop stops if either of two things is true: one, it has run n times, which is `MAX_TURNS` in my program; two, the model replies with text and calls no tools.

### Who actually runs a tool, the model or your code?
The model only requests a tool to be used, and my code runs it. A model can only request tools from the menu you give it.

### What surprised you running it on an 8B model?
Running it locally, I expected slower responses. The first turn took about 90 seconds to load the model, but the rest only took about 40 seconds. Because the instruction was to "explain the bug and the fix," the model found the bug but couldn't fix it, since it had no tool to edit files. The loop stopped because the model responded in text.

## Dec 16

### Permissions vs CLAUDE.md
Claude Code permissions are rules in `.claude/settings.json` that deny, ask, or allow specific actions, like reading `.env` or running `git push`. Claude Code enforces them before a tool runs, checking deny first, then ask, then allow, so a deny always wins. `CLAUDE.md` is different: it's guidance loaded into every session, and the model can still ignore it. Research ([Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)) found that context files often don't improve results and raise cost by over 20%, so CLAUDE.md should hold just enough information: things the agent can't learn from the code, like my intentional sandbox bug, and not summaries it could read itself.

 
 