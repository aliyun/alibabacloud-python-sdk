# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpListRegionResponseBody(DaraModel):
    def __init__(
        self,
        region_list: List[main_models.SddpListRegionResponseBodyRegionList] = None,
        request_id: str = None,
    ):
        # The list of regions that contain synchronized OSS buckets.
        self.region_list = region_list
        # The unique identifier of the request, which can be used to query call records.
        self.request_id = request_id

    def validate(self):
        if self.region_list:
            for v1 in self.region_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['RegionList'] = []
        if self.region_list is not None:
            for k1 in self.region_list:
                result['RegionList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.region_list = []
        if m.get('RegionList') is not None:
            for k1 in m.get('RegionList'):
                temp_model = main_models.SddpListRegionResponseBodyRegionList()
                self.region_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class SddpListRegionResponseBodyRegionList(DaraModel):
    def __init__(
        self,
        bucket_count: int = None,
        region_id: str = None,
        region_name: str = None,
    ):
        # The number of synchronized buckets in the region.
        self.bucket_count = bucket_count
        # The OSS region ID.
        self.region_id = region_id
        # The OSS region name.
        self.region_name = region_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_count is not None:
            result['BucketCount'] = self.bucket_count

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.region_name is not None:
            result['RegionName'] = self.region_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketCount') is not None:
            self.bucket_count = m.get('BucketCount')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RegionName') is not None:
            self.region_name = m.get('RegionName')

        return self

