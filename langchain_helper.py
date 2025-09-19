from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits.sql.base import create_sql_agent
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain.agents.agent_types import AgentType
import database_credentials as dblh

env_path = r'I:\GenrativeAI_LLM_models\RetailInsightsGenerator\AtliQTeesProject\.env'
load_dotenv(env_path)
api_key = os.environ["GOOGLE_API_KEY"]

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=api_key,
    temperature=0.1
)


def get_the_agent():
    db = SQLDatabase.from_uri(
        f"mysql+pymysql://{dblh.db_user}:{dblh.db_password}@{dblh.db_host}/{dblh.db_name}",
        sample_rows_in_table_info=3
    )

    toolkit = SQLDatabaseToolkit(db=db, llm=llm)
    # agent_executor = create_sql_agent(
    #     llm=llm,
    #     toolkit=toolkit,
    #     verbose=True,
    #     agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    # )
    # try:
    #     qns3 = agent_executor.invoke("If we have to sell all the Levi’s T-shirts today with discounts applied. How much revenue our store will generate (post discounts)?")
    # except Exception as e:
    #     print(f"Error executing query: {e}")

    # Create a discount-aware agent
    discount_aware_agent = create_sql_agent(
        llm=llm,
        toolkit=toolkit,
        verbose=False,  # Make it True to see the process
        agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        prefix="""You are an expert SQL developer specializing in retail discount calculations.

    For any questions involving discounts, follow these exact steps:
    1. Calculate total amount per product: price * stock_quantity
    2. Group by t_shirt_id to handle multiple discount entries
    3. Use LEFT JOIN with discounts table to include items without discounts
    4. Handle NULL discounts with COALESCE(pct_discount, 0)
    5. Apply discount formula: total_amount * ((100 - discount) / 100)
    6. Sum all discounted amounts for final revenue

    Always use this methodology for discount calculations.
    Also if no discount thing is there then don't use this technique.
    """
    )

    return discount_aware_agent


if __name__ == "__main__":
    agent = get_the_agent()
    result = agent.invoke("How many t-shirts do we have left for nike in extra small size and white color?")
    print(result)