# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateTenantUserRolesRequest(DaraModel):
    def __init__(
        self,
        account_id: str = None,
        grant: List[str] = None,
        revoke: List[str] = None,
    ):
        # The user account ID in the MaxCompute tenant.
        self.account_id = account_id
        # The list of tenant role names to be granted to the user.
        self.grant = grant
        # The list of tenant role names to be revoked from the user.
        self.revoke = revoke

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_id is not None:
            result['accountId'] = self.account_id

        if self.grant is not None:
            result['grant'] = self.grant

        if self.revoke is not None:
            result['revoke'] = self.revoke

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accountId') is not None:
            self.account_id = m.get('accountId')

        if m.get('grant') is not None:
            self.grant = m.get('grant')

        if m.get('revoke') is not None:
            self.revoke = m.get('revoke')

        return self

