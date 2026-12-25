# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeClusterScannerListRequest(DaraModel):
    def __init__(
        self,
        cluster_id_list: List[str] = None,
        lang: str = None,
        resource_directory_account_id: int = None,
        status_list: List[str] = None,
    ):
        # The list of cluster IDs.
        # 
        # You must specify at least one of StatusList and ClusterIdList. If neither is specified, the API returns HTTP 400 with the error code InvalidParam.
        # 
        # An ACK container cluster must exist before the call. You can obtain cluster IDs by calling the [DescribeClusters](https://api.aliyun.com/document/CS/2015-12-15/DescribeClusters) operation of Container Service.
        self.cluster_id_list = cluster_id_list
        # The language of the request and response.
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        self.resource_directory_account_id = resource_directory_account_id
        # The list of scanner statuses. Valid values:
        # - **online**: Running
        # - **offline**: Offline
        # - **not_installed**: Not installed
        # 
        # You must specify at least one of StatusList and ClusterIdList. If neither is specified, the API returns HTTP 400 with the error code InvalidParam.
        # 
        # If you specify a value other than online, offline, or not_installed, the service does not return a parameter validation error. Instead, it returns an empty list.
        self.status_list = status_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id_list is not None:
            result['ClusterIdList'] = self.cluster_id_list

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status_list is not None:
            result['StatusList'] = self.status_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterIdList') is not None:
            self.cluster_id_list = m.get('ClusterIdList')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('StatusList') is not None:
            self.status_list = m.get('StatusList')

        return self

