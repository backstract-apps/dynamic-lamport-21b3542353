from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Campaigns(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadCampaigns(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    campaign_id: Optional[int]=None
    agent_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    qualification_score: Optional[float]=None
    created_at: Optional[Any]=None


class ReadLeads(BaseModel):
    campaign_id: Optional[int]=None
    agent_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    qualification_score: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    lead_id: Optional[int]=None
    agent_id: Optional[int]=None
    type: Optional[str]=None
    notes: Optional[str]=None
    interaction_date: Optional[Any]=None


class ReadInteractions(BaseModel):
    lead_id: Optional[int]=None
    agent_id: Optional[int]=None
    type: Optional[str]=None
    notes: Optional[str]=None
    interaction_date: Optional[Any]=None
    class Config:
        from_attributes = True




class PostLeads(BaseModel):
    campaign_id: Optional[int]=None
    agent_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    qualification_score: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadsId(BaseModel):
    id: Optional[int]=None
    campaign_id: Optional[int]=None
    agent_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    qualification_score: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    lead_id: Optional[int]=None
    agent_id: Optional[int]=None
    type: Optional[str]=None
    notes: Optional[str]=None
    interaction_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutInteractionsId(BaseModel):
    id: Optional[int]=None
    lead_id: Optional[int]=None
    agent_id: Optional[int]=None
    type: Optional[str]=None
    notes: Optional[str]=None
    interaction_date: Optional[str]=None

    class Config:
        from_attributes = True



class PostCampaigns(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCampaignsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

