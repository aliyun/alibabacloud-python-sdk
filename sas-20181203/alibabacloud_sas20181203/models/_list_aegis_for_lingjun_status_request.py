# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListAegisForLingjunStatusRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        uuids: List[str] = None,
    ):
        self.resource_directory_account_id = resource_directory_account_id
        # The list of UUIDs that uniquely identify Lingjun bare metal instances.
        # 
        # This parameter is required. If this parameter is not provided, the service returns an HTTP 400 fault with the error message "illegal parameter, param is uuids".
        self.uuids = uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        return self

