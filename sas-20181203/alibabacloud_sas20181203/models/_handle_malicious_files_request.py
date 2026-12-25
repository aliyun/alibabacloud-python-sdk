# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class HandleMaliciousFilesRequest(DaraModel):
    def __init__(
        self,
        file_id_list: List[int] = None,
        operation: str = None,
        resource_directory_account_id: int = None,
    ):
        # The list of IDs of the files to be processed.
        # > You can call the [ListAgentlessMaliciousFiles](~~ListAgentlessMaliciousFiles~~) operation to obtain the IDs.
        # > -
        self.file_id_list = file_id_list
        # The type of the operation. Valid values:
        # - addWhitelist: Adds the alerts to the whitelist.
        # - offWhitelist: Removes the alerts from the whitelist.
        self.operation = operation
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_id_list is not None:
            result['FileIdList'] = self.file_id_list

        if self.operation is not None:
            result['Operation'] = self.operation

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileIdList') is not None:
            self.file_id_list = m.get('FileIdList')

        if m.get('Operation') is not None:
            self.operation = m.get('Operation')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

