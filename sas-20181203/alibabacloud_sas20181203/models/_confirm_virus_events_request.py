# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ConfirmVirusEventsRequest(DaraModel):
    def __init__(
        self,
        operation_all: int = None,
        operation_code: str = None,
        operation_range: str = None,
        resource_directory_account_id: int = None,
    ):
        # Specifies whether to handle all alerts. Valid values:
        # - **1**: Yes.
        # - **0**: No.
        # 
        # This parameter is required.
        self.operation_all = operation_all
        # The handling method for the alert event. Valid values:
        # 
        # - **default**: Deep scan and removal.
        # - **ignore**: Ignore.
        # - **advance_mark_mis_info**: Add to the whitelist.
        # - **manual_handled**: Manually handled.
        # 
        # This parameter is required.
        self.operation_code = operation_code
        # The handling scope of virus defense alerts. This parameter is required when OperationAll is set to 0 and ignored when OperationAll is set to 1.
        self.operation_range = operation_range
        # The ID of the member account in the resource folder (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.operation_all is not None:
            result['OperationAll'] = self.operation_all

        if self.operation_code is not None:
            result['OperationCode'] = self.operation_code

        if self.operation_range is not None:
            result['OperationRange'] = self.operation_range

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OperationAll') is not None:
            self.operation_all = m.get('OperationAll')

        if m.get('OperationCode') is not None:
            self.operation_code = m.get('OperationCode')

        if m.get('OperationRange') is not None:
            self.operation_range = m.get('OperationRange')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

