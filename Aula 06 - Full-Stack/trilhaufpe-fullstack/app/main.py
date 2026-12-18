"""API de eventos do Trilha UFPE · Atividade 1.

Rode o servidor com:
    uvicorn app.main:app --reload

E abra a documentação interativa em http://127.0.0.1:8000/docs
"""
from datetime import date

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Eventos do Trilha")


class EventInput(BaseModel):
    """O contrato: o que o cliente precisa mandar para criar um evento."""

    title: str = Field(min_length=1)
    date: date
    capacity: int = Field(gt=0)


# "Banco" em memória: um dicionário que liga o id ao evento.
# Ele some toda vez que o servidor reinicia (na Aula 8 isso vira um banco de verdade).
events = {
    1: {"id": 1, "title": "Oficina de Python", "date": date(2026, 10, 10), "capacity": 2},
}


@app.get("/events")
def list_events():
    """Lista todos os eventos. Já está pronto: use como modelo."""
    return list(events.values())


@app.get("/events/{event_id}")
def get_event(event_id: int):
    if event_id not in events:
        raise HTTPException(
            status_code=404,
            detail="Evento não encontrado"
        )
    
    return events[event_id]


@app.post("/events", status_code=201)
def create_event(event: EventInput):
    event_id = max(events, default=0) + 1
    created = {"id": event_id, **event.model_dump()}
    events[event_id] = created

    return created


@app.delete("/events/{event_id}", status_code=204)
def delete_event(event_id: int):
    if events.pop(event_id, None) is None:
        raise HTTPException(status_code=404, detail="Evento não encontrado")
