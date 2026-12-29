# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class InstallHybridProxyRequest(DaraModel):
    def __init__(
        self,
        cluster_name: str = None,
        install_code: str = None,
        resource_directory_account_id: int = None,
        yundun_uuids: List[str] = None,
    ):
        # The name of the cluster.
        # 
        # This parameter is required. If it is not provided, the service returns HTTP 400 with the error message Illegal parameter.
        self.cluster_name = cluster_name
        # The client installation code.
        # 
        # This parameter is required. If it is not provided, the service returns HTTP 400 with the error message Illegal parameter.
        self.install_code = install_code
        self.resource_directory_account_id = resource_directory_account_id
        # The list of UUIDs for the proxy machines.
        # 
        # This parameter is required. If it is not provided, the service returns HTTP 400 with the error message Illegal parameter.
        self.yundun_uuids = yundun_uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_name is not None:
            result['ClusterName'] = self.cluster_name

        if self.install_code is not None:
            result['InstallCode'] = self.install_code

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.yundun_uuids is not None:
            result['YundunUuids'] = self.yundun_uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterName') is not None:
            self.cluster_name = m.get('ClusterName')

        if m.get('InstallCode') is not None:
            self.install_code = m.get('InstallCode')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('YundunUuids') is not None:
            self.yundun_uuids = m.get('YundunUuids')

        return self

