# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryUserMinutesPermissionResponseBody(DaraModel):
    def __init__(
        self,
        has_permission: bool = None,
        request_id: str = None,
        role_type: str = None,
        staff_id: str = None,
        task_uuid: str = None,
        vendor_request_id: str = None,
        vendor_type: str = None,
    ):
        self.has_permission = has_permission
        self.request_id = request_id
        self.role_type = role_type
        self.staff_id = staff_id
        self.task_uuid = task_uuid
        self.vendor_request_id = vendor_request_id
        self.vendor_type = vendor_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.has_permission is not None:
            result['hasPermission'] = self.has_permission

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.role_type is not None:
            result['roleType'] = self.role_type

        if self.staff_id is not None:
            result['staffId'] = self.staff_id

        if self.task_uuid is not None:
            result['taskUuid'] = self.task_uuid

        if self.vendor_request_id is not None:
            result['vendorRequestId'] = self.vendor_request_id

        if self.vendor_type is not None:
            result['vendorType'] = self.vendor_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hasPermission') is not None:
            self.has_permission = m.get('hasPermission')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('roleType') is not None:
            self.role_type = m.get('roleType')

        if m.get('staffId') is not None:
            self.staff_id = m.get('staffId')

        if m.get('taskUuid') is not None:
            self.task_uuid = m.get('taskUuid')

        if m.get('vendorRequestId') is not None:
            self.vendor_request_id = m.get('vendorRequestId')

        if m.get('vendorType') is not None:
            self.vendor_type = m.get('vendorType')

        return self

