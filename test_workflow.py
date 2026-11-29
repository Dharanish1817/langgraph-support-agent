from workflow import app
def test_kb():
    assert "Reset" in app.invoke({"query":"password"})["answer"]
def test_ticket():
    assert app.invoke({"query":"create ticket"})["answer"].startswith("Demo ticket")

def test_unknown_and_trace():
    result=app.invoke({"query":"unknown topic"})
    assert result["answer"]=="No matching article."
    assert result["logs"]==[{"tool":"lookup","status":"ok"},{"step":"verify","status":"ok"}]
