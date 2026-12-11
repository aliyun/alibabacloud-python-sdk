# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListStorageAccessPointsRequest(DaraModel):
    def __init__(
        self,
        access_point_name: str = None,
        file_system_id: str = None,
        page_number: int = None,
        page_size: int = None,
        role_arn: str = None,
    ):
        # The search keyword.
        self.access_point_name = access_point_name
        # The file system ID.
        # 
        # This parameter is required.
        self.file_system_id = file_system_id
        # The page number.
        self.page_number = page_number
        # The number of items per page.
        self.page_size = page_size
        # The ARN of the role.
        # 
        # This parameter is required.
        self.role_arn = role_arn

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_point_name is not None:
            result['AccessPointName'] = self.access_point_name

        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.role_arn is not None:
            result['RoleArn'] = self.role_arn

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessPointName') is not None:
            self.access_point_name = m.get('AccessPointName')

        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RoleArn') is not None:
            self.role_arn = m.get('RoleArn')

        return self

