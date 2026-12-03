# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListAccessTokensRequest(DaraModel):
    def __init__(
        self,
        access_token_id: List[str] = None,
        name: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        status: str = None,
    ):
        # The collection of activation code information.
        self.access_token_id = access_token_id
        # The name of the activation code.
        self.name = name
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        # The status of the activation code. Valid values:
        # 
        # - activated: Activated.
        # 
        # - unactivated: Unactivated.
        # - expired: Expired.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_token_id is not None:
            result['AccessTokenId'] = self.access_token_id

        if self.name is not None:
            result['Name'] = self.name

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessTokenId') is not None:
            self.access_token_id = m.get('AccessTokenId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

