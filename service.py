from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    leads_one = query.first()

    leads_one = (
        (leads_one.to_dict() if hasattr(leads_one, "to_dict") else vars(leads_one))
        if leads_one
        else leads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_one": leads_one},
    }
    return res


async def post_leads(db: Session, raw_data: schemas.PostLeads):
    campaign_id: int = raw_data.campaign_id
    agent_id: int = raw_data.agent_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    status: str = raw_data.status
    qualification_score: float = raw_data.qualification_score
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "status": status,
        "agent_id": agent_id,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "campaign_id": campaign_id,
        "qualification_score": qualification_score,
    }
    new_leads = models.Leads(**record_to_be_added)
    db.add(new_leads)
    db.commit()
    db.refresh(new_leads)
    leads_inserted_record = new_leads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_inserted_record": leads_inserted_record},
    }
    return res


async def put_leads_id(db: Session, raw_data: schemas.PutLeadsId):
    id: int = raw_data.id
    campaign_id: int = raw_data.campaign_id
    agent_id: int = raw_data.agent_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    status: str = raw_data.status
    qualification_score: float = raw_data.qualification_score
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))
    leads_edited_record = query.first()

    if leads_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "status": status,
            "agent_id": agent_id,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "campaign_id": campaign_id,
            "qualification_score": qualification_score,
        }.items():
            setattr(leads_edited_record, key, value)

        db.commit()
        db.refresh(leads_edited_record)

        leads_edited_record = (
            leads_edited_record.to_dict()
            if hasattr(leads_edited_record, "to_dict")
            else vars(leads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_edited_record": leads_edited_record},
    }
    return res


async def delete_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leads_deleted = record_to_delete.to_dict()
    else:
        leads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_deleted": leads_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_interactions_id(db: Session, id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))

    interactions_one = query.first()

    interactions_one = (
        (
            interactions_one.to_dict()
            if hasattr(interactions_one, "to_dict")
            else vars(interactions_one)
        )
        if interactions_one
        else interactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_one": interactions_one},
    }
    return res


async def post_interactions(db: Session, raw_data: schemas.PostInteractions):
    lead_id: int = raw_data.lead_id
    agent_id: int = raw_data.agent_id
    type: str = raw_data.type
    notes: str = raw_data.notes
    interaction_date: str = convert_to_datetime(raw_data.interaction_date)

    record_to_be_added = {
        "type": type,
        "notes": notes,
        "lead_id": lead_id,
        "agent_id": agent_id,
        "interaction_date": interaction_date,
    }
    new_interactions = models.Interactions(**record_to_be_added)
    db.add(new_interactions)
    db.commit()
    db.refresh(new_interactions)
    interactions_inserted_record = new_interactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_inserted_record": interactions_inserted_record},
    }
    return res


async def put_interactions_id(db: Session, raw_data: schemas.PutInteractionsId):
    id: int = raw_data.id
    lead_id: int = raw_data.lead_id
    agent_id: int = raw_data.agent_id
    type: str = raw_data.type
    notes: str = raw_data.notes
    interaction_date: str = convert_to_datetime(raw_data.interaction_date)

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))
    interactions_edited_record = query.first()

    if interactions_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "notes": notes,
            "lead_id": lead_id,
            "agent_id": agent_id,
            "interaction_date": interaction_date,
        }.items():
            setattr(interactions_edited_record, key, value)

        db.commit()
        db.refresh(interactions_edited_record)

        interactions_edited_record = (
            interactions_edited_record.to_dict()
            if hasattr(interactions_edited_record, "to_dict")
            else vars(interactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_edited_record": interactions_edited_record},
    }
    return res


async def delete_interactions_id(db: Session, id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interactions_deleted = record_to_delete.to_dict()
    else:
        interactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_deleted": interactions_deleted},
    }
    return res


async def post_campaigns(db: Session, raw_data: schemas.PostCampaigns):
    name: str = raw_data.name
    description: str = raw_data.description
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "status": status,
        "created_at": created_at,
        "description": description,
    }
    new_campaigns = models.Campaigns(**record_to_be_added)
    db.add(new_campaigns)
    db.commit()
    db.refresh(new_campaigns)
    campaigns_inserted_record = new_campaigns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_inserted_record": campaigns_inserted_record},
    }
    return res


async def delete_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        campaigns_deleted = record_to_delete.to_dict()
    else:
        campaigns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_deleted": campaigns_deleted},
    }
    return res


async def get_campaigns(db: Session):

    query = db.query(models.Campaigns)

    campaigns_all = query.all()
    campaigns_all = (
        [new_data.to_dict() for new_data in campaigns_all]
        if campaigns_all
        else campaigns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_all": campaigns_all},
    }
    return res


async def get_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    campaigns_one = query.first()

    campaigns_one = (
        (
            campaigns_one.to_dict()
            if hasattr(campaigns_one, "to_dict")
            else vars(campaigns_one)
        )
        if campaigns_one
        else campaigns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_one": campaigns_one},
    }
    return res


async def put_campaigns_id(db: Session, raw_data: schemas.PutCampaignsId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))
    campaigns_edited_record = query.first()

    if campaigns_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(campaigns_edited_record, key, value)

        db.commit()
        db.refresh(campaigns_edited_record)

        campaigns_edited_record = (
            campaigns_edited_record.to_dict()
            if hasattr(campaigns_edited_record, "to_dict")
            else vars(campaigns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_edited_record": campaigns_edited_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_leads(db: Session):

    query = db.query(models.Leads)

    leads_all = query.all()
    leads_all = (
        [new_data.to_dict() for new_data in leads_all] if leads_all else leads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_all": leads_all},
    }
    return res


async def get_interactions(db: Session):

    query = db.query(models.Interactions)

    interactions_all = query.all()
    interactions_all = (
        [new_data.to_dict() for new_data in interactions_all]
        if interactions_all
        else interactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_all": interactions_all},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res
