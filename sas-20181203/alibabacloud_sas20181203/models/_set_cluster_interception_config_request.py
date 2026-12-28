# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetClusterInterceptionConfigRequest(DaraModel):
    def __init__(
        self,
        cluster_ids: str = None,
        resource_directory_account_id: int = None,
        switch_on: int = None,
        switch_type: int = None,
    ):
        # The cluster IDs. Separate multiple cluster IDs with commas (,).
        # >You can call the [ListClusterInterceptionConfig](~~ListClusterInterceptionConfig~~) operation to retrieve this parameter.
        # 
        # This parameter is required.
        self.cluster_ids = cluster_ids
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The operation to perform on the switch. Valid values:
        # - **1**: Enable.
        # - **0**: Disable.
        # 
        # This parameter is required.
        self.switch_on = switch_on
        # The type of the switch to configure. Valid values:
        # - **0**: Interception feature switch.
        # - **1**: Interception type switch.
        # - **2**: Interception history switch.
        # 
        # This parameter is required.
        self.switch_type = switch_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_ids is not None:
            result['ClusterIds'] = self.cluster_ids

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.switch_on is not None:
            result['SwitchOn'] = self.switch_on

        if self.switch_type is not None:
            result['SwitchType'] = self.switch_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterIds') is not None:
            self.cluster_ids = m.get('ClusterIds')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SwitchOn') is not None:
            self.switch_on = m.get('SwitchOn')

        if m.get('SwitchType') is not None:
            self.switch_type = m.get('SwitchType')

        return self

