# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyContainerScanConfigRequest(DaraModel):
    def __init__(
        self,
        app_names: str = None,
        cluster_id: str = None,
        lang: str = None,
        resource_directory_account_id: int = None,
    ):
        # The names of the container applications.
        # > Note: This parameter is actually required. If it is not provided, the operation returns error code -101 (HTTP 400) and the error message "illegal parameter, param is appNames".
        self.app_names = app_names
        # The ID of the container cluster.
        # > You can call the [DescribeGroupedContainerInstances](~~DescribeGroupedContainerInstances~~) operation to query the value of this parameter.
        # > Note: This parameter is actually required. If it is not provided, the operation returns error code -101 (HTTP 400) and the error message "illegal parameter, param is clusterId".
        self.cluster_id = cluster_id
        # Sets the language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_names is not None:
            result['AppNames'] = self.app_names

        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppNames') is not None:
            self.app_names = m.get('AppNames')

        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

