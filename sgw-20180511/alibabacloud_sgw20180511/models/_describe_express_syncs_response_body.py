# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class DescribeExpressSyncsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        express_syncs: main_models.DescribeExpressSyncsResponseBodyExpressSyncs = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        self.express_syncs = express_syncs
        # The description of the request result.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The request result. Valid values:
        #  - true: Yes.
        #  - false: No.
        self.success = success

    def validate(self):
        if self.express_syncs:
            self.express_syncs.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.express_syncs is not None:
            result['ExpressSyncs'] = self.express_syncs.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('ExpressSyncs') is not None:
            temp_model = main_models.DescribeExpressSyncsResponseBodyExpressSyncs()
            self.express_syncs = temp_model.from_map(m.get('ExpressSyncs'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeExpressSyncsResponseBodyExpressSyncs(DaraModel):
    def __init__(
        self,
        express_sync: List[main_models.DescribeExpressSyncsResponseBodyExpressSyncsExpressSync] = None,
    ):
        self.express_sync = express_sync

    def validate(self):
        if self.express_sync:
            for v1 in self.express_sync:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ExpressSync'] = []
        if self.express_sync is not None:
            for k1 in self.express_sync:
                result['ExpressSync'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.express_sync = []
        if m.get('ExpressSync') is not None:
            for k1 in m.get('ExpressSync'):
                temp_model = main_models.DescribeExpressSyncsResponseBodyExpressSyncsExpressSync()
                self.express_sync.append(temp_model.from_map(k1))

        return self

class DescribeExpressSyncsResponseBodyExpressSyncsExpressSync(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_prefix: str = None,
        bucket_region: str = None,
        description: str = None,
        express_sync_id: str = None,
        mns_topic: str = None,
        name: str = None,
    ):
        self.bucket_name = bucket_name
        self.bucket_prefix = bucket_prefix
        self.bucket_region = bucket_region
        self.description = description
        self.express_sync_id = express_sync_id
        self.mns_topic = mns_topic
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.bucket_prefix is not None:
            result['BucketPrefix'] = self.bucket_prefix

        if self.bucket_region is not None:
            result['BucketRegion'] = self.bucket_region

        if self.description is not None:
            result['Description'] = self.description

        if self.express_sync_id is not None:
            result['ExpressSyncId'] = self.express_sync_id

        if self.mns_topic is not None:
            result['MnsTopic'] = self.mns_topic

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketPrefix') is not None:
            self.bucket_prefix = m.get('BucketPrefix')

        if m.get('BucketRegion') is not None:
            self.bucket_region = m.get('BucketRegion')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ExpressSyncId') is not None:
            self.express_sync_id = m.get('ExpressSyncId')

        if m.get('MnsTopic') is not None:
            self.mns_topic = m.get('MnsTopic')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

