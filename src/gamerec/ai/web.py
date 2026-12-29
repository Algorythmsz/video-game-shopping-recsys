"""A small chat page for the assistant, behind a login. (given)

The dataset doesn't come with a license, so review quotes can't be on a public page. Set the login in the environment:
    APP_USER, APP_PASSWORD
Conversations are only kept in memory. Run one instance (Cloud Run: --max-instances 1), otherwise they get lost.
"""

import os
import secrets
import threading
from collections.abc import Callable

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel, Field

from gamerec.ai.assistant import Session, answer, resolve_pending

PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Game shopping assistant</title>
<style>body{font:16px system-ui;max-width:42rem;margin:2rem auto;padding:0 1rem}.me{text-align:right;color:#345}
.item{border:1px solid #ccc;border-radius:8px;padding:.6rem;margin:.4rem 0}input{width:75%;padding:.5rem}
small{color:#666}</style><h1>Game shopping assistant</h1>
<p><small>Prices are from 2023. Reasons are written by an AI and can be wrong.</small></p>
<div id="log" aria-live="polite"></div>
<form id="f"><label>Your request<br><input id="q" maxlength="500" required></label> <button>Send</button></form>
<script>
const log=document.getElementById('log'),id=crypto.randomUUID();
const add=(text,cls)=>{const d=document.createElement('div');d.className=cls||'';d.textContent=text;log.append(d);return d};
const post=(url,body)=>fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})
 .then(r=>{if(!r.ok)throw Error('Error '+r.status);return r.json()});
document.getElementById('f').onsubmit=async e=>{e.preventDefault();const q=document.getElementById('q'),text=q.value;
 q.value='';add(text,'me');const wait=add('...');
 try{const a=await post('chat',{conversation:id,text});wait.textContent=a.text;
  for(const p of a.products){const d=add(p.title+(p.price===null?' (price unknown)':' $'+p.price),'item');
   if(p.reason)d.append(document.createElement('br'),p.reason);
   if(p.quote){const s=document.createElement('small');s.textContent=' Review: "'+p.quote+'"';d.append(s)}}
  if(a.pending){const d=add('Remember this? '+a.pending,'item');for(const yes of [true,false]){
   const b=document.createElement('button');b.textContent=yes?'Yes':'No';
   b.onclick=async()=>{await post('confirm',{conversation:id,yes});d.textContent=yes?'Saved.':'Not saved.'};d.append(' ',b)}}
 }catch(err){wait.textContent=String(err)}};
</script></html>"""


class ChatIn(BaseModel):
    conversation: str = Field(min_length=8, max_length=64)
    text: str = Field(min_length=1, max_length=500)


class ConfirmIn(BaseModel):
    conversation: str
    yes: bool


def create_app(new_session: Callable[[], Session], llm, max_conversations: int = 100) -> FastAPI:
    user, password = os.environ.get("APP_USER"), os.environ.get("APP_PASSWORD")
    if not user or not password:
        raise RuntimeError("set APP_USER and APP_PASSWORD, the assistant must not be public")
    basic, lock = HTTPBasic(), threading.Lock()
    talks: dict[str, tuple[Session, list[dict], threading.Lock]] = {}

    def login(given: HTTPBasicCredentials = Depends(basic)) -> None:
        right_user = secrets.compare_digest(given.username.encode(), user.encode())
        right_password = secrets.compare_digest(given.password.encode(), password.encode())
        if not (right_user and right_password):
            raise HTTPException(401, "wrong login", {"WWW-Authenticate": "Basic"})

    app = FastAPI(dependencies=[Depends(login)], docs_url=None, redoc_url=None, openapi_url=None)

    @app.get("/", response_class=HTMLResponse)
    def page() -> str:
        return PAGE

    @app.post("/chat")
    def chat(body: ChatIn) -> dict:
        with lock:
            if body.conversation not in talks:
                if len(talks) >= max_conversations:
                    talks.pop(next(iter(talks)))
                talks[body.conversation] = (new_session(), [], threading.Lock())
            session, messages, busy = talks[body.conversation]
        with busy:  # two quick clicks must not mix up one conversation
            messages.append({"role": "user", "content": body.text})
            result = answer(session, messages, llm)
            products = []
            for pick in result.picks:
                product = session.catalog[pick.product_id]
                products.append(
                    {"title": product.title, "price": product.price, "reason": pick.reason, "quote": pick.quote}
                )
            pending = session.pending
            text = f"{pending.polarity}: {pending.text}" if pending else None
            return {"text": result.text, "products": products, "pending": text, "fallback": result.fallback}

    @app.post("/confirm")
    def confirm(body: ConfirmIn) -> dict:
        if body.conversation not in talks:
            raise HTTPException(404, "unknown conversation")
        session, _, busy = talks[body.conversation]
        with busy:
            return {"changed": resolve_pending(session, body.yes)}

    return app
