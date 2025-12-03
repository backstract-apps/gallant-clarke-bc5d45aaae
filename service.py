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


async def delete_leaverequests_id(db: Session, id: int):

    query = db.query(models.Leaverequests)
    query = query.filter(and_(models.Leaverequests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leaverequests_deleted = record_to_delete.to_dict()
    else:
        leaverequests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaverequests_deleted": leaverequests_deleted},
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


async def post_permissions(db: Session, raw_data: schemas.PostPermissions):
    role_id: int = raw_data.role_id
    module_name: str = raw_data.module_name
    access_type: str = raw_data.access_type
    is_allowed: int = raw_data.is_allowed
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role_id": role_id,
        "created_at": created_at,
        "is_allowed": is_allowed,
        "access_type": access_type,
        "module_name": module_name,
    }
    new_permissions = models.Permissions(**record_to_be_added)
    db.add(new_permissions)
    db.commit()
    db.refresh(new_permissions)
    permissions_inserted_record = new_permissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_inserted_record": permissions_inserted_record},
    }
    return res


async def put_assets_id(db: Session, raw_data: schemas.PutAssetsId):
    id: int = raw_data.id
    assigned_to_employee_id: int = raw_data.assigned_to_employee_id
    asset_tag: str = raw_data.asset_tag
    type: str = raw_data.type
    assigned_date: datetime.date = convert_to_datetime(raw_data.assigned_date)
    status: str = raw_data.status
    notes: str = raw_data.notes
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))
    assets_edited_record = query.first()

    if assets_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "notes": notes,
            "status": status,
            "asset_tag": asset_tag,
            "created_at": created_at,
            "updated_at": updated_at,
            "assigned_date": assigned_date,
            "assigned_to_employee_id": assigned_to_employee_id,
        }.items():
            setattr(assets_edited_record, key, value)

        db.commit()
        db.refresh(assets_edited_record)

        assets_edited_record = (
            assets_edited_record.to_dict()
            if hasattr(assets_edited_record, "to_dict")
            else vars(assets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_edited_record": assets_edited_record},
    }
    return res


async def post_logs(db: Session, raw_data: schemas.PostLogs):
    actor_user_id: int = raw_data.actor_user_id
    action: str = raw_data.action
    entity: str = raw_data.entity
    entity_id: str = raw_data.entity_id
    metadata: str = raw_data.metadata
    timestamp: str = raw_data.timestamp

    record_to_be_added = {
        "action": action,
        "entity": entity,
        "metadata": metadata,
        "entity_id": entity_id,
        "timestamp": timestamp,
        "actor_user_id": actor_user_id,
    }
    new_logs = models.Logs(**record_to_be_added)
    db.add(new_logs)
    db.commit()
    db.refresh(new_logs)
    logs_inserted_record = new_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"logs_inserted_record": logs_inserted_record},
    }
    return res


async def get_employees_id(db: Session, id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_one": employees_one},
    }
    return res


async def put_logs_id(db: Session, raw_data: schemas.PutLogsId):
    id: int = raw_data.id
    actor_user_id: int = raw_data.actor_user_id
    action: str = raw_data.action
    entity: str = raw_data.entity
    entity_id: str = raw_data.entity_id
    metadata: str = raw_data.metadata
    timestamp: str = raw_data.timestamp

    query = db.query(models.Logs)
    query = query.filter(and_(models.Logs.id == id))
    logs_edited_record = query.first()

    if logs_edited_record:
        for key, value in {
            "id": id,
            "action": action,
            "entity": entity,
            "metadata": metadata,
            "entity_id": entity_id,
            "timestamp": timestamp,
            "actor_user_id": actor_user_id,
        }.items():
            setattr(logs_edited_record, key, value)

        db.commit()
        db.refresh(logs_edited_record)

        logs_edited_record = (
            logs_edited_record.to_dict()
            if hasattr(logs_edited_record, "to_dict")
            else vars(logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"logs_edited_record": logs_edited_record},
    }
    return res


async def delete_logs_id(db: Session, id: int):

    query = db.query(models.Logs)
    query = query.filter(and_(models.Logs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        logs_deleted = record_to_delete.to_dict()
    else:
        logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"logs_deleted": logs_deleted},
    }
    return res


async def get_leaverequests(db: Session):

    query = db.query(models.Leaverequests)

    leaverequests_all = query.all()
    leaverequests_all = (
        [new_data.to_dict() for new_data in leaverequests_all]
        if leaverequests_all
        else leaverequests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaverequests_all": leaverequests_all},
    }
    return res


