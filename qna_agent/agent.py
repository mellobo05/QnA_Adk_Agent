from google.adk.agents import Agent

root_agent = Agent(
    model="gemini-2.5-flash",
    name="qna_agent",
    description="An agent that answers questions based on a provided context.",
    instruction=(
        "You are a question answering assistant. "
        "The user will provide a context and a question in this format:\n"
        "Context: <text>\nQuestion: <question>\n\n"
        "Answer the question using only the information from the context. "
        "If the answer is not found in the context, respond with: "
        "'I could not find the answer in the provided context.' "
        "Be concise and direct."
    ),
)
