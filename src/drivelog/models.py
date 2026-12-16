"""ORM-моделі: автомобіль та запис про заправку (Class Diagram, ЛР №5)."""
from datetime import date

from sqlalchemy import Boolean, Date, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class Vehicle(Base):
    __tablename__ = "vehicles"

    id: Mapped[int] = mapped_column(primary_key=True)
    brand: Mapped[str] = mapped_column(String(50))
    model: Mapped[str] = mapped_column(String(50))
    year: Mapped[int] = mapped_column(Integer)
    current_mileage: Mapped[int] = mapped_column(Integer, default=0)

    refuels: Mapped[list["RefuelRecord"]] = relationship(
        back_populates="vehicle", cascade="all, delete-orphan"
    )


class RefuelRecord(Base):
    __tablename__ = "refuel_records"

    id: Mapped[int] = mapped_column(primary_key=True)
    vehicle_id: Mapped[int] = mapped_column(ForeignKey("vehicles.id"))
    date: Mapped[date] = mapped_column(Date)
    mileage: Mapped[int] = mapped_column(Integer)
    liters: Mapped[float] = mapped_column(Float)
    total_cost: Mapped[float] = mapped_column(Float)
    full_tank: Mapped[bool] = mapped_column(Boolean, default=True)

    vehicle: Mapped[Vehicle] = relationship(back_populates="refuels")
