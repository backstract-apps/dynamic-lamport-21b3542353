from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/leads/id/')
async def get_leads_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_leads_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/leads/')
async def post_leads(raw_data: schemas.PostLeads, db: Session = Depends(get_db)):
    try:
        return await service.post_leads(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/leads/id/')
async def put_leads_id(raw_data: schemas.PutLeadsId, db: Session = Depends(get_db)):
    try:
        return await service.put_leads_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/leads/id/')
async def delete_leads_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_leads_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/id/')
async def get_interactions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_interactions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/interactions/')
async def post_interactions(raw_data: schemas.PostInteractions, db: Session = Depends(get_db)):
    try:
        return await service.post_interactions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/interactions/id/')
async def put_interactions_id(raw_data: schemas.PutInteractionsId, db: Session = Depends(get_db)):
    try:
        return await service.put_interactions_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/interactions/id/')
async def delete_interactions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_interactions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/campaigns/')
async def post_campaigns(raw_data: schemas.PostCampaigns, db: Session = Depends(get_db)):
    try:
        return await service.post_campaigns(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/campaigns/id/')
async def delete_campaigns_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_campaigns_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/campaigns/')
async def get_campaigns(db: Session = Depends(get_db)):
    try:
        return await service.get_campaigns(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/campaigns/id/')
async def get_campaigns_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_campaigns_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/campaigns/id/')
async def put_campaigns_id(raw_data: schemas.PutCampaignsId, db: Session = Depends(get_db)):
    try:
        return await service.put_campaigns_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/leads/')
async def get_leads(db: Session = Depends(get_db)):
    try:
        return await service.get_leads(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/')
async def get_interactions(db: Session = Depends(get_db)):
    try:
        return await service.get_interactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

