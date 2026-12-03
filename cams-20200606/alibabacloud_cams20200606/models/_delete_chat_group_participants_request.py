# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cams20200606 import models as main_models
from darabonba.model import DaraModel

class DeleteChatGroupParticipantsRequest(DaraModel):
    def __init__(
        self,
        business_number: str = None,
        channel_type: str = None,
        cust_space_id: str = None,
        group_id: str = None,
        list: List[main_models.DeleteChatGroupParticipantsRequestList] = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The business number. You can call the [ListChatGroup](https://api.aliyun.com/document/cams/2020-06-06/ListChatGroup) operation to view the business number.
        # 
        # This parameter is required.
        self.business_number = business_number
        # The channel type. Valid values:
        # 
        # - **WHATSAPP**
        # 
        # > Currently, only WhatsApp channel messages are supported.
        self.channel_type = channel_type
        # The space ID or instance ID of the ISV sub-customer. This is the channel ID. You can view it on the [Channels Management](https://chatapp.console.aliyun.com/ChannelsManagement) page.
        # 
        # This parameter is required.
        self.cust_space_id = cust_space_id
        # The group ID. You can call the [ListChatGroup](https://api.aliyun.com/document/cams/2020-06-06/ListChatGroup) operation to obtain the group ID.
        # 
        # This parameter is required.
        self.group_id = group_id
        # The list of group members.
        self.list = list
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        if self.list:
            for v1 in self.list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_number is not None:
            result['BusinessNumber'] = self.business_number

        if self.channel_type is not None:
            result['ChannelType'] = self.channel_type

        if self.cust_space_id is not None:
            result['CustSpaceId'] = self.cust_space_id

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        result['List'] = []
        if self.list is not None:
            for k1 in self.list:
                result['List'].append(k1.to_map() if k1 else None)

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessNumber') is not None:
            self.business_number = m.get('BusinessNumber')

        if m.get('ChannelType') is not None:
            self.channel_type = m.get('ChannelType')

        if m.get('CustSpaceId') is not None:
            self.cust_space_id = m.get('CustSpaceId')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        self.list = []
        if m.get('List') is not None:
            for k1 in m.get('List'):
                temp_model = main_models.DeleteChatGroupParticipantsRequestList()
                self.list.append(temp_model.from_map(k1))

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

class DeleteChatGroupParticipantsRequestList(DaraModel):
    def __init__(
        self,
        participant_number: str = None,
    ):
        # The group member. You can call the [ListChatGroupParticipants](https://api.aliyun.com/document/cams/2020-06-06/ListChatGroupParticipants) operation to obtain the group members.
        self.participant_number = participant_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.participant_number is not None:
            result['ParticipantNumber'] = self.participant_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ParticipantNumber') is not None:
            self.participant_number = m.get('ParticipantNumber')

        return self

