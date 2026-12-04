# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UnMarkMonitorAccountsRequest(DaraModel):
    def __init__(
        self,
        account_ids: str = None,
    ):
        # The IDs of the member accounts.
        # > You can invoke the [ListAccountsInResourceDirectory](~~ListAccountsInResourceDirectory~~) operation to obtain the IDs of the member accounts.
        # 
        # This parameter is required.
        self.account_ids = account_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_ids is not None:
            result['AccountIds'] = self.account_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountIds') is not None:
            self.account_ids = m.get('AccountIds')

        return self

