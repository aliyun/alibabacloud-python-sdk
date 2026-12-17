# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class DescribeRegionsResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.DescribeRegionsResponseBodyData] = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.DescribeRegionsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeRegionsResponseBodyData(DaraModel):
    def __init__(
        self,
        endpoints: Dict[str, main_models.DataEndpointsValue] = None,
        management_center: str = None,
        region_id: str = None,
    ):
        self.endpoints = endpoints
        self.management_center = management_center
        self.region_id = region_id

    def validate(self):
        if self.endpoints:
            for v1 in self.endpoints.values():
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Endpoints'] = {}
        if self.endpoints is not None:
            for k1, v1 in self.endpoints.items():
                result['Endpoints'][k1] = v1.to_map() if v1 else None

        if self.management_center is not None:
            result['ManagementCenter'] = self.management_center

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.endpoints = {}
        if m.get('Endpoints') is not None:
            for k1, v1 in m.get('Endpoints').items():
                temp_model = main_models.DataEndpointsValue()
                self.endpoints[k1] = temp_model.from_map(v1)

        if m.get('ManagementCenter') is not None:
            self.management_center = m.get('ManagementCenter')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

