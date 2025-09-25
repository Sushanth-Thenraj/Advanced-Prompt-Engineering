import time
import google.generativeai as genai
import config

def generate_response(prompt, temperature=0.5):
    try:
        genai.configure(api_key=config.GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt, generation_config={"temperature": temperature})
        return response.text
    except Exception as e:
        print(f"Error generating response: {e}")
        return "Sorry, I couldn't process your request at the moment."

def temperature_prompt_activity():
    print("="*80)
    print("Welcome to the Temperature Prompt Activity!")
    print("In this activity, we'll explore:\n")
    print("1. How different temperature settings affect the creativity of AI-generated responses.")
    print("2. The impact of instruction based prompts on the quality of responses.")

    print("\n" + "-"*40)
    print("Part 1: Temperature Variation")
    print("\n" + "-"*40)
    base_prompt = input("\nEnter a creative prompt for the AI (e.g., 'Write a short story about a dragon who loves to bake'): ")
    print("\nGenerating responses with different temperature settings...\n")
    
    print("Low Temperature (0.1): ")
    low_temp_response = generate_response(base_prompt, temperature=0.1)
    print(low_temp_response) 
    time.sleep(1)

    print("\nMedium Temperature (0.5): ")
    med_temp_response = generate_response(base_prompt, temperature=0.5)
    print(med_temp_response)
    time.sleep(1)

    print("\nHigh Temperature (0.9): ")
    high_temp_response = generate_response(base_prompt, temperature=0.9)
    print(high_temp_response)
    time.sleep(1)

    print("\n" + "-"*40)
    print("Part 2: Instruction Based Prompting and Answering")
    print("\n" + "-"*40)
    print("\nNow, let's see how instruction-based prompts can guide the AI's responses.")
    topic = input("\nChoose a topic (e.g., 'climate change', 'quantum computing', 'medieval history'): ")
    instructions = [
        f"Discuss on {topic} in 3-4 sentences",
        f"Explain the key concepts of {topic} as if you were teaching a beginner.",
        f"Explain {topic} as if I was 5 years old.",
        f"Write a pro/con list on {topic}.",
        f"Create a news article of 2050 on {topic}"
    ]   
    
    for i, instruction in enumerate(instructions, 1):
        print(f"\nInstruction {i}: {instruction}")
        response = generate_response(instruction, temperature=0.7)
        print(response)
        time.sleep(1)

    print("\n" + "-"*40) 
    print("\nPart 3: Combining Temperature and Instructions")
    print("\n" + "-"*40) 
    print("\nNow it's your turn! Create your own instruction-based prompt and choose a temperature setting.")

    custom_prompt = input("\nEnter your custom instruction-based prompt: ")
    try:
        custom_temp = float(input("Choose a temperature setting (0.0 to 1.0): "))
        if custom_temp < 0.1 or custom_temp > 1.0:
            raise ValueError("Temperature must be between 0.0 and 1.0")
    except ValueError:
        print("Invalid input. Setting temperature to default (0.7).")
        custom_temp = 0.7
    print(f"\nGenerating response with temperature {custom_temp}...\n")
    custom_response = generate_response(custom_prompt, temperature=custom_temp)
    print(custom_response)

    print("\n" + "="*80)
    print("Reflection Questions: ")
    print("1. How did the temperature setting influence the creativity and coherence of the AI's responses?")
    print("2. Which instruction-based prompt yielded the most useful or interesting response, and why?")
    print("3. How might you use temperature and instruction-based prompting in your own projects or applications?")
    print("4. What patterns did you notice in the AI's responses based on different instructions and temperature settings?")
    print("="*80)

    print("\nChallenge Activity: ")
    print("Try creating a chain of prompts where: ")
    print("1. First, ask AI to generate content on a topic.")                  
    print("2. Then, use an instruction-based prompt to refine or expand on that content.")
    print("3. Experiment with different temperature settings for each step to see how it affects the final output.")
    print("For example, Write a story -> Write the story in another style -> Create a sequel")

def generate_streaming_response(prompt, temperature=0.5):
    try:
        genai.configure(api_key=config.GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        print("Streaming Response (Press Ctrl+C to stop):\n")
        for chunk in model.generate_content(prompt, generation_config={"temperature": temperature}, stream=True):
            print(chunk.text, end='', flush=True)
            print("\n")
    except Exception as e:
        print(f"Error generating streaming response: {e}")
        return "Sorry, I couldn't process your request at the moment."
    
if __name__ == "__main__":
    temperature_prompt_activity()
    print("\n" + "="*80)
    print("Bonus Streaming Responses: ")
    print("\n" + "="*80)
    print("Would you like to see a streaming response? (y/n)")
    choice = input().strip().lower()
    if choice == 'y':
        prompt = input("\nEnter a prompt for streaming response (e.g., 'Tell me a joke about computers'): ")
        generate_streaming_response(prompt, temperature=0.7)