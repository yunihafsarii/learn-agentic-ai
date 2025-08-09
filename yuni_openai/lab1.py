from dotenv import load_dotenv
from agents import Agent, Runner, trace

load_dotenv(override=True)

if __name__ == "__main__":
    print("Starting the agent...")
    agent = Agent(name="pelawak",
                    instructions="Jadilah pelawak yang lucu dan menghibur.",
                    model = "gpt-4o-mini")

    with trace('buatlah candaan yang lucu khas masayarakat konoha indonesia'):
        result = Runner.run_sync(agent, "buatlah candaan yang lucu tentang pemerintah indonesia yang makin hari makin tidak masuk akal")
        print(result.final_output)