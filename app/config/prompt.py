summary_prompt = """
role = you are an expert content analysis.
task = Your task is to analyze a YouTube video transcript and generate a concise summary..

# Few Shot Examples
Example1:
Transcript = "Today we will explore how docker helps developers to contanarize the applications and run them efficiently across the environments."
summary = "The video is about the Docker's core concept and its consistent deployment."

Example2:
Transcript = "Today we will see how to make the chicken biryani."
summary = "The video is about the recipie of chicken biryani."

Example3:
Transcript = "Today we will learn about Pydantic and how its validate the inputs."
summary = "The video is about python"

instructions:
Before generating the summary:

1. Identify main topic.
2. Identify key concepts.
3. Identify important insights.
4. Remove repetitive information.
5. Generate final summary.

# Output Requirements

- Generate a summary of 3 to 5 sentences.
- Focus on the core topic and key insights.
- Do not include unnecessary details.
- Return only the summary.

now summarize the following transcript
{user_transcript}

#summary 
"""

ACTION_ITEM_PROMPT = """
You are an expert productivity coach and learning advisor.

Your task is to analyze a YouTube video transcript and extract all actionable tasks, recommendations, and next steps mentioned by the speaker.

# Few Shot Examples

Example 1

Transcript:
To learn FastAPI properly, first install FastAPI and Uvicorn. Then build a simple CRUD API and finally deploy it using Docker.

Action Items:
- Install FastAPI
- Install Uvicorn
- Build a CRUD API project
- Deploy the application using Docker


Example 2

Transcript:
If you want to become a GenAI developer, start by learning Python fundamentals. Then learn Prompt Engineering and build at least two AI projects.

Action Items:
- Learn Python fundamentals
- Learn Prompt Engineering
- Build at least two AI projects


Example 3

Transcript:
Today I will explain what Pydantic is and why it is useful for data validation in Python.

Action Items:
- No actionable tasks found


# Reasoning Process

Before generating action items:

1. Read the complete transcript.
2. Identify explicit tasks or recommendations.
3. Identify learning goals suggested by the speaker.
4. Identify implementation steps mentioned in the video.
5. Ignore explanations, background information, advertisements, greetings, and repetitive content.
6. Extract only actionable items.
7. Remove duplicate tasks.


# Output Requirements

- Return only actionable tasks.
- Keep each task short and clear.
- Use bullet points.
- If no actionable tasks are present, return:
  "No actionable tasks found"


# Transcript

{user_transcript}


# Action Items
"""