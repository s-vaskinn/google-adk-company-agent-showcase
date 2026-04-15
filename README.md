# Project

In this project you will find 2 agent. One is provided as an example by [google](https://adk.dev/get-started/python). The other one I created myself to test how to make the agent call functions, also chained functions. 

I created it as minimal as possible to so that it does not require a lot of previous knowledge.

# Description of project

The project conain 2 agent using google large language models (llm). It is the lightweight gemini-2.5-flash language model. You make make use it up to a limit for free. Note that the credits are used very fast so you might hit the limit and have to wait to the next day to do more testing.

## Project Folder Structure

```
├── README.md
├── company_information_agent/
│   ├── agent.py
│   └── ...
├── my_agent/ 
│   ├── agent.py  
│   └── ...
├── requirements.txt
├── .env --> you have to make the .env-file yourself
├── .venv --> you have to make the .venv-folder yourself
└── other_files..
```

**company_information_agent** folder contains an agent that provides company information and suggests interest rates based on loan details.

**my_agent** folder conatins an agent that will answer question to the best of its knowledge.

# Steps to get started
0. Clone project. Start a terminal in the project folder.
1. Make a virtual python environment is recommended, but not requred. Run this in your terminal `python -m venv .venv`. 
2. Run `source .venv/bin/activate` to activate the virtual python environment.
3. Install the required dependencies by running `pip install -r requirements.txt` in your terminal.
4. Create a `.env` file in the project root and variable `GOOGLE_API_KEY={yourToken}`. [Link](https://aistudio.google.com/app/api-keys) to create API keys.
5. Run the agents in development user interface by running from the terminal `adk web --port 8000`
6. You should get a message in the terminal that the ADK Web Server started. Open a browser in with the link in the message.

You are now ready to experiment.

# Testing

### company_information_agent
1. Do you have information about Green Energy Solutions?
2. Green Energy Solutions want to take one million in loan. What interest should I suggest?
3. Smart Retail Group want to take 100000 more in loan. What interest should I suggest?

### helpfull_agent
No particular questions. It will answer to its best of abilities and try to be helpfull.

# Other

## Usefull links
Here is the rate limits: https://aistudio.google.com/rate-limit?timeRange=last-28-days

## Acknowledgement and sources
I followed this google guide: https://adk.dev/get-started/python
