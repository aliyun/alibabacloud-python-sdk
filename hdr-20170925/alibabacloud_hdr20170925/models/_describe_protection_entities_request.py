# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeProtectionEntitiesRequest(DaraModel):
    def __init__(
        self,
        group_id: str = None,
        instance_id: str = None,
        instance_name: str = None,
        page_number: int = None,
        page_size: int = None,
        protection_instance_id: str = None,
        statuses: str = None,
    ):
        # The ID of the protection group.
        self.group_id = group_id
        # The instance ID of the production instance.
        self.instance_id = instance_id
        # The name of the production instance.
        self.instance_name = instance_name
        # The current page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The instance ID of the protected instance.
        self.protection_instance_id = protection_instance_id
        # The instance status of the protected instances. Refer to the output.
        self.statuses = statuses

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.protection_instance_id is not None:
            result['ProtectionInstanceId'] = self.protection_instance_id

        if self.statuses is not None:
            result['Statuses'] = self.statuses

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProtectionInstanceId') is not None:
            self.protection_instance_id = m.get('ProtectionInstanceId')

        if m.get('Statuses') is not None:
            self.statuses = m.get('Statuses')

        return self

