# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateSelectionKeyByTypeRequest(DaraModel):
    def __init__(
        self,
        business_type: str = None,
        client_token: str = None,
        dry_run: bool = None,
        resource_directory_account_id: int = None,
        selection_key: str = None,
    ):
        # The business type for asset selection. Valid values:
        # 
        # - **VIRUS_SCAN_CYCLE_CONFIG**: Virus scan configuration.
        # - **VIRUS_SCAN_ONCE_TASK**: One-time virus scan task.
        # - **AGENTLESS_MALICIOUS_WHITE_LIST_[ID]**: Agentless detection alert whitelist rule.
        # - **AGENTLESS_VUL_WHITE_LIST_[ID]**: Agentless detection vulnerability whitelist rule.
        # - **FILE_PROTECT_RULE_SWITCH_TYPE_[ID]**: Core file protection.
        self.business_type = business_type
        # The client token used to ensure request idempotence. Different requests must use different tokens. The token supports only ASCII characters and can be up to 64 characters in length.
        self.client_token = client_token
        # Specifies whether to perform a dry run. Valid values:
        # - true: Performs a dry run without executing the actual operation.
        # - false: Executes the actual operation.
        self.dry_run = dry_run
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The unique identifier for the current asset selection.
        self.selection_key = selection_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_type is not None:
            result['BusinessType'] = self.business_type

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.selection_key is not None:
            result['SelectionKey'] = self.selection_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessType') is not None:
            self.business_type = m.get('BusinessType')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SelectionKey') is not None:
            self.selection_key = m.get('SelectionKey')

        return self

