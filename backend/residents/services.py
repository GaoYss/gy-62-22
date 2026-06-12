from backend.appointments.models import Appointment
from backend.visits.models import VisitRecord

from .models import Resident


FIELDS = [
    "id",
    "name",
    "gender",
    "age",
    "room_number",
    "care_level",
    "emergency_contact",
    "emergency_phone",
    "medical_notes",
    "created_at",
    "updated_at",
]


def serialize_resident(resident):
    return {
        "id": resident.id,
        "name": resident.name,
        "gender": resident.gender,
        "age": resident.age,
        "room_number": resident.room_number,
        "care_level": resident.care_level,
        "emergency_contact": resident.emergency_contact,
        "emergency_phone": resident.emergency_phone,
        "medical_notes": resident.medical_notes,
        "created_at": resident.created_at.isoformat(),
        "updated_at": resident.updated_at.isoformat(),
    }


def list_residents():
    return [serialize_resident(item) for item in Resident.objects.all()]


def create_resident(payload):
    data = {field: payload.get(field) for field in FIELDS if field in payload}
    data.pop("id", None)
    data.pop("created_at", None)
    data.pop("updated_at", None)
    return Resident(**data)


def update_resident(resident, payload):
    for field in FIELDS:
        if field not in {"id", "created_at", "updated_at"} and field in payload:
            setattr(resident, field, payload[field])
    resident.save()
    return resident


def check_resident_references(resident):
    appointments = Appointment.objects.filter(resident=resident)
    appointment_count = appointments.count()
    visit_count = VisitRecord.objects.filter(appointment__in=appointments).count()

    messages = []
    if appointment_count > 0:
        messages.append(f"{appointment_count} 条预约记录")
    if visit_count > 0:
        messages.append(f"{visit_count} 条探视记录")

    if messages:
        return f"该老人存在关联的{'、'.join(messages)}，无法删除。请先处理相关记录。"
    return None
