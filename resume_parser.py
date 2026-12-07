# Import os to read environment variables, such as the API key.
import os
# Import time to pause the program between API requests.
import time
# Import Path to work with files and folders easily.
from pathlib import Path
# Import load_dotenv to load variables from the .env file.
from dotenv import load_dotenv
# Import the Groq client to communicate with the AI model.
from groq import Groq
# Import Pydantic BaseModel for data validation; Field is imported but not used here.
from pydantic import BaseModel, Field

# Load the variables stored in the .env file.
load_dotenv()
# Read the Groq API key from the environment and store it in a variable.
my_api_key=os.getenv("GROQ_API_KEY")

# Check whether the API key is missing or empty.
if not my_api_key:
    # Stop the program and show an error if the key is missing.
    raise ValueError("API key kaha hai bhai")

# Create a Groq client using the API key for authentication.
client=Groq(api_key=my_api_key)
# Choose the AI model that will process our requests.
model = "openai/gpt-oss-120b"


# Store the full Amazon job description as a multiline string.
job_description="""
Description
Do you want to solve real customer problems through innovative technology? Do you enjoy working on scalable services in a collaborative team environment? Do you want to see your code directly impact millions of customers worldwide?

At Amazon, we hire the best minds in technology to innovate and build on behalf of our customers. Customer obsession is part of our company DNA, which has made us one of the world's most beloved brands.

Our Software Development Engineers (SDEs) use modern technology to solve complex problems while seeing their work's impact first-hand. The challenges SDEs solve at Amazon are meaningful and influence millions of customers, sellers, and products globally. We seek individuals passionate about creating new products, features, and services while managing ambiguity in an environment where development cycles are measured in weeks, not years.

At Amazon, we believe in ownership at every level. As an SDE-I, you'll own the entire lifecycle of your code - from design through deployment and ongoing operations. This ownership mindset, combined with our commitment to operational excellence, ensures we deliver the highest quality solutions for our customers.

We're looking for curious minds who think big and want to define tomorrow's technology. At Amazon, you'll grow into the high-impact engineer you know you can be, supported by a culture of learning and mentorship. Every day brings exciting new challenges and opportunities for personal growth.
Key job responsibilities
• Collaborate and communicate effectively with experienced cross-disciplinary Amazonians to design, build, and operate innovative products and services that delight our customers, while participating in technical discussions to drive solutions forward.
• Design and develop scalable solutions using cloud-native architectures and microservices in a large distributed computing environment.
• Participate in code reviews and contribute to technical documentation.
• Build and maintain resilient distributed systems that are scalable, fault-tolerant, and cost-effective.
• Leverage and contribute to the development of GenAI and AI-powered tools to enhance development productivity while staying current with emerging technologies.
• Write clean, maintainable code following best practices and design patterns.
• Work in an agile environment practicing CI/CD principles while participating in operational responsibilities including on-call duties.
• Demonstrate operational excellence through monitoring, troubleshooting, and resolving production issues.
Basic Qualifications
- Experience with at least one general-purpose programming language such as Java, Python, C++, C#, Go, Rust, or TypeScript
- Experience with data structure implementation, basic algorithm development, and/or object-oriented design principles
- Currently has, or is in the process of obtaining a bachelor’s degree in Computer Science, Computer Engineering, Data Science, Information Systems, or related STEM fields
- Must be 18 years of age of older
Preferred Qualifications
- Experience from previous technical internship(s) or demonstrated project experience
- Experience with one or more of the following: AI tools for development productivity, Cloud platforms (preferably AWS), Database systems (SQL and NoSQL), Contributing to open-source projects, Version control systems, Debugging and troubleshooting complex systems
- Demonstrated ability to learn and adapt to new technologies quickly
- Basic understanding of software development lifecycle (SDLC)
- Strong problem-solving and analytical skills
- Excellent written and verbal communication skills
"""
# Create a Pydantic model that defines the expected job description data.
class JobD(BaseModel):
    # Store the job title as a string.
    role: str
    # Store mandatory skills as a list of strings.
    required_skills: list[str]
    # Store desirable skills as a list of strings.
    preferred_skills: list[str]
    # Store minimum experience as a decimal number or None; the field is still required.
    minimum_experience: float | None
    # Store education requirements as a list of strings.
    education_requirements: list[str]
    # Store job duties as a list of strings.
    responsibilities: list[str]

