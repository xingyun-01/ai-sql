import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_openai import ChatOpenAI

# 加载环境变量
load_dotenv()

# 连接 MySQL
db_uri = os.getenv("MYSQL_URI")
db = SQLDatabase.from_uri(db_uri, include_tables=["products", "orders"])

# 用 Kimi（Moonshot）
llm = ChatOpenAI(
    model="moonshot-v1-8k",  # 或 moonshot-v1-32k
    api_key=os.getenv("MOONSHOT_API_KEY"),
    base_url="https://api.moonshot.cn/v1",
    temperature=0
)

# 创建 SQL Agent
agent = create_sql_agent(
    llm=llm,
    db=db,
    agent_type="zero-shot-react-description",
    verbose=True,
    handle_parsing_errors=True
)

# 运行查询
if __name__ == "__main__":
    print("=" * 50)
    print("AI 数据库查询助手")
    print("=" * 50)
    
    while True:
        question = input("\n请输入问题（输入 q 退出）：")
        if question.lower() == 'q':
            break
            
        try:
            result = agent.invoke(question)
            print(f"\n结果：{result['output']}")
        except Exception as e:
            print(f"出错了：{e}")