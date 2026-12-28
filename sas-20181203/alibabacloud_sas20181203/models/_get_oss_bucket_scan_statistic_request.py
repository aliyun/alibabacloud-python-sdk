# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetOssBucketScanStatisticRequest(DaraModel):
    def __init__(
        self,
        bucket_name_list: List[str] = None,
        resource_directory_account_id: int = None,
        source: str = None,
    ):
        # The list of bucket names.
        self.bucket_name_list = bucket_name_list
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The data source. Valid values:
        # - **API**: API detection
        # - **OSS**: OSS detection
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name_list is not None:
            result['BucketNameList'] = self.bucket_name_list

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source is not None:
            result['Source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketNameList') is not None:
            self.bucket_name_list = m.get('BucketNameList')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        return self