# Generate a dictionary describing the fields and types in JobD (JSON Schema).
jobd_schema = JobD.model_json_schema()

# Create the AI instructions; the f-string inserts the job schema into the prompt.
system_prompt = f"""
You are an expert HR assistant.

Your job is to analyze job descriptions and extract
structured information from them.

Return ONLY valid JSON matching this schema:

{jobd_schema}
IMPORTANT:
Do NOT return the schema itself.
Do NOT return fields like "properties", "title" or "type".
Fill the schema with actual information extracted from the job description.

If minimum experience is not mentioned, return null.
If information for a list is missing, return an empty list.
Do not invent information.
"""

# Create the user prompt and insert the original job description into it.
user_prompt = f"""
Analyze the following job description:

{job_description}
"""
# Create a dictionary for the system message.
message_system={
    # Tell the AI that this message contains its main instructions.
    "role" : "system",
    # Put the system prompt inside the message.
    "content" : system_prompt
}
# Create a dictionary for the user message.
message_user={
    # Mark this message as coming from the user.
    "role" : "user",
    # Put the job description prompt inside the message.
    "content" : user_prompt
}
# Create the settings for the response format.
response_format={
    # Request a JSON object; this alone does not enforce our exact schema.
    "type" : "json_object"
}


# Combine the system and user messages into one list.
messages=[message_system, message_user]

# Send the model name, messages and JSON settings to Groq and receive the response.
response=client.chat.completions.create(model=model, messages=messages, response_format=response_format)


# Get the text from the first AI response choice; it contains JSON text.
answer=response.choices[0].message.content

# Store the same JSON string under another variable name.
raw_json=answer
# This print is disabled; remove the first # to inspect the raw AI output.
# print(raw_json)



# Import the built-in json module to convert JSON text into Python data.
import json
# Parse the JSON string into a Python dictionary.
job_data=json.loads(raw_json)

# Unpack the dictionary with ** and validate its fields using JobD.
job = JobD(**job_data)

# Print the extracted minimum experience requirement.
print(job.minimum_experience)
# Print the extracted education requirements.
print(job.education_requirements)



#parse real
# Define the expected format of the AI matching result.
class MatchResult(BaseModel):
    # Store the AI-generated match score as a decimal number.
    score: float
    # Store the remaining matching details in a dictionary.
    details: dict
# Define the structure of one work experience or internship.
class Experience(BaseModel):
    # Store the company name, or None if it is missing.
    company: str | None = None
    # Store the job title, or None if it is missing.
    role: str | None = None
    # Store the duration as text, or None if it is missing.
    duration: str | None = None
    # Store the work description, or None if it is missing.
    description: str | None = None
    # Store skills used during this experience; default to an empty list.
    skills_used: list[str] = []

# Define the structure of a complete parsed resume.
class Resume(BaseModel):
    # Store the candidate name, or None if it is missing.
    name: str | None = None
    # Store the email as text, or None if it is missing.
    email: str | None = None
    # Store the phone as text, or None if it is missing.
    phone: str | None = None

    # Store total experience in years as a decimal number, or None.
    total_experience_years: float | None = None

    # Store all extracted skills in a list; default to an empty list.
    skills: list[str] = []
    # Store a list of validated Experience objects.
    experiences: list[Experience] = []
    # Store education details as a list of strings.
    education: list[str] = []
    # Store project details as a list of strings.
    projects: list[str] = []
    # Store certifications as a list of strings.
    certifications: list[str] = []


