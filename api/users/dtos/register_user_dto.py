
from dataclasses import dataclass
from typing import Optional, Any
from datetime import datetime

from users.dtos.farm_dto import FarmDTO


@dataclass
class RegisterUserDTO:

    name: str
    phone: str
    password: str

    terms_accepted: bool = False
    terms_accepted_at: Optional[datetime] = None

    role: str = "produtor"
    farm: Optional[FarmDTO] = None

    professional_register: Optional[str] = None
    specialty: Optional[str] = None

    technician_type: Optional[str] = None
    is_professor: bool = False
    institution: Optional[str] = None
    course: Optional[str] = None
    qualification_description: Optional[str] = None

    document: Optional[Any] = None
