from google import genai
from google.genai import types
from pydantic import BaseModel
from typing import Optional, List
import json
import os
import time

# ==========================================
# CONFIG
# ==========================================

MODEL = "gemini-2.5-flash"

MAX_RETRIES = 3
RETRY_DELAY = 15

# ==========================================
# SCHEMAS
# ==========================================

class PlanStep(BaseModel):
    step_name: str


class ExecuteStep(BaseModel):
    task_name: str
    action_performed: str
    summary: str
    simulated_response: Optional[str] = None


# ==========================================
# CLIENT
# ==========================================

client = genai.Client()

chat = client.chats.create(
    model=MODEL
)

# ==========================================
# SAFE GEMINI CALL
# ==========================================

def call_model(prompt: str, schema):

    for attempt in range(MAX_RETRIES):

        try:

            response = chat.send_message(
                prompt,
                config=types.GenerateContentConfig(
                    response_schema=schema,
                    response_mime_type="application/json"
                )
            )

            return response.text

        except Exception as e:

            print(f"\nAPI ERROR: {e}")

            if attempt < MAX_RETRIES - 1:

                wait_time = RETRY_DELAY * (attempt + 1)

                print(
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:

                print(
                    "\nMaximum retries exceeded."
                )

                return None


# ==========================================
# PLAN GENERATION
# ==========================================

def generate_plan(goal: str):

    prompt = f"""
You are an expert task planner.

Goal:
{goal}

Break this goal into 3-5 concise steps.

Return only valid JSON.

Example:

[
  {{
    "step_name":"Search flights"
  }}
]
"""

    result = call_model(
        prompt,
        list[PlanStep]
    )

    if result is None:
        return []

    try:

        data = json.loads(result)

        return [
            item["step_name"]
            for item in data
        ]

    except Exception as e:

        print(
            f"Plan parsing failed: {e}"
        )

        return []


# ==========================================
# EXECUTE SINGLE STEP
# ==========================================

def execute_step(step: str):

    print("\n" + "=" * 70)
    print("STEP:", step)
    print("=" * 70)

    prompt = f"""
You are simulating a travel booking agent.

Execute this step:

{step}

Do NOT claim real-world actions.

Simulate the activity.

Return:

task_name
action_performed
summary
simulated_response
"""

    result = call_model(
        prompt,
        ExecuteStep
    )

    if result is None:

        print(
            "Failed to execute step."
        )

        return

    try:

        data = json.loads(result)

        print(
            "\nTask:",
            data["task_name"]
        )

        print(
            "\nAction:",
            data["action_performed"]
        )

        print(
            "\nSummary:",
            data["summary"]
        )

        if data.get(
            "simulated_response"
        ):

            print(
                "\nSimulation:"
            )

            print(
                data["simulated_response"]
            )

    except Exception as e:

        print(
            f"Execution parsing failed: {e}"
        )


# ==========================================
# AGENT LOOP
# ==========================================

def run_agent(goal: str):

    print("\nGoal:")
    print(goal)

    print(
        "\nGenerating plan..."
    )

    steps = generate_plan(goal)

    if not steps:

        print(
            "No plan generated."
        )

        return

    print("\nPLAN\n")

    for idx, step in enumerate(
        steps,
        start=1
    ):

        print(
            f"{idx}. {step}"
        )

    print(
        "\nExecuting plan..."
    )

    for step in steps:

        execute_step(step)

        # Prevent quota spikes
        time.sleep(5)

    print(
        "\nAll steps completed."
    )


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    goal = (
        "Book a ticket from London "
        "to New York"
    )

    system_prompt = f"""
You are an expert virtual travel assistant.

Goal:
{goal}

You create plans and execute them.

Never claim real-world bookings.

Only simulate actions.
"""

    chat.send_message(
        system_prompt
    )

    run_agent(goal)