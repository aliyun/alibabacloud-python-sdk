# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateOrUpdateDingTalkRequest(DaraModel):
    def __init__(
        self,
        config_list: str = None,
        ding_talk_lang: str = None,
        group_id_list: str = None,
        id: int = None,
        interval_time: int = None,
        resource_directory_account_id: int = None,
        rule_action_name: str = None,
        send_url: str = None,
    ):
        # The notification scope. The value is a JSON array that contains the following keys:
        # - **type**: the type of the notification scope. Valid values:
        # - **configItemList**: the list of check item notification configurations. The value is a JSON array that contains the following keys:
        #     - **key**: the key of the check item notification configuration.
        #     - **valueList**: the values of the check item notification configuration. The value is a JSON array.
        # 
        # > For more information about the valid values, refer to the supplementary parameter descriptions.
        self.config_list = config_list
        # The language of the notification.
        # - **zh**: Chinese
        # - **en**: English
        self.ding_talk_lang = ding_talk_lang
        # The IDs of the asset groups for threat detection notifications. The value is a JSON array.
        # 
        # > The value is a JSON array. You can call the [DescribeGroupStruct](~~DescribeGroupStruct~~) operation to query the IDs of the asset groups.
        self.group_id_list = group_id_list
        # Specifies the ID of the notification chatbot to modify.
        # > You can call the [DescribeDingTalk](~~DescribeDingTalk~~) operation to query the value of this parameter.
        self.id = id
        # The notification frequency, in seconds.
        # > A value of **0** indicates that the notification frequency is not limited.
        self.interval_time = interval_time
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The name of the chatbot.
        # 
        # > The DingTalk notification name must be 2 to 64 characters in length.
        # 
        # This parameter is required.
        self.rule_action_name = rule_action_name
        # The webhook URL.
        # 
        # This parameter is required.
        self.send_url = send_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config_list is not None:
            result['ConfigList'] = self.config_list

        if self.ding_talk_lang is not None:
            result['DingTalkLang'] = self.ding_talk_lang

        if self.group_id_list is not None:
            result['GroupIdList'] = self.group_id_list

        if self.id is not None:
            result['Id'] = self.id

        if self.interval_time is not None:
            result['IntervalTime'] = self.interval_time

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_action_name is not None:
            result['RuleActionName'] = self.rule_action_name

        if self.send_url is not None:
            result['SendUrl'] = self.send_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConfigList') is not None:
            self.config_list = m.get('ConfigList')

        if m.get('DingTalkLang') is not None:
            self.ding_talk_lang = m.get('DingTalkLang')

        if m.get('GroupIdList') is not None:
            self.group_id_list = m.get('GroupIdList')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IntervalTime') is not None:
            self.interval_time = m.get('IntervalTime')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleActionName') is not None:
            self.rule_action_name = m.get('RuleActionName')

        if m.get('SendUrl') is not None:
            self.send_url = m.get('SendUrl')

        return self

