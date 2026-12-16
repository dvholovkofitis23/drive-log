from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db
from ..services import refuel_service
from ..services.validation import ValidationError

router = APIRouter(tags=["refuels"])


@router.post("/vehicles", response_model=schemas.VehicleOut, status_code=201)
def create_vehicle(data: schemas.VehicleCreate, db: Session = Depends(get_db)):
    vehicle = models.Vehicle(**data.model_dump())
    db.add(vehicle)
    db.commit()
    db.refresh(vehicle)
    return vehicle


@router.post(
    "/vehicles/{vehicle_id}/refuels",
    response_model=schemas.RefuelResult,
    status_code=201,
)
def create_refuel(
    vehicle_id: int, data: schemas.RefuelCreate, db: Session = Depends(get_db)
):
    try:
        record, consumption = refuel_service.add_refuel(db, vehicle_id, data)
    except ValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    message = None if consumption is not None else "недостатньо даних"
    return schemas.RefuelResult(
        refuel=record, consumption_l_per_100km=consumption, message=message
    )
