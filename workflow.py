from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from langchain_core.tools import tool
import uuid
class State(TypedDict,total=False):
    query:str
    route:str
    answer:str
    logs:list
@tool
def lookup(query:str)->str:
    """Look up local support knowledge."""
    return "Reset your password through account settings." if "password" in query.lower() else "No matching article."
@tool
def ticket(query:str)->str:
    """Create a simulated support ticket."""
    return "Demo ticket "+str(uuid.uuid4())
def route(s):
    return {"route":"ticket" if "ticket" in s["query"].lower() else "kb","logs":[]}
def act(s):
    t=ticket if s["route"]=="ticket" else lookup
    result=t.invoke({"query":s["query"]})
    return {"answer":result,"logs":[{"tool":t.name,"status":"ok"}]}
def verify(s):
    if not isinstance(s.get("answer"),str) or not s["answer"]: raise ValueError("Invalid answer")
    return {"logs":s["logs"]+[{"step":"verify","status":"ok"}]}
g=StateGraph(State)
for n,f in [("route",route),("act",act),("verify",verify)]: g.add_node(n,f)
g.add_edge(START,"route");g.add_edge("route","act");g.add_edge("act","verify");g.add_edge("verify",END)
app=g.compile()
if __name__=="__main__": print(app.invoke({"query":input("Support query: ")}))
