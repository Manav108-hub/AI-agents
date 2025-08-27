import os
from dotenv import load_dotenv
from google import genai
#dotenv

load_dotenv()
#read the text file

def read_task(filepath):
    with open(filepath , "r") as f:
        return f.read()
#call the summarize function for gemini
client = genai.Client(api_key=os.getenv('GOOGLE_API_KEY'))
def summarize_task(tasks):
    prompt = f"""You are a smart agent
                 categories my task according to 3 priorities
                 1. High Priority 
                 2. Medium Priority 
                 3. Low Priority

                 Tasks : {tasks}

                 Return the response in this format 
                 High Priority Task :
                    Task 1
                    Task 2 
                    ...
                 Medium Priority tasks :
                    Task 1
                    Task 2 
                    ...
                 Low Priority Tasks :
                  ...
    """
    
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",  # Updated model name
        contents=prompt  # Correct parameter name
    )
    
    return response.text


#main function

if __name__ == "__main__" :
    task_text = read_task("task.txt")
    summary = summarize_task(task_text)
    print("\n Task summary \n")
    print("-" * 30)
    print(summary)

