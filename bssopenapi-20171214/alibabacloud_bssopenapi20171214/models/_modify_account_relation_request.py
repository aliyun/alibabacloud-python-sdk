# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ModifyAccountRelationRequest(DaraModel):
    def __init__(
        self,
        child_nick: str = None,
        child_user_id: int = None,
        parent_user_id: int = None,
        permission_codes: List[str] = None,
        relation_id: int = None,
        relation_operation: str = None,
        relation_type: str = None,
        request_id: str = None,
        role_codes: List[str] = None,
    ):
        # The display name, which is displayed on the page to clarify the account usage scenarios.
        self.child_nick = child_nick
        # The Alibaba Cloud account UID of the linked account.
        self.child_user_id = child_user_id
        # The Alibaba Cloud UID of the main account.
        self.parent_user_id = parent_user_id
        # The permissions that can be updated. Valid values:
        # 
        # - SYNCHRONIZE_FINANCE_IDENTITY: Allows synchronizing the credit-based payment identity to the linked account.
        # - SYNCHRONIZE_FINANCE_DISCOUNT_POLICY_TO_TARGET: Allows synchronizing discounts to the linked account.
        # - FORBID_WITHDRAW_CASH: Prohibits the linked account from withdrawing the balance.
        # - FORBID_MANAGE_INVOICE: Prohibits the linked account from managing invoices.
        # - CHECK_FINANCE_INFO: Allows viewing the account linking information.
        # - MANAGE_TARGET_INVOICE: Allows managing invoices of the target account.
        # - CHECK_TARGET_CONSUMPTION: Allows viewing the consumption information of the linked account.
        self.permission_codes = permission_codes
        # The relationship ID. Obtain the value from the relationId field returned by the QueryRelationList operation.
        self.relation_id = relation_id
        # The update action. Valid values:
        # - ADD: add
        # - DELETE: delete
        # 
        # This parameter is required.
        self.relation_operation = relation_operation
        # The relationship type. Currently, only enterprise_group is supported.
        self.relation_type = relation_type
        # The unique request ID, which is used to identify the request and facilitate troubleshooting.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Role update is not currently supported.
        self.role_codes = role_codes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.child_nick is not None:
            result['ChildNick'] = self.child_nick

        if self.child_user_id is not None:
            result['ChildUserId'] = self.child_user_id

        if self.parent_user_id is not None:
            result['ParentUserId'] = self.parent_user_id

        if self.permission_codes is not None:
            result['PermissionCodes'] = self.permission_codes

        if self.relation_id is not None:
            result['RelationId'] = self.relation_id

        if self.relation_operation is not None:
            result['RelationOperation'] = self.relation_operation

        if self.relation_type is not None:
            result['RelationType'] = self.relation_type

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.role_codes is not None:
            result['RoleCodes'] = self.role_codes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChildNick') is not None:
            self.child_nick = m.get('ChildNick')

        if m.get('ChildUserId') is not None:
            self.child_user_id = m.get('ChildUserId')

        if m.get('ParentUserId') is not None:
            self.parent_user_id = m.get('ParentUserId')

        if m.get('PermissionCodes') is not None:
            self.permission_codes = m.get('PermissionCodes')

        if m.get('RelationId') is not None:
            self.relation_id = m.get('RelationId')

        if m.get('RelationOperation') is not None:
            self.relation_operation = m.get('RelationOperation')

        if m.get('RelationType') is not None:
            self.relation_type = m.get('RelationType')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RoleCodes') is not None:
            self.role_codes = m.get('RoleCodes')

        return self

