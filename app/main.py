import os
from dotenv import load_dotenv
from crewai import LLM, Agent, Task, Crew, Process

# Load environmental configurations
load_dotenv()

# Define the dynamic fallback free engine layer
free_agent_llm = LLM(
    model="openrouter/openrouter/free", 
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.2,   
    max_tokens=4096,
)

print("🤖 Dynamic Free-Tier Agentic Engine initialized.")

# ==========================================
# 1. AGENT DEFINITIONS
# ==========================================
software_architect = Agent(
    role="SaaS Infrastructure Architect",
    goal="Design memory-efficient log parsing and storage pipelines suitable for a 1GB OCI instance",
    backstory="An expert in low-footprint Python microservices, lightweight data schemas, and high-throughput regex streaming pipelines.",
    llm=free_agent_llm,
    verbose=True
)

code_generator = Agent(
    role="Senior SRE Automation Engineer",
    goal="Write complete, production-ready, line-by-line implementations of log processing and instrumentation scripts",
    backstory="An automation engineer focused on writing clean, robust Python code with native error handling, avoiding heavy external dependencies.",
    llm=free_agent_llm,
    verbose=True
)

# ==========================================
# 2. TASK CHAIN DEFINITIONS (UPDATED WITH AUTOMATIC SAVING)
# ==========================================

task_build_parser = Task(
    description=(
        "Draft the functional code for `app/error_detection/log_parser.py`. "
        "It must contain a generator-based function `parse_logs(file_path, error_patterns=None)` "
        "that streams logs line-by-line to prevent memory inflation on large infrastructure files. "
        "Provide ONLY clean, valid, ready-to-run Python code without any markdown blocks or commentary."
    ),
    expected_output="A working standalone Python module utilizing generator yields for text ingestion.",
    agent=software_architect,
    output_file="app/error_detection/log_parser.py"  # <-- Agent writes directly here
)

task_build_identifier = Task(
    description=(
        "Draft the code for `app/error_detection/failure_identifier.py`. "
        "It should consume lines from the stream parser and use compiled regular expressions to classify lines "
        "into distinct severity levels. "
        "Provide ONLY clean, valid, ready-to-run Python code without any markdown blocks or commentary."
    ),
    expected_output="A module featuring classification logic that returns categorized dictionaries from text inputs.",
    agent=code_generator,
    output_file="app/error_detection/failure_identifier.py"  # <-- Agent writes directly here
)

task_build_storage = Task(
    description=(
        "Draft the database manager module in `app/database/db_manager.py`. "
        "Initialize a lightweight local SQLite schema containing a table `error_events`. "
        "Provide ONLY clean, valid, ready-to-run Python code without any markdown blocks or commentary."
    ),
    expected_output="A functional SQLite manager database module handling connection closures and safe inserts.",
    agent=software_architect,
    output_file="app/database/db_manager.py"  # <-- Agent writes directly here
)

task_build_driver = Task(
    description=(
        "Create an execution driver runner script at the root directory level named `run_pipeline.py`. "
        "It must stitch the log_parser, failure_identifier, and db_manager parts together. "
        "Provide ONLY clean, valid, ready-to-run Python code without any markdown blocks or commentary."
    ),
    expected_output="An end-to-end integration script that executes the full pipeline when invoked directly via terminal.",
    agent=code_generator,
    output_file="run_pipeline.py"  # <-- Agent writes directly here
)

# ==========================================
# 3. ASSEMBLE THE COMPLETE FACTORY CREW
# ==========================================
saas_factory_crew = Crew(
    agents=[software_architect, code_generator],
    tasks=[
        task_build_parser, 
        task_build_identifier, 
        task_build_storage, 
        task_build_driver
    ],
    process=Process.sequential,  # Tasks execute sequentially, handing output down the assembly line
    max_rpm=10,                  # Keeps clear of sudden rate limit bounds
    verbose=True
)

if __name__ == "__main__":
    print("🚀 Launching local Agent Factory Engine execution chain...")
    result = saas_factory_crew.kickoff()
    print("\n✨ All tasks successfully completed by agents!")
    print(result)