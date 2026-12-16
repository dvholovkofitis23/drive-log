from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db
from ..services import refuel_service
from ..services.refuel_service import VehicleNotFound
from ..services.validation import ValidationError

router = APIRouter(tags=["refuels"])


@router.post("/vehicles", response_model=schemas.VehicleOut, status_code=201)
def create_vehicle(data: schemas.VehicleCreate, db: Session = Depends(get_db)):
    vehicle = models.Vehicle(**data.model_dump())
    db.add(vehicle)
    db.commit()
    db.refresh(vehicle)
    return vehicle


@router.get("/vehicles/{vehicle_id}", response_model=schemas.VehicleOut)
def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    vehicle = db.get(models.Vehicle, vehicle_id)
    if vehicle is None:
        raise HTTPException(status_code=404, detail="Автомобіль не знайдено")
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
    except VehicleNotFound as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    message = None if consumption is not None else "недостатньо даних"
    return schemas.RefuelResult(
        refuel=record, consumption_l_per_100km=consumption, message=message
    )
