from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import schemas
from ..database import get_db
from ..services import refuel_service, vehicle_service
from ..services.validation import ValidationError
from ..services.vehicle_service import VehicleNotFound

router = APIRouter(tags=["refuels"])

NO_DATA_MESSAGE = "недостатньо даних"
HTTP_CREATED = 201
HTTP_NOT_FOUND = 404
HTTP_UNPROCESSABLE = 422


@router.post("/vehicles", response_model=schemas.VehicleOut, status_code=HTTP_CREATED)
def create_vehicle(data: schemas.VehicleCreate, db: Session = Depends(get_db)):
    return vehicle_service.create_vehicle(db, data)


@router.get("/vehicles/{vehicle_id}", response_model=schemas.VehicleOut)
def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    try:
        return vehicle_service.get_vehicle(db, vehicle_id)
    except VehicleNotFound as exc:
        raise HTTPException(status_code=HTTP_NOT_FOUND, detail=str(exc)) from exc


@router.post(
    "/vehicles/{vehicle_id}/refuels",
    response_model=schemas.RefuelResult,
    status_code=HTTP_CREATED,
)
def create_refuel(
    vehicle_id: int, data: schemas.RefuelCreate, db: Session = Depends(get_db)
):
    try:
        record, consumption = refuel_service.add_refuel(db, vehicle_id, data)
    except VehicleNotFound as exc:
        raise HTTPException(status_code=HTTP_NOT_FOUND, detail=str(exc)) from exc
    except ValidationError as exc:
        raise HTTPException(status_code=HTTP_UNPROCESSABLE, detail=str(exc)) from exc
    message = None if consumption is not None else NO_DATA_MESSAGE
    return schemas.RefuelResult(
        refuel=record, consumption_l_per_100km=consumption, message=message
    )
