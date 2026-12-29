# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpUpdateTaskStatusRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
        id: int = None,
        lang: str = None,
        status: int = None,
    ):
        # The name of the OSS bucket.
        # 
        # This parameter is required.
        self.bucket_name = bucket_name
        # The ID of the region where the OSS bucket resides. Select this region when you call this operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The ID of the recognition task. The value must match the task in the specified region and bucket.
        self.id = id
        # The language of the localizable text in the response. Common values include zh_cn for Simplified Chinese and en_us for English.
        self.lang = lang
        # Sets the scheduling status of the periodic task. A value of `1` indicates that the task is enabled or resumed, and subsequent tasks are scheduled based on the original cycle. A value of `2` indicates that the task is paused to temporarily stop scanning. Pausing prevents subsequent periodic runs and stops subtasks that are still being created or running.
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.bucket_region_id is not None:
            result['BucketRegionId'] = self.bucket_region_id

        if self.id is not None:
            result['Id'] = self.id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

