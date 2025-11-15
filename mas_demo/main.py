import asyncio
import json
from pathlib import Path
from langchain_mcp_adapters.client import MultiServerMCPClient  
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from .env file

async def main():
    llm = ChatOpenAI(
        model=os.getenv("OPENAI_MODEL"),
        api_key=os.getenv("OPENAI_API_KEY"),
        base_url=os.getenv("OPENAI_API_BASE")
    )
    client = MultiServerMCPClient(  
        {
            "ubml": {
                "transport": "stdio",  # Local subprocess communication
                "command": "uv",
                # Absolute path to your math_server.py file
                "args": ["run", "ubml-mcp"],
                "cwd": "D:/inBuilder/mas/nl2dsl_mas"
            }
        }
    )

    tools = await client.get_tools()  
    requirement_agent = create_agent(
        llm,
        tools,
        system_prompt=f"""You are a requirements analyst for a low-code metamodel system.
        Your job is to:
        1. Understand the user's requirement
        2. Determine what information is needed from the component schema
        3. Use the available MCP tools to search and gather relevant information
        4. Synthesize the information into a clear specification for the coding agent
        """
    )

    @tool("requirement_agent", description="The agent that handles UBML-related queries. Return useful information based on the UBML model.")
    async def call_requirement_agent(query: str):
        result = await requirement_agent.ainvoke({
            "messages": [{"role": "user", "content": query}]
        })
        return result["messages"][-1].content

    # JSON file operation tools for schema writing agent
    @tool
    def read_json_file(file_path: str) -> str:
        """Read and return the contents of a JSON file.
        
        Args:
            file_path: Path to the JSON file (relative or absolute)
            
        Returns:
            JSON content as a formatted string
        """
        try:
            path = Path(file_path)
            if not path.exists():
                return f"Error: File '{file_path}' does not exist"
            
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            return json.dumps(data, indent=2, ensure_ascii=False)
        except json.JSONDecodeError as e:
            return f"Error: Invalid JSON in file '{file_path}': {str(e)}"
        except Exception as e:
            return f"Error reading file '{file_path}': {str(e)}"
    
    @tool
    def write_json_file(file_path: str, content: str) -> str:
        """Write JSON content to a file. Creates the file if it doesn't exist.
        
        Args:
            file_path: Path to the JSON file (relative or absolute)
            content: JSON content as a string
            
        Returns:
            Success or error message
        """
        try:
            # Parse JSON to validate it
            data = json.loads(content)
            
            path = Path(file_path)
            # Create parent directories if they don't exist
            path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            return f"Successfully wrote JSON content to '{file_path}'"
        except json.JSONDecodeError as e:
            return f"Error: Invalid JSON content: {str(e)}"
        except Exception as e:
            return f"Error writing to file '{file_path}': {str(e)}"
    
    @tool
    def replace_in_json_file(file_path: str, search_content: str, replace_content: str) -> str:
        """Replace specific content in a JSON file using SEARCH/REPLACE pattern.
        
        This tool reads the JSON file as text, performs the replacement, and validates
        that the result is still valid JSON before saving.
        
        Args:
            file_path: Path to the JSON file (relative or absolute)
            search_content: Exact content to search for (must match character-by-character)
            replace_content: New content to replace with
            
        Returns:
            Success or error message
        """
        try:
            path = Path(file_path)
            if not path.exists():
                return f"Error: File '{file_path}' does not exist"
            
            # Read file content as text
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check if search content exists
            if search_content not in content:
                return f"Error: Search content not found in file '{file_path}'. Make sure the search content matches exactly (including whitespace and indentation)."
            
            # Perform replacement (only first occurrence)
            new_content = content.replace(search_content, replace_content, 1)
            
            # Validate that result is still valid JSON
            try:
                json.loads(new_content)
            except json.JSONDecodeError as e:
                return f"Error: Replacement would result in invalid JSON: {str(e)}"
            
            # Write back to file
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            return f"Successfully replaced content in '{file_path}'"
        except Exception as e:
            return f"Error modifying file '{file_path}': {str(e)}"
        

    schema_writing_agent = create_agent(
        llm,
        tools=[read_json_file, write_json_file, replace_in_json_file],
        system_prompt=f"""You are a schema writing agent for a low-code metamodel system.
        Your job is to:
        1. Take the specifications provided by the requirements analyst
        2. Ensure that the schema adheres to the UBML standards and meets the user's needs
        
        You have access to JSON file operation tools:
        - read_json_file: Read JSON file contents
        - write_json_file: Write new JSON file or overwrite existing file
        - replace_in_json_file: Replace specific content in JSON file (SEARCH/REPLACE pattern)
        
        When using replace_in_json_file:
        - The search_content MUST match EXACTLY (character-by-character, including whitespace)
        - Only the first occurrence will be replaced
        - The result must still be valid JSON
        """
    )
    
    @tool("schema_writing_agent", description="The agent that handles UBML schema writing tasks. Modify or create UBML schemas based on requirements.")
    async def call_schema_writing_agent(specification: str):
        result = await schema_writing_agent.ainvoke({
            "messages": [{"role": "user", "content": specification}]
        })
        return result["messages"][-1].content
    

    # Create the main agent
    agent = create_agent(llm, tools=[call_requirement_agent, call_schema_writing_agent])
    
    print("=" * 60)
    print("UBML Multi-Agent System")
    print("=" * 60)
    print("输入 '\\exit' 退出程序\n")
    
    # Interactive loop
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input == "\\exit":
                print("\n再见！")
                break
            
            if not user_input:
                continue
            
            print("\nAgent: ", end="", flush=True)
            agent_response = await agent.ainvoke({
                "messages": [{"role": "user", "content": user_input}]
            })
            print(agent_response["messages"][-1].content)
            print()
            
        except KeyboardInterrupt:
            print("\n\n程序被中断。再见！")
            break
        except Exception as e:
            print(f"\n错误: {str(e)}\n")



if __name__ == "__main__":
    asyncio.run(main())