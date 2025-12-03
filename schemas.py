from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    role_id: Optional[int]=None
    manager_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    manager_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    user_id: Optional[int]=None
    employee_code: Optional[str]=None
    department: Optional[str]=None
    job_title: Optional[str]=None
    join_date: Optional[datetime.date]=None
    status: Optional[str]=None
    pan: Optional[str]=None
    aadhar: Optional[str]=None
    bank_account: Optional[str]=None
    bank_ifsc: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadEmployees(BaseModel):
    user_id: Optional[int]=None
    employee_code: Optional[str]=None
    department: Optional[str]=None
    job_title: Optional[str]=None
    join_date: Optional[datetime.date]=None
    status: Optional[str]=None
    pan: Optional[str]=None
    aadhar: Optional[str]=None
    bank_account: Optional[str]=None
    bank_ifsc: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Roles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Permissions(BaseModel):
    role_id: Optional[int]=None
    module_name: Optional[str]=None
    access_type: Optional[str]=None
    is_allowed: Optional[int]=None
    created_at: Optional[Any]=None


class ReadPermissions(BaseModel):
    role_id: Optional[int]=None
    module_name: Optional[str]=None
    access_type: Optional[str]=None
    is_allowed: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Leaverequests(BaseModel):
    employee_id: Optional[int]=None
    approved_by_user_id: Optional[int]=None
    leave_type: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    total_days: Optional[float]=None
    status: Optional[str]=None
    reason: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadLeaverequests(BaseModel):
    employee_id: Optional[int]=None
    approved_by_user_id: Optional[int]=None
    leave_type: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    total_days: Optional[float]=None
    status: Optional[str]=None
    reason: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Assets(BaseModel):
    assigned_to_employee_id: Optional[int]=None
    asset_tag: Optional[str]=None
    type: Optional[str]=None
    assigned_date: Optional[datetime.date]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadAssets(BaseModel):
    assigned_to_employee_id: Optional[int]=None
    asset_tag: Optional[str]=None
    type: Optional[str]=None
    assigned_date: Optional[datetime.date]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Logs(BaseModel):
    actor_user_id: Optional[int]=None
    action: Optional[str]=None
    entity: Optional[str]=None
    entity_id: Optional[str]=None
    metadata: Optional[str]=None
    timestamp: Optional[Any]=None


class ReadLogs(BaseModel):
    actor_user_id: Optional[int]=None
    action: Optional[str]=None
    entity: Optional[str]=None
    entity_id: Optional[str]=None
    metadata: Optional[str]=None
    timestamp: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPermissions(BaseModel):
    role_id: Optional[int]=None
    module_name: Optional[str]=None
    access_type: Optional[str]=None
    is_allowed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAssetsId(BaseModel):
    id: int = Field(...)
    assigned_to_employee_id: Optional[int]=None
    asset_tag: Optional[str]=None
    type: Optional[str]=None
    assigned_date: Optional[Any]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLogs(BaseModel):
    actor_user_id: Optional[int]=None
    action: Optional[str]=None
    entity: Optional[str]=None
    entity_id: Optional[str]=None
    metadata: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutLogsId(BaseModel):
    id: int = Field(...)
    actor_user_id: Optional[int]=None
    action: Optional[str]=None
    entity: Optional[str]=None
    entity_id: Optional[str]=None
    metadata: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    role_id: Optional[int]=None
    manager_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAssets(BaseModel):
    assigned_to_employee_id: Optional[int]=None
    asset_tag: Optional[str]=None
    type: Optional[str]=None
    assigned_date: Optional[Any]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: int = Field(...)
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    employee_code: Optional[str]=None
    department: Optional[str]=None
    job_title: Optional[str]=None
    join_date: Optional[Any]=None
    status: Optional[str]=None
    pan: Optional[str]=None
    aadhar: Optional[str]=None
    bank_account: Optional[str]=None
    bank_ifsc: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPermissionsId(BaseModel):
    id: int = Field(...)
    role_id: Optional[int]=None
    module_name: Optional[str]=None
    access_type: Optional[str]=None
    is_allowed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    manager_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaverequests(BaseModel):
    employee_id: Optional[int]=None
    approved_by_user_id: Optional[int]=None
    leave_type: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    total_days: Optional[Any]=None
    status: Optional[str]=None
    reason: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    user_id: Optional[int]=None
    employee_code: Optional[str]=None
    department: Optional[str]=None
    job_title: Optional[str]=None
    join_date: Optional[Any]=None
    status: Optional[str]=None
    pan: Optional[str]=None
    aadhar: Optional[str]=None
    bank_account: Optional[str]=None
    bank_ifsc: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaverequestsId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    approved_by_user_id: Optional[int]=None
    leave_type: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    total_days: Optional[Any]=None
    status: Optional[str]=None
    reason: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteLeaverequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_leaverequests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAssetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRolesIdQueryParams(BaseModel):
    """Query parameter validation for delete_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePermissionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_permissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaverequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_leaverequests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRolesIdQueryParams(BaseModel):
    """Query parameter validation for get_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAssetsIdQueryParams(BaseModel):
    """Query parameter validation for get_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPermissionsIdQueryParams(BaseModel):
    """Query parameter validation for get_permissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
