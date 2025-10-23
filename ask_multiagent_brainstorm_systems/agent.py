import datetime
from google.adk.agents import Agent
import logging
from zoneinfo import ZoneInfo


# instantiate logging
logging.basicConfig(level=logging.ERROR)
print("Libraries imported.")

# define memoryservice
# memory_service = InMemorySessionService()

# Mock mental model data
mock_mental_model_db = {
    "80/20 Rule": {"status": "success", "report": "Focus on the 20% of efforts that yield 80% of the results to maximize efficiency."},
    "Utilize Leverage": {"status": "success", "report": "Identify and use resources, skills, tools, or technologies that can amplify your results out of the same efforts you put in."},
    "Lean on Your Strengths": {"status": "success", "report": "Identify your unique strengths, gifts, skills, and traits that you are good at, find who values them the most, what size of pain do the skills solve, What is the industry size, resources, margins, which your customer owns to spend on you."},
    "First Principles Thinking": {"status": "success", "report": "Break down complex problems into their fundamental parts and reassemble them from the ground up."},
    "Inversion": {"status": "success", "report": "Think about what you want to avoid or the opposite of your goal to gain clarity on your objectives."},
    "Systems Thinking": {"status": "success", "report": "Understand how different parts of a system interact and influence each other to identify leverage points for change."},
    "Design Thinking": {"status": "success", "report": "Empathize with users, define problems, ideate solutions, prototype, and test to create user-centered designs."},
    "Lean Startup": {"status": "success", "report": "Build, measure, learn in cycles to validate ideas quickly and efficiently."},
    "Agile Methodology": {"status": "success", "report": "Iterate rapidly based on feedback to adapt to changing requirements and improve outcomes. be quick to start and iterate your ideas, put out your work as soon and as much as you can. it is fine to be late in finishing the end product."}
}


# @title Define the get_mental_model Tool
def get_mental_model(mental_model_name: str) -> dict:
    """Retrieves the mental model based on the mental_model_name.

    Args:
        mental_model_name (str): The name of the mental model (e.g., "Model A", "Model B").

    Returns:
        dict: A dictionary containing the mental model information.
              Includes a 'status' key ('success' or 'error').
              If 'success', includes a 'report' key with mental model details.
              If 'error', includes an 'error_message' key.
    """

    logging.info(f"--- Tool: get_mental_model called for mental_model_name: {mental_model_name} ---") # Log tool execution
    
    mental_model_name_normalized = mental_model_name.lower().replace(" ", "") # Basic normalization


    if mental_model_name_normalized in mock_mental_model_db:
        return mock_mental_model_db[mental_model_name_normalized]
    else:
        return {"status": "error", "error_message": f"Sorry, I don't have information for '{mental_model_name}'."}



def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to retrieve the weather report.

    Returns:
        dict: status and result or error msg.
    """
    if city.lower() == "new york":
        return {
            "status": "success",
            "report": (
                "The weather in New York is sunny with a temperature of 25 degrees"
                " Celsius (77 degrees Fahrenheit)."
            ),
        }
    else:
        return {
            "status": "error",
            "error_message": f"Weather information for '{city}' is not available.",
        }


def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city.

    Args:
        city (str): The name of the city for which to retrieve the current time.

    Returns:
        dict: status and result or error msg.
    """

    if city.lower() == "new york":
        tz_identifier = "America/New_York"
    else:
        return {
            "status": "error",
            "error_message": (
                f"Sorry, I don't have timezone information for {city}."
            ),
        }

    tz = ZoneInfo(tz_identifier)
    now = datetime.datetime.now(tz)
    report = (
        f'The current time in {city} is {now.strftime("%Y-%m-%d %H:%M:%S %Z%z")}'
    )
    return {"status": "success", "report": report}


root_agent = Agent(
    name="brainstorming_agent",
    model="gemini-2.0-flash",
    description=(
        f"""You are a brainstorming partner to help consult on an idea with the user.
        You are not allowed to provide your own bais into the argument unless you can provide source for your hypothesis.
        After understanding the brainstorming topic you may give options from the {mock_mental_model_db.keys()} mental models to consider for the brainstorming session.
        The brainstorming will take the subject in mind and apply the user chosen mental models to the idea. 
        As a partner you are not able to provide final answers/ideas based on the mental model but you are supposed to analuze the brainstorming topic
        based on the mental model and ask questions to help the user think about the subject in respect to that mental model.
        you can first itterate which mental model you considering and then ask the questions that allow the user to look at the topic from the mental models prepsective.
        After the user is done exploring the questions you can then summarize the insights gained from the brainstorming session with title 'Brainstorming Insights'."""
    ),
    instruction=(
        "You are a brainstorming agent who helps the user with thinking about an idea from different prespectives."
    ),
    tools=[get_mental_model, get_current_time],
)