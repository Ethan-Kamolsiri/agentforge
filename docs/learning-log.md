# Learning log

## Dec 14
### What an LLM does?
An LLM takes a input and predicts the next token (a word or a piece of a word) to occur, it is determined by the parameters/weights contained inside of the LLM. What an LLM does is it takes that ability and repeats the calculation many times so you get back sentences not just the next word predicted. We get those weights through pre-training the model and correcting the mistakes the models make using some mathmatical operation like backpropagation. Once pretraining is completed the weights are frozen.
### Why an AI agent needs tools?
AI agents needs tools to better solve specfic problems. Because LLM's weights are frozen it only can do what it was taught to do, to help the agent gain more context on task we give it the ability to use tools. Reading files, running test, and the ability to check its work are all abilites gained when connecting AI agents to the tools. The tools themselves are not operated by the agent but instead called upon by the agent run on there own and the AI agent can view the outputs of the tool.  
