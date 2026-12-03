# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateAuditRequestShrinkRequest(DaraModel):
    def __init__(
        self,
        audit_record_shrink: str = None,
        audit_result: str = None,
        cust_space_id: str = None,
        owner_id: int = None,
        request_no: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The Viber audit items.
        # 
        # This parameter is required.
        self.audit_record_shrink = audit_record_shrink
        # The audit result.
        self.audit_result = audit_result
        # The space ID or instance ID of the ISV sub-customer. This is the channel ID. You can view it on the [Channel Management](https://chatapp.console.aliyun.com/ChannelsManagement) page.
        # 
        # This parameter is required.
        self.cust_space_id = cust_space_id
        self.owner_id = owner_id
        # The request number to update.
        # 
        # This parameter is required.
        self.request_no = request_no
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audit_record_shrink is not None:
            result['AuditRecord'] = self.audit_record_shrink

        if self.audit_result is not None:
            result['AuditResult'] = self.audit_result

        if self.cust_space_id is not None:
            result['CustSpaceId'] = self.cust_space_id

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.request_no is not None:
            result['RequestNo'] = self.request_no

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuditRecord') is not None:
            self.audit_record_shrink = m.get('AuditRecord')

        if m.get('AuditResult') is not None:
            self.audit_result = m.get('AuditResult')

        if m.get('CustSpaceId') is not None:
            self.cust_space_id = m.get('CustSpaceId')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('RequestNo') is not None:
            self.request_no = m.get('RequestNo')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

