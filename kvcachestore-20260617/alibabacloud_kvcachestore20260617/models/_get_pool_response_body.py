# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_kvcachestore20260617 import models as main_models
from darabonba.model import DaraModel

class GetPoolResponseBody(DaraModel):
    def __init__(
        self,
        pool: main_models.GetPoolResponseBodyPool = None,
        request_id: str = None,
    ):
        # The pool details.
        self.pool = pool
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.pool:
            self.pool.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pool is not None:
            result['Pool'] = self.pool.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Pool') is not None:
            temp_model = main_models.GetPoolResponseBodyPool()
            self.pool = temp_model.from_map(m.get('Pool'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetPoolResponseBodyPool(DaraModel):
    def __init__(
        self,
        access_endpoint: str = None,
        create_time: str = None,
        description: str = None,
        endpoint_service_whitelist: List[str] = None,
        name: str = None,
        pool_id: str = None,
        region_id: str = None,
        status: str = None,
        zone_id: str = None,
    ):
        # The access endpoint, which is the user-side endpoint domain name. This parameter is returned only when the access link is Active.
        self.access_endpoint = access_endpoint
        # The creation time in ISO 8601 format.
        self.create_time = create_time
        # The pool description.
        self.description = description
        # The list of account UIDs in the endpoint service whitelist.
        self.endpoint_service_whitelist = endpoint_service_whitelist
        # The pool name.
        self.name = name
        # Pool ID
        self.pool_id = pool_id
        # The region ID.
        self.region_id = region_id
        # The pool status. Valid values: Creating, Created, Stopping, Stopped, Resuming, and Deleting.
        self.status = status
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_endpoint is not None:
            result['AccessEndpoint'] = self.access_endpoint

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.endpoint_service_whitelist is not None:
            result['EndpointServiceWhitelist'] = self.endpoint_service_whitelist

        if self.name is not None:
            result['Name'] = self.name

        if self.pool_id is not None:
            result['PoolId'] = self.pool_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.status is not None:
            result['Status'] = self.status

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessEndpoint') is not None:
            self.access_endpoint = m.get('AccessEndpoint')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EndpointServiceWhitelist') is not None:
            self.endpoint_service_whitelist = m.get('EndpointServiceWhitelist')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PoolId') is not None:
            self.pool_id = m.get('PoolId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

