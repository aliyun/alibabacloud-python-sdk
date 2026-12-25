# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class DescribeIntranetRegionsResponseBody(DaraModel):
    def __init__(
        self,
        message: str = None,
        regions: List[main_models.DescribeIntranetRegionsResponseBodyRegions] = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result message of the region query.
        self.message = message
        # The list of regions that support internal network probing.
        self.regions = regions
        # Id of the request
        self.request_id = request_id
        # Indicates whether the region query is successful. A value of `true` indicates success, and `false` indicates failure.
        self.success = success

    def validate(self):
        if self.regions:
            for v1 in self.regions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['message'] = self.message

        result['regions'] = []
        if self.regions is not None:
            for k1 in self.regions:
                result['regions'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('message') is not None:
            self.message = m.get('message')

        self.regions = []
        if m.get('regions') is not None:
            for k1 in m.get('regions'):
                temp_model = main_models.DescribeIntranetRegionsResponseBodyRegions()
                self.regions.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class DescribeIntranetRegionsResponseBodyRegions(DaraModel):
    def __init__(
        self,
        region_cn: str = None,
        region_en: str = None,
    ):
        # The display name of the region, which is the configured Chinese name for the region.
        self.region_cn = region_cn
        # The ID of the region that supports internal network probing.
        self.region_en = region_en

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.region_cn is not None:
            result['regionCN'] = self.region_cn

        if self.region_en is not None:
            result['regionEN'] = self.region_en

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('regionCN') is not None:
            self.region_cn = m.get('regionCN')

        if m.get('regionEN') is not None:
            self.region_en = m.get('regionEN')

        return self