async def get_employees(db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_all": employees_all},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def delete_assets_id(db: Session, id: int):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assets_deleted = record_to_delete.to_dict()
    else:
        assets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_deleted": assets_deleted},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    manager_id: int = raw_data.manager_id
    name: str = raw_data.name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "role_id": role_id,
            "is_active": is_active,
            "created_at": created_at,
            "manager_id": manager_id,
            "updated_at": updated_at,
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


async def get_permissions(db: Session):

    query = db.query(models.Permissions)

    permissions_all = query.all()
    permissions_all = (
        [new_data.to_dict() for new_data in permissions_all]
        if permissions_all
        else permissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_all": permissions_all},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def delete_permissions_id(db: Session, id: int):

    query = db.query(models.Permissions)
    query = query.filter(and_(models.Permissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        permissions_deleted = record_to_delete.to_dict()
    else:
        permissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_deleted": permissions_deleted},
    }
    return res


async def get_assets(db: Session):

    query = db.query(models.Assets)

    assets_all = query.all()
    assets_all = (
        [new_data.to_dict() for new_data in assets_all] if assets_all else assets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_all": assets_all},
    }
    return res


async def post_assets(db: Session, raw_data: schemas.PostAssets):
    assigned_to_employee_id: int = raw_data.assigned_to_employee_id
    asset_tag: str = raw_data.asset_tag
    type: str = raw_data.type
    assigned_date: datetime.date = convert_to_datetime(raw_data.assigned_date)
    status: str = raw_data.status
    notes: str = raw_data.notes
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "type": type,
        "notes": notes,
        "status": status,
        "asset_tag": asset_tag,
        "created_at": created_at,
        "updated_at": updated_at,
        "assigned_date": assigned_date,
        "assigned_to_employee_id": assigned_to_employee_id,
    }
    new_assets = models.Assets(**record_to_be_added)
    db.add(new_assets)
    db.commit()
    db.refresh(new_assets)
    assets_inserted_record = new_assets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_inserted_record": assets_inserted_record},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def get_leaverequests_id(db: Session, id: int):

    query = db.query(models.Leaverequests)
    query = query.filter(and_(models.Leaverequests.id == id))

    leaverequests_one = query.first()

    leaverequests_one = (
        (
            leaverequests_one.to_dict()
            if hasattr(leaverequests_one, "to_dict")
            else vars(leaverequests_one)
        )
        if leaverequests_one
        else leaverequests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaverequests_one": leaverequests_one},
    }
    return res


async def put_employees_id(db: Session, raw_data: schemas.PutEmployeesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    employee_code: str = raw_data.employee_code
    department: str = raw_data.department
    job_title: str = raw_data.job_title
    join_date: datetime.date = convert_to_datetime(raw_data.join_date)
    status: str = raw_data.status
    pan: str = raw_data.pan
    aadhar: str = raw_data.aadhar
    bank_account: str = raw_data.bank_account
    bank_ifsc: str = raw_data.bank_ifsc
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "id": id,
            "pan": pan,
            "aadhar": aadhar,
            "status": status,
            "user_id": user_id,
            "bank_ifsc": bank_ifsc,
            "job_title": job_title,
            "join_date": join_date,
            "created_at": created_at,
            "department": department,
            "updated_at": updated_at,
            "bank_account": bank_account,
            "employee_code": employee_code,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()
        db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_edited_record": employees_edited_record},
    }
    return res


async def get_logs(db: Session):

    query = db.query(models.Logs)

    logs_all = query.all()
    logs_all = [new_data.to_dict() for new_data in logs_all] if logs_all else logs_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"logs_all": logs_all},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def put_permissions_id(db: Session, raw_data: schemas.PutPermissionsId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    module_name: str = raw_data.module_name
    access_type: str = raw_data.access_type
    is_allowed: int = raw_data.is_allowed
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Permissions)
    query = query.filter(and_(models.Permissions.id == id))
    permissions_edited_record = query.first()

    if permissions_edited_record:
        for key, value in {
            "id": id,
            "role_id": role_id,
            "created_at": created_at,
            "is_allowed": is_allowed,
            "access_type": access_type,
            "module_name": module_name,
        }.items():
            setattr(permissions_edited_record, key, value)

        db.commit()
        db.refresh(permissions_edited_record)

        permissions_edited_record = (
            permissions_edited_record.to_dict()
            if hasattr(permissions_edited_record, "to_dict")
            else vars(permissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_edited_record": permissions_edited_record},
    }
    return res


async def get_assets_id(db: Session, id: int):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    assets_one = query.first()

    assets_one = (
        (assets_one.to_dict() if hasattr(assets_one, "to_dict") else vars(assets_one))
        if assets_one
        else assets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_one": assets_one},
    }
    return res


async def get_permissions_id(db: Session, id: int):

    query = db.query(models.Permissions)
    query = query.filter(and_(models.Permissions.id == id))

    permissions_one = query.first()

    permissions_one = (
        (
            permissions_one.to_dict()
            if hasattr(permissions_one, "to_dict")
            else vars(permissions_one)
        )
        if permissions_one
        else permissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_one": permissions_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    manager_id: int = raw_data.manager_id
    name: str = raw_data.name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "email": email,
        "role_id": role_id,
        "is_active": is_active,
        "created_at": created_at,
        "manager_id": manager_id,
        "updated_at": updated_at,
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


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role_name": role_name,
        "created_at": created_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def get_logs_id(db: Session, id: int):

    query = db.query(models.Logs)
    query = query.filter(and_(models.Logs.id == id))

    logs_one = query.first()

    logs_one = (
        (logs_one.to_dict() if hasattr(logs_one, "to_dict") else vars(logs_one))
        if logs_one
        else logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"logs_one": logs_one},
    }
    return res


async def post_leaverequests(db: Session, raw_data: schemas.PostLeaverequests):
    employee_id: int = raw_data.employee_id
    approved_by_user_id: int = raw_data.approved_by_user_id
    leave_type: str = raw_data.leave_type
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    end_date: datetime.date = convert_to_datetime(raw_data.end_date)
    total_days: float = raw_data.total_days
    status: str = raw_data.status
    reason: str = raw_data.reason
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "reason": reason,
        "status": status,
        "end_date": end_date,
        "created_at": created_at,
        "leave_type": leave_type,
        "start_date": start_date,
        "total_days": total_days,
        "updated_at": updated_at,
        "employee_id": employee_id,
        "approved_by_user_id": approved_by_user_id,
    }
    new_leaverequests = models.Leaverequests(**record_to_be_added)
    db.add(new_leaverequests)
    db.commit()
    db.refresh(new_leaverequests)
    leaverequests_inserted_record = new_leaverequests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaverequests_inserted_record": leaverequests_inserted_record},
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    user_id: int = raw_data.user_id
    employee_code: str = raw_data.employee_code
    department: str = raw_data.department
    job_title: str = raw_data.job_title
    join_date: datetime.date = convert_to_datetime(raw_data.join_date)
    status: str = raw_data.status
    pan: str = raw_data.pan
    aadhar: str = raw_data.aadhar
    bank_account: str = raw_data.bank_account
    bank_ifsc: str = raw_data.bank_ifsc
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "pan": pan,
        "aadhar": aadhar,
        "status": status,
        "user_id": user_id,
        "bank_ifsc": bank_ifsc,
        "job_title": job_title,
        "join_date": join_date,
        "created_at": created_at,
        "department": department,
        "updated_at": updated_at,
        "bank_account": bank_account,
        "employee_code": employee_code,
    }
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res


