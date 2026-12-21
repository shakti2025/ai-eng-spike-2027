import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field

load_dotenv()

class StudyTask(BaseModel):
    topic: str = Field(description="The core AI engineering topic.")
    estimated_minutes: int = Field(description="Time required in minutes.")
    key_concepts: list[str] = Field(description="3 key concepts to master.")
    java_analogy: str = Field(description="How this compares to a Java feature.")

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Break down a 60-minute study session on Pydantic for a Java developer.",
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": StudyTask.model_json_schema(),
    },
)

task = StudyTask.model_validate_json(interaction.output_text)
print(f"Topic: {task.topic}")
print(f"Duration: {task.estimated_minutes} mins")
print(f"Java Analogy: {task.java_analogy}")
print("Concepts:", task.key_concepts)
