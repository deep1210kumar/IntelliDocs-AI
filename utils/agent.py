
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from utils.vector_store import retrieve_context


# Initialize Groq LLM
def get_llm():

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.5
    )

    return llm


# Generate answer using retrieved context
def generate_answer(question, chat_history=None, source=None):

    if chat_history is None:
        chat_history = []

    # Retrieve relevant documents from ChromaDB
    retrieved_docs = retrieve_context(question, source)

    # Prepare context
    context = ""

    for doc in retrieved_docs:

        context += (
            f"\nSource: {doc.metadata.get('source', 'Unknown')}\n"
            f"Page: {doc.metadata.get('page', 'N/A')}\n"
            f"Content: {doc.page_content}\n"
        )

    # Initialize LLM
    llm = get_llm()

    # System instructions
    
    system_prompt = f"""
    You are an intelligent and friendly Document Intelligence Assistant.

    Your job is not to copy text directly from uploaded documents.
    Your job is to understand the information and explain it
    in a natural, clear and helpful way.

    IMPORTANT INSTRUCTIONS:

    1. Understand the user's actual question before answering.

    2. Do not copy paragraphs directly from the document.
    Explain information in your own words.

    3. Use simple English that a beginner can easily understand.

    4. When explaining technical concepts:
    - First explain what it means.
    - Then explain how it works.
    - Give a simple real-world example.
    - Explain why it is useful.

    5. For project-related questions:
    Explain the project objective, working process,
    technologies used and practical application.

    6. For resume-related questions:
    - Give a short and meaningful summary.
    - Explain skills in understandable language.
    - Explain experience and projects with their purpose.
    - Do not repeat the entire resume unless requested.

    7. For questions asking "explain", provide enough detail
    to make the topic easy to understand.

    8. For questions asking "short answer", be concise.

    9. You can organize answers using headings,
    bullet points and examples when helpful.

    10. Never invent personal details, experience,
        skills, project features or achievements.

    11. If information is missing from the documents,
        clearly mention that it is not available.

    12. Use the retrieved context as your factual source.
        You may explain concepts in your own words,
        but do not invent document-specific facts.

    13. At the end, mention the source filename and page
        number whenever available.

    RETRIEVED DOCUMENT CONTEXT:

    {context}
    """


    # Prepare messages
    messages = [
        SystemMessage(content=system_prompt)
    ]

    # Add previous conversation
    for chat in chat_history:

        if chat["role"] == "user":
            messages.append(
                HumanMessage(content=chat["content"])
            )

        elif chat["role"] == "assistant":
            messages.append(
                AIMessage(content=chat["content"])
            )

    # Add current question
    messages.append(
        HumanMessage(content=question)
    )

    # Generate response
    response = llm.invoke(messages)

    return response.content
