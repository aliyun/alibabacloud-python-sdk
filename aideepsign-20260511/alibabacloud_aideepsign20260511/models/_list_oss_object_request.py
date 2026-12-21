# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListOssObjectRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
        source_prefix: str = None,
    ):
        # The name of the user\"s OSS bucket. You must authorize the service-linked role AliyunServiceRoleForAIDeepSign to access the bucket in advance.
        # 
        # This parameter is required.
        self.bucket_name = bucket_name
        # The region of the user\"s OSS bucket. It must match the actual region of the bucket.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The prefix of the input directory. Valid values are ai-deepsign/ or its subdirectories. If the trailing slash is omitted, the service appends it before querying. The maximum length after appending is 1,023 UTF-8 bytes.
        # 
        # This parameter is required.
        self.source_prefix = source_prefix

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

        if self.source_prefix is not None:
            result['SourcePrefix'] = self.source_prefix

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('SourcePrefix') is not None:
            self.source_prefix = m.get('SourcePrefix')

        return self

