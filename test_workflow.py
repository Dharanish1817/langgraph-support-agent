from workflow import app
def test_kb():
    assert "Reset" in app.invoke({"query":"password"})["answer"]
def test_ticket():
    assert app.invoke({"query":"create ticket"})["answer"].startswith("Demo ticket")