# Generate the JSON Schema for the Resume model.
resume_schema = Resume.model_json_schema()
# Define a function that takes a parsed job and resume and returns a match result.
def final_score(job,resume):
    # Generate the schema for the expected score and details.
    match_schema = MatchResult.model_json_schema()
    # Build the comparison prompt; model_dump_json converts each object to JSON text and indent=2 makes it readable.
    prompt = f"""
    You are an HR recruiter.

    Compare the candidate's resume with the job description.

    JOB DESCRIPTION:
    {job.model_dump_json(indent=2)}

    CANDIDATE RESUME:
    {resume.model_dump_json(indent=2)}
    Return JSON matching this schema:

    {match_schema}

    Give me:

    1. Candidate name
    2. Matching skills
    3. Missing important skills
    4. Whether experience requirement is met
    5. Overall match percentage from 0 to 100
    6. A short final verdict

    Keep the response concise and easy to read.
    """
    # Create the message to send to the AI for comparison.
    message={
        # Mark the comparison prompt as a user message.
        "role": "user",
        # Put the comparison instructions and data into the message.
        "content" : prompt
    }
    # Put the message inside a list required by the chat API.
    messages=[message]
    # Create the response format settings.
    response_format={
        # Ask the model to return a JSON object.
        "type": "json_object"
    }
    # Call the AI model to compare the job and resume.
    response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
    # Extract the first response text and convert its JSON into a dictionary.
    data = json.loads(response.choices[0].message.content)
    # Validate the dictionary using MatchResult and return the resulting object.
    return MatchResult(**data)
# Define a function that extracts structured information from resume text.
def parse_resume(resume_text):
    # Create instructions for the AI resume parser and insert the resume schema.
    system_prompt = f"""
    You are an expert resume parser.

    Extract information from the resume based on its meaning,
    not only based on exact section headings.

    Different resumes may use different headings.

    For example:
    - Experience
    - Professional Experience
    - Work History
    - Employment
    - Internships

    These may all contain relevant experience.

    Skills may also appear in the skills section, work experience,
    internships or projects.

    Return ONLY valid JSON matching this schema:

    {resume_schema}

    Important rules:

    1. Do not invent information.
    2. If a value is not available, return null.
    3. If a list has no information, return an empty list.
    4. Include internships inside experiences.
    5. Extract skills mentioned across the entire resume.
    """
    # Create the user prompt and insert the actual resume text.
    user_prompt = f"""
    Parse the following resume:

    {resume_text}
    """
    # Create the system message containing the parsing rules.
    message_system={
        # Mark this message as system instructions.
        "role" : "system",
        # Attach the resume parsing instructions.
        "content" : system_prompt
    }
    # Create the user message containing the resume.
    message_user={
        # Mark this message as user input.
        "role" : "user",
        # Attach the prompt containing the resume text.
        "content" : user_prompt
    }
    # Combine both messages into a list.
    messages=[message_system, message_user]
    # Create the response format settings.
    response_format={
        # Request a JSON object from the model.
        "type": "json_object"
    }
    # Send the resume and instructions to Groq for extraction.
    response=client.chat.completions.create(model=model, messages=messages, response_format=response_format)
    # Extract the JSON text from the first response choice.
    raw_output = response.choices[0].message.content
    # Convert the JSON text into a Python dictionary.
    data = json.loads(raw_output)
    # Unpack and validate the dictionary using the Resume model.
    resume = Resume(**data)
    # Return the validated Resume object to the caller.
    return resume


# Import PdfReader from pypdf to read PDF documents.
from pypdf import PdfReader
# Import Document from python-docx to read Word documents.
from docx import Document
# Define a function that reads text from a PDF file.
def read_pdf(file_path):
    # Open the PDF at the given file path.
    reader = PdfReader(file_path)
    # Start with an empty string to collect the text.
    text = ""
    # Loop through every page in the PDF.
    for page in reader.pages:
        # Extract the available text from the current page.
        page_text = page.extract_text()
        # Check whether the page contains any extracted text.
        if page_text:
            # Add the page text and a newline to the collected text.
            text += page_text + "\n"
    # Return the combined text from all pages.
    return text

