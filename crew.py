from crewai import Crew,Process
from agents import blog_researcher,blog_writer
from tasks import research_task,write_task

crew = Crew(
    agents=[blog_researcher,blog_writer],
    tasks=[research_task, write_task],
    process = Process.sequential,
    memory = True,
    cache=True,
    max_rpm = 100,
    share_crew=True
)

## start task execution with feedback
result = crew.kickoff(inputs={'topic':'Galaxy Z Fold'})
print(result)