# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIncidentImpactResourcesRequest(DaraModel):
    def __init__(
        self,
        incident_id: str = None,
        page_number: int = None,
        page_size: int = None,
        resource_id: str = None,
    ):
        # 事件单号
        # 
        # This parameter is required.
        self.incident_id = incident_id
        # 页码，从1开始
        # 
        # This parameter is required.
        self.page_number = page_number
        # 每页条数
        # 
        # This parameter is required.
        self.page_size = page_size
        # 资源ID过滤
        self.resource_id = resource_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.incident_id is not None:
            result['IncidentId'] = self.incident_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IncidentId') is not None:
            self.incident_id = m.get('IncidentId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        return self

