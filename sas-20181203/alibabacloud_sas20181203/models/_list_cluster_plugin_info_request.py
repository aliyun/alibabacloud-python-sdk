# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListClusterPluginInfoRequest(DaraModel):
    def __init__(
        self,
        cluster_ids: List[str] = None,
        lang: str = None,
        plugin_name: str = None,
        resource_directory_account_id: int = None,
    ):
        # The list of cluster IDs.
        # 
        # This parameter is required.
        self.cluster_ids = cluster_ids
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The name of the plugin.
        self.plugin_name = plugin_name
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_ids is not None:
            result['ClusterIds'] = self.cluster_ids

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.plugin_name is not None:
            result['PluginName'] = self.plugin_name

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterIds') is not None:
            self.cluster_ids = m.get('ClusterIds')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PluginName') is not None:
            self.plugin_name = m.get('PluginName')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

