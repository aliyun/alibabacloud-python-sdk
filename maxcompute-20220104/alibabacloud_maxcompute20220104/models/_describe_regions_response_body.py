# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class DescribeRegionsResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.DescribeRegionsResponseBodyData] = None,
        request_id: str = None,
    ):
        # The list of MaxCompute regions.
        self.data = data
        # The request ID of the current call, which can be used to query request logs and troubleshoot exceptions.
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
        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.DescribeRegionsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class DescribeRegionsResponseBodyData(DaraModel):
    def __init__(
        self,
        en_name: str = None,
        local_name: str = None,
        region_endpoint: str = None,
        region_id: str = None,
    ):
        # The English name of the region.
        self.en_name = en_name
        # The region name displayed in the requested language.
        self.local_name = local_name
        # The MaxCompute endpoint of the region.
        self.region_endpoint = region_endpoint
        # The region ID.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.en_name is not None:
            result['enName'] = self.en_name

        if self.local_name is not None:
            result['localName'] = self.local_name

        if self.region_endpoint is not None:
            result['regionEndpoint'] = self.region_endpoint

        if self.region_id is not None:
            result['regionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enName') is not None:
            self.en_name = m.get('enName')

        if m.get('localName') is not None:
            self.local_name = m.get('localName')

        if m.get('regionEndpoint') is not None:
            self.region_endpoint = m.get('regionEndpoint')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        return self

