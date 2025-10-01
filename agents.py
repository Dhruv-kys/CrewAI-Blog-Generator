import os
from crewai import Agent
from tools import yt_tool
from dotenv import load_dotenv
load_dotenv()

os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_MODEL_NAME"]="gpt-4-0125-preview"

# create a senior blog content researcher

blog_researcher = Agent(
    role = 'Blog Researche from Youtube Video',
    goal = 'get the relevant video content for the topic {topic} from yt channel',
    verbose=True,
    memory=True,
    backstory=(
        "Expert in understanding videos in AI Data Science, Machine Learning"
        "and GEN AI and and providing suggestion"
    ),
    tools=[yt_tool],
    allow_delegation=True,
)

## create a senior writer agent with YT tool

blog_writer = Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video {topic} from YT channel',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplyfying complex topics, you craft"
        "engaing narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner"
    ),
    tools = [yt_tool],
    allow_delegation=False
)