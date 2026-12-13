from app.tools.complaint_tools import create_customer_tools

# Imagnine an authenticated customer
CUSTOMER_ID = 1

tools = create_customer_tools(CUSTOMER_ID)


for tool in tools:
    print(f"Tool name: {tool.name}")
    print(f"Tool description: {tool.description}")
    print("--------------------------------")

ID = 'CMP-2026-B86DCDA6'
status_tool = tools[0]

result = status_tool.invoke({
    "complaint_id": ID
})

print(result)