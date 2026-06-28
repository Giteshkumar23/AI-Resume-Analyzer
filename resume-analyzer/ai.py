from google import genai
import json

client = genai.Client(api_key="AQ.Ab8RN6JlvH6R32tOW145fxbMAFkkKaQjcb8fPCyhxRXB0GDzeQ")

def analyze_resume(resume_text, user_goal):
    prompt = f"""

    
You are senior software engineer and hiring manager.
    
Evaluate the resume based on the user goal.
    
User goal: "{user_goal}"
    
STRICT RULES:

1. Extract only relevant skills for the user's career goal.
2. Ignore unrelated technologies.
3. Identify missing skills.
4. Generate a detailed learning roadmap with one step for each missing skill.
5. Each roadmap item must contain:
   - Skill name
   - Why it is important
   - What to learn
   - One practice project
6. Generate at least 5 roadmap steps.
7. Return ONLY valid JSON.
Do not leave the roadmap array empty.
Return only JSON:
{{
"skills":[],
"missing_skills":[],
"roadmap":[],
"interview_questions":[]
}}
    
Resume:
{resume_text}
    
"""
    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        content = response.text.strip()
        
        content = response.text.strip()

        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

        start = content.find("{")
        end = content.rfind("}") + 1

        json_text = content[start:end]

        return json.loads(json_text)

    except Exception as e:

        return {
            "skills": [],
            "missing_skills": [],
            "roadmap": [],
            "interview_questions": [],
            "error": str(e)
        }
       
    