# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAuthorizationUrlRequest(DaraModel):
    def __init__(
        self,
        end_date: str = None,
        owner_id: int = None,
        phone_no: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        scheme_id: int = None,
    ):
        # The end date of the authorization. This parameter is required for contract-based schemes. Format: yyyy-MM-dd.
        self.end_date = end_date
        self.owner_id = owner_id
        # The phone number.
        # 
        # This parameter is required.
        self.phone_no = phone_no
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The ID of the authorization scenario. You can view the authorization scenario ID on the **Authorization Scenario Management** page in the **Phone  Number Verification Service** console.
        # 
        # This parameter is required.
        self.scheme_id = scheme_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.phone_no is not None:
            result['PhoneNo'] = self.phone_no

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.scheme_id is not None:
            result['SchemeId'] = self.scheme_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PhoneNo') is not None:
            self.phone_no = m.get('PhoneNo')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SchemeId') is not None:
            self.scheme_id = m.get('SchemeId')

        return self

