# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTenantObjectBindingsByAsyncRequest(DaraModel):
    def __init__(
        self,
        key: str = None,
        marker: str = None,
        max_item: int = None,
        name: str = None,
        region_id: str = None,
        tenant_id: str = None,
        type: str = None,
    ):
        # The query dimension. A value of project indicates that resources bound to a specified project are queried. A value of tenant indicates that projects bound to a specified resource are queried.
        # 
        # This parameter is required.
        self.key = key
        # The pagination cursor. This parameter can be omitted for the first query. To query the next page, pass the marker returned from the previous page.
        self.marker = marker
        # The maximum number of records to query per page. Default value: 10. If a value greater than 10 is specified, it is processed as 10.
        self.max_item = max_item
        # The name of the bound object. If key is project, specify the project name. If key is tenant, specify the tenant resource name.
        # 
        # This parameter is required.
        self.name = name
        # The MaxCompute region ID where the resource resides. If omitted, the region in the call context is used.
        self.region_id = region_id
        # The MaxCompute tenant ID. If omitted, the tenant in the call context is used.
        self.tenant_id = tenant_id
        # The type of the resource to attach. Common valid values include QUOTA (quota), NETWORKLINK (network connectivity), SERVER (external data source), and IMAGE (image).
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        if self.name is not None:
            result['name'] = self.name

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

