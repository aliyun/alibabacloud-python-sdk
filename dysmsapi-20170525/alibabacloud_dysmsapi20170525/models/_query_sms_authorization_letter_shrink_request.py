# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QuerySmsAuthorizationLetterShrinkRequest(DaraModel):
    def __init__(
        self,
        authorization_letter_id_list_shrink: str = None,
        organization_code: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        sign_name: str = None,
        state: str = None,
        status: str = None,
    ):
        # The list of authorization letter IDs.
        self.authorization_letter_id_list_shrink = authorization_letter_id_list_shrink
        # The unified social credit code of the authorizing party. The length cannot exceed 150 characters.
        self.organization_code = organization_code
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The signature name. If the authorization scope includes multiple signatures when you create the authorization letter, the authorization letters that contain this signature are returned.
        self.sign_name = sign_name
        # The review status of the authorization letter, which is related to the signature review status. Valid values:
        # - **INT**: Pending review. The authorization letter is created and enters the review process after you submit a signature application.
        # - **PASSED**: Approved. When a signature in the authorized signature scope of the authorization letter is approved, the status of the authorization letter changes to PASSED.
        self.state = state
        # The availability status of the authorization letter, which is related to the validity period of the authorization letter. Valid values:
        # 
        # - **VALID**: Available. The authorization letter is within its validity period.
        # - **INVALID**: Unavailable. The authorization letter has expired.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization_letter_id_list_shrink is not None:
            result['AuthorizationLetterIdList'] = self.authorization_letter_id_list_shrink

        if self.organization_code is not None:
            result['OrganizationCode'] = self.organization_code

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.state is not None:
            result['State'] = self.state

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthorizationLetterIdList') is not None:
            self.authorization_letter_id_list_shrink = m.get('AuthorizationLetterIdList')

        if m.get('OrganizationCode') is not None:
            self.organization_code = m.get('OrganizationCode')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

