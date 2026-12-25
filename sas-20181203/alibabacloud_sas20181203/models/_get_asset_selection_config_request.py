# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAssetSelectionConfigRequest(DaraModel):
    def __init__(
        self,
        business_type: str = None,
        resource_directory_account_id: int = None,
    ):
        # The business type for asset selection. Valid values:
        # 
        # - **VIRUS_SCAN_CYCLE_CONFIG**: Virus scan configuration.
        # - **VIRUS_SCAN_ONCE_TASK**: One-time virus scan task.
        # - **AGENTLESS_MALICIOUS_WHITE_LIST_[ID]**: Alert whitelist rule for agentless detection.
        # - **AGENTLESS_VUL_WHITE_LIST_[ID]**: Vulnerability whitelist rule for agentless detection.
        # - **FILE_PROTECT_RULE_SWITCH_TYPE_[ID]**: Core file protection.
        # 
        # This parameter is required.
        self.business_type = business_type
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_type is not None:
            result['BusinessType'] = self.business_type

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessType') is not None:
            self.business_type = m.get('BusinessType')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

