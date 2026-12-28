# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ModifyWebLockProcessStatusRequest(DaraModel):
    def __init__(
        self,
        deal_all: int = None,
        operate_info: str = None,
        process_path: List[str] = None,
        resource_directory_account_id: int = None,
        status: int = None,
        uuid: str = None,
    ):
        # Specifies whether to simultaneously process servers that run the same process. Valid values:
        # - **0**: No.
        # - **1**: Yes.
        self.deal_all = deal_all
        # The operation parameters passed when you set the status of tamper-proofing processes in batches. The parameters are passed in JSON format.
        self.operate_info = operate_info
        # The list of process paths.
        self.process_path = process_path
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The status of the tamper-proofing process. Valid values:
        # - **0**: Remove from the whitelist.
        # - **1**: Add to the whitelist.
        self.status = status
        # The UUID of the server for which you want to set the tamper-proofing process status. This parameter is required. If this parameter is not provided, the service returns HTTP 400, error code -101, and the error message "illegal parameter, param is uuid".
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deal_all is not None:
            result['DealAll'] = self.deal_all

        if self.operate_info is not None:
            result['OperateInfo'] = self.operate_info

        if self.process_path is not None:
            result['ProcessPath'] = self.process_path

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status is not None:
            result['Status'] = self.status

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DealAll') is not None:
            self.deal_all = m.get('DealAll')

        if m.get('OperateInfo') is not None:
            self.operate_info = m.get('OperateInfo')

        if m.get('ProcessPath') is not None:
            self.process_path = m.get('ProcessPath')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

