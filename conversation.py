"""Bounded local conversation state for support sessions."""
from collections import deque
from threading import RLock

class Conversations:
    def __init__(self,max_sessions=100,max_turns=20):
        if min(max_sessions,max_turns)<1: raise ValueError("Invalid limits")
        self.sessions={}
        self.max_sessions=max_sessions
        self.max_turns=max_turns
        self.lock=RLock()

    def respond(self,session,query,agent):
        if not session or not query.strip(): raise ValueError("Session and query required")
        with self.lock:
            if session not in self.sessions:
                if len(self.sessions)>=self.max_sessions: raise ValueError("Session capacity reached")
                self.sessions[session]=deque(maxlen=self.max_turns)
            result=agent.invoke({"query":query})
            self.sessions[session].append((query,result["answer"]))
            return {"answer":result["answer"],"history":list(self.sessions[session]),"logs":result["logs"]}

    def clear(self,session):
        with self.lock: self.sessions.pop(session,None)
