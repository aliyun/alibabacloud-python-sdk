# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OperateBucketScanTaskRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        operate_code: int = None,
        resource_directory_account_id: int = None,
        source: str = None,
    ):
        # The name of the bucket. Note: This parameter is actually required. If it is not provided, the API returns InvalidBucketName (400).
        self.bucket_name = bucket_name
        # The operation to perform on the bucket. Valid values:
        # 
        # - **1**: Cancel the scan.
        self.operate_code = operate_code
        # The ID of the member account in the resource directory. This is an Alibaba Cloud account.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The business source. Valid values:
        # - **OSS**: OSS.
        # - **NAS**: NAS.
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.operate_code is not None:
            result['OperateCode'] = self.operate_code

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source is not None:
            result['Source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('OperateCode') is not None:
            self.operate_code = m.get('OperateCode')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        return self