# Define a function that reads text from a Word file.
def read_docx(file_path):
    # Open the Word document at the given path.
    document = Document(file_path)
    # Start with an empty string to collect the text.
    text = ""
    # Loop through all main document paragraphs.
    for paragraph in document.paragraphs:
        # Use strip to check whether the paragraph contains non-whitespace text.
        if paragraph.text.strip():
            # Add the paragraph text and a newline.
            text += paragraph.text + "\n"
    
    # Loop through every main document table.
    for table in document.tables:
        # Loop through each row in the current table.
        for row in table.rows:
            # Loop through every cell in the current row.
            for cell in row.cells:
                # Check whether the cell contains non-whitespace text.
                if cell.text.strip():
                    # Add the cell text and a newline.
                    text += cell.text + "\n"
    # Return all collected paragraph and table text.
    return text


# Define a function that selects a reader based on the file extension.
def read_resume(file_path):
    # Get the file extension in lowercase and check whether it is .pdf.
    if file_path.suffix.lower() == ".pdf":
        # Read and return the PDF text.
        return read_pdf(file_path)
    # Otherwise, check whether the extension is .docx.
    elif file_path.suffix.lower() == ".docx":
        # Read and return the Word document text.
        return read_docx(file_path)
    # Handle any other file extension.
    else:
        # Return None because the file type is not supported.
        return None



# lets do it now
# Refer to the resumes folder relative to the terminal current directory.
resume_folder = Path("resumes")
# Create an empty list to store all candidate results.
all_results=[]
# Loop through the files and other entries directly inside the resumes folder.
for file_path in resume_folder.iterdir():
    # Example file path from the original code; this comment does not affect execution.
    #C:\Users\Pratyush\padho_with_pratyush\week1\day5\resumes\abhay resume new - Abhay Singh.pdf
    # Check whether the file extension is neither PDF nor DOCX.
    if file_path.suffix.lower() not in [".pdf", ".docx"]:
        # Skip unsupported entries and move to the next one.
        continue
    # Print the file name being processed; the newline adds spacing.
    print("\nProcessing:", file_path.name)
    # Read the resume file and store its extracted text.
    resume_text = read_resume(file_path)
    # First AI call for this resume: extract and validate its information.
    parsed_resume=parse_resume(resume_text) # llm call1
    # Pause for five seconds to space out API requests; this does not guarantee avoiding rate limits.
    time.sleep(5)
    # Second AI call for this resume: compare it with the job description.
    result = final_score(job, parsed_resume) #llm caLL2
    #score and details
    #acount chtgpt
    # request bhejna shhur krega millions
    #chattgot server jam ho jayega
    # Pause another five seconds before continuing.
    time.sleep(5)
    # Print the match score returned by the AI.
    print("Score:", result.score)
    # Add a dictionary containing this candidate result to the list.
    all_results.append({
        # Store the candidate name from the parsed resume.
        "name": parsed_resume.name,
        # Store the AI-generated score.
        "score": result.score,
        # Store the dictionary of matching details.
        "details": result.details
    })
# Sort the list of candidates in place.
all_results.sort(
    # Use a small anonymous function (lambda) to select each candidate score as the sorting key.
    key=lambda candidate: candidate["score"],
    # Sort from highest score to lowest score.
    reverse=True
)
# Use slicing to take the first two candidates (highest scores).
top_2 = all_results[:2]
# Use slicing to take the last two candidates (lowest scores).
worst_2 = all_results[-2:]


# Print a heading for the highest-scoring candidates.
print("TOP 2 CANDIDATES")
# Loop through the candidates in the top two list.
for candidate in top_2:

    # Print the candidate information on one line.
    print(
        # Get the candidate name from the dictionary.
        candidate["name"],
        # Print a hyphen to separate the name and score.
        "-",
        # Get the candidate score from the dictionary.
        candidate["score"],
        # Print the percent symbol.
        "%"
    )

    # Print the extra matching details for this candidate.
    print(candidate["details"])

# Print a heading for the lowest-scoring candidates.
print("LOWEST 2 CANDIDATES")
# Loop through the candidates in the lowest two list.
for candidate in worst_2:

    # Print the candidate information on one line.
    print(
        # Get the candidate name from the dictionary.
        candidate["name"],
        # Print a hyphen to separate the name and score.
        "-",
        # Get the candidate score from the dictionary.
        candidate["score"],
        # Print the percent symbol.
        "%"
    )
    # Print the extra matching details for this candidate.
    print(candidate["details"])
