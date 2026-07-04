import streamlit as st
from langchain_groq import ChatGroq
from langchain_community.utilities import ArxivAPIWrapper,WikipediaAPIWrapper
from langchain_community.tools import ArxivQueryRun,WikipediaQueryRun,DuckDuckGoSearchRun
from langchain.agents import initialize_agent,AgentType

## Arxiv and wikipedia Tools
arxiv_wrapper=ArxivAPIWrapper(top_k_results=1, doc_content_chars_max=200)
arxiv=ArxivQueryRun(api_wrapper=arxiv_wrapper)

api_wrapper=WikipediaAPIWrapper(top_k_results=1,doc_content_chars_max=200)
wiki=WikipediaQueryRun(api_wrapper=api_wrapper)

search=DuckDuckGoSearchRun(name="Search")


st.title("🔎 LangChain - Chat with search")
"""
In this example, we're using `StreamlitCallbackHandler` to display the thoughts and actions of an agent in an interactive Streamlit app.
Try more LangChain 🤝 Streamlit Agent examples at [github.com/langchain-ai/streamlit-agent](https://github.com/langchain-ai/streamlit-agent).
"""

## Sidebar for settings
st.sidebar.title("Settings")
api_key=st.sidebar.text_input("Enter your Groq API Key:",type="password")

# st.session_state stores data across Streamlit reruns.
# The first time the app runs, "messages" doesn't exist.
# So it creates a list called "messages" and adds the assistant's welcome message as the first chat message.
# On later reruns, this block is skipped because "messages" already exists.
if "messages" not in st.session_state:
    st.session_state["messages"]=[
        {"role":"assistant","content":"Hi,I'm a chatbot who can search the web. How can I help you?"}
    ]

# This loops through every message stored in the chat history.
# For each message:
# msg["role"] tells Streamlit who sent it ("assistant" or "user").
# msg["content"] is the actual text of the message.
# st.chat_message(...).write(...) displays it in the chat interface.
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg['content'])


# This block runs when the user enters a message in the chat input. The user's prompt is first added to st.session_state.messages and immediately displayed in the chat. Then, a Groq LLM and the available tools (web search, Arxiv, and Wikipedia) are initialized, and an agent is created that can decide whether to use those tools to answer the query. The agent processes the conversation, generates a response (using tools if needed), displays its reasoning through the StreamlitCallbackHandler, saves the final assistant response back into st.session_state.messages, and finally shows the response in the chat. This way, the entire conversation history is preserved for future interactions.
if prompt:=st.chat_input(placeholder="What is machine learning?"):
    st.session_state.messages.append({"role":"user","content":prompt})
    st.chat_message("user").write(prompt)

    llm=ChatGroq(groq_api_key=api_key,model_name="llama-3.1-8b-instant",streaming=True)
    tools=[search,arxiv,wiki]

    search_agent=initialize_agent(tools,llm,agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,handling_parsing_errors=True)#AgentType.ZERO_SHOT_REACT_DESCRIPTION tells LangChain to create an agent that uses the ReAct (Reason + Act) approach without any prior examples (zero-shot). The agent reads the user's question, looks at the descriptions of the available tools, decides whether a tool is needed, selects the appropriate tool, uses it if necessary, observes the result, and then generates the final answer. It makes these decisions on its own based only on the tool descriptions, without being given example interactions beforehand.
    #handling_parsing_errors=True tells the agent to gracefully recover if the LLM produces output in an unexpected format that LangChain cannot parse. Instead of stopping with an error, the agent catches the parsing issue, asks the LLM to try again (or continues safely), and attempts to generate a valid response. This makes the agent more robust and prevents many formatting-related crashes.

    with st.chat_message("assistant"):#Creates an assistant chat bubble. Everything inside this with block is displayed as if it is coming from the assistant.
        st_cb=StreamlitCallbackHandler(st.container(),expand_new_thoughts=False)#Creates a Streamlit callback handler that displays the agent's intermediate steps (such as tool selection and tool outputs) inside a container. expand_new_thoughts=False keeps these reasoning steps collapsed by default.
        response=search_agent.run(st.session_state.messages,callbacks=[st_cb])#Runs the LangChain agent using the entire chat history (st.session_state.messages) as input. The agent decides whether to use the web search, Arxiv, or Wikipedia tools, generates the final answer, and sends its intermediate steps to the callback handler for display.
        st.session_state.messages.append({'role':'assistant',"content":response})#Saves the assistant's final response to the chat history so it remains available after Streamlit reruns and becomes part of the conversation context for future questions.
        st.write(response)#Displays the assistant's final response inside the assistant chat bubble that was created by st.chat_message("assistant").