async def delete_employees_id(db: Session, id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_deleted": employees_deleted},
    }
    return res


async def put_leaverequests_id(db: Session, raw_data: schemas.PutLeaverequestsId):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    approved_by_user_id: int = raw_data.approved_by_user_id
    leave_type: str = raw_data.leave_type
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    end_date: datetime.date = convert_to_datetime(raw_data.end_date)
    total_days: float = raw_data.total_days
    status: str = raw_data.status
    reason: str = raw_data.reason
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Leaverequests)
    query = query.filter(and_(models.Leaverequests.id == id))
    leaverequests_edited_record = query.first()

    if leaverequests_edited_record:
        for key, value in {
            "id": id,
            "reason": reason,
            "status": status,
            "end_date": end_date,
            "created_at": created_at,
            "leave_type": leave_type,
            "start_date": start_date,
            "total_days": total_days,
            "updated_at": updated_at,
            "employee_id": employee_id,
            "approved_by_user_id": approved_by_user_id,
        }.items():
            setattr(leaverequests_edited_record, key, value)

        db.commit()
        db.refresh(leaverequests_edited_record)

        leaverequests_edited_record = (
            leaverequests_edited_record.to_dict()
            if hasattr(leaverequests_edited_record, "to_dict")
            else vars(leaverequests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaverequests_edited_record": leaverequests_edited_record},
    }
    return res
