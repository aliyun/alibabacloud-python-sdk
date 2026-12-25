# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DetectOssObjectRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
        lang: str = None,
        object_key: str = None,
        result_id: str = None,
        template_id: int = None,
    ):
        # The name of the OSS bucket where the target object is located. Specify only the bucket name. Keep it consistent with the value used during submission when querying.
        # 
        # This parameter is required.
        self.bucket_name = bucket_name
        # The ID of the region where the bucket is located. It must be the same as the region where the API is called. Use the region used during task submission when querying.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The language of the request. Valid values: zh_cn for Simplified Chinese and en_us for American English.
        self.lang = lang
        # The full name of the object in the bucket, including the directory prefix. The name is case-sensitive. Do not add oss:// or the bucket name. Keep it consistent with the value used during submission when querying.
        # 
        # This parameter is required.
        self.object_key = object_key
        # The ID of the detection result. Omit this parameter when submitting a new task. When querying, specify the ResultId returned by the first call. Do not specify RequestId.
        self.result_id = result_id
        # The ID of the detection template. This parameter is required during submission and must be a positive integer. You can call ListTemplates, select a template available to the current account from the returned Items, and specify its Id. You can omit this parameter when querying. If specified, it must be the same as the value used during submission.
        self.template_id = template_id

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

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.object_key is not None:
            result['ObjectKey'] = self.object_key

        if self.result_id is not None:
            result['ResultId'] = self.result_id

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ObjectKey') is not None:
            self.object_key = m.get('ObjectKey')

        if m.get('ResultId') is not None:
            self.result_id = m.get('ResultId')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

