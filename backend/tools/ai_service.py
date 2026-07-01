import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv(
        "GEMINI_API_KEY"
    )
)


def analyze_resume(resume):

    prompt = f"""

    Analyze this resume.

    Give:

    1. Strengths
    2. Weaknesses
    3. Improvement suggestions
    4. Resume score out of 100

    Resume:

    {resume}

    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


def match_resume(
    resume,
    job
):

    prompt = f"""

    Compare this resume with the job description.

    Give:

    1. Match percentage
    2. Missing skills
    3. Strength areas
    4. Suggestions to improve fit

    Resume:

    {resume}

    Job Description:

    {job}

    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text

def generate_cover_letter(
    resume,
    job
):

    prompt = f"""

    Create a professional cover letter
    based on this resume and job description.

    Resume:

    {resume}

    Job Description:

    {job}

    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text

def ats_checker(
    resume,
    job
):

    prompt = f"""

    Analyze this resume for ATS compatibility
    against the job description.

    Give:

    1. ATS Score out of 100
    2. Missing keywords
    3. Important skills missing
    4. Formatting issues
    5. Suggestions to improve ATS ranking

    Resume:

    {resume}

    Job Description:

    {job}

    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text