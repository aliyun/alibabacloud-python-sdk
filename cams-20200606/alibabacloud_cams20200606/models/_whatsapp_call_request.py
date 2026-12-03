# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cams20200606 import models as main_models
from darabonba.model import DaraModel

class WhatsappCallRequest(DaraModel):
    def __init__(
        self,
        business_number: str = None,
        call_action: str = None,
        call_id: str = None,
        cust_space_id: str = None,
        owner_id: int = None,
        recipient_type: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        session: main_models.WhatsappCallRequestSession = None,
        user_number: str = None,
    ):
        # The business phone number.
        # 
        # This parameter is required.
        self.business_number = business_number
        # The call action.
        # 
        # This parameter is required.
        self.call_action = call_action
        # The call ID.
        self.call_id = call_id
        # The space ID or instance ID of the ISV sub-customer, which is the channel ID. You can view it on the <props="china">[Channel Management](https://chatapp.console.aliyun.com/ChannelsManagement)<props="intl">[Channel Management](https://chatapp.console.alibabacloud.com/CustomerList) page.
        # 
        # This parameter is required.
        self.cust_space_id = cust_space_id
        self.owner_id = owner_id
        # The recipient type.
        self.recipient_type = recipient_type
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The call negotiation information.
        self.session = session
        # The user phone number.
        self.user_number = user_number

    def validate(self):
        if self.session:
            self.session.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_number is not None:
            result['BusinessNumber'] = self.business_number

        if self.call_action is not None:
            result['CallAction'] = self.call_action

        if self.call_id is not None:
            result['CallId'] = self.call_id

        if self.cust_space_id is not None:
            result['CustSpaceId'] = self.cust_space_id

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.recipient_type is not None:
            result['RecipientType'] = self.recipient_type

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.session is not None:
            result['Session'] = self.session.to_map()

        if self.user_number is not None:
            result['UserNumber'] = self.user_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessNumber') is not None:
            self.business_number = m.get('BusinessNumber')

        if m.get('CallAction') is not None:
            self.call_action = m.get('CallAction')

        if m.get('CallId') is not None:
            self.call_id = m.get('CallId')

        if m.get('CustSpaceId') is not None:
            self.cust_space_id = m.get('CustSpaceId')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('RecipientType') is not None:
            self.recipient_type = m.get('RecipientType')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('Session') is not None:
            temp_model = main_models.WhatsappCallRequestSession()
            self.session = temp_model.from_map(m.get('Session'))

        if m.get('UserNumber') is not None:
            self.user_number = m.get('UserNumber')

        return self

class WhatsappCallRequestSession(DaraModel):
    def __init__(
        self,
        sdp: str = None,
        sdp_type: str = None,
    ):
        # sdp
        self.sdp = sdp
        # The SDP type.
        self.sdp_type = sdp_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.sdp is not None:
            result['Sdp'] = self.sdp

        if self.sdp_type is not None:
            result['SdpType'] = self.sdp_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Sdp') is not None:
            self.sdp = m.get('Sdp')

        if m.get('SdpType') is not None:
            self.sdp_type = m.get('SdpType')

        return self

