# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class HandleObjectScanEventRequest(DaraModel):
    def __init__(
        self,
        batch_type: str = None,
        event_id: str = None,
        event_id_list: List[int] = None,
        lang: str = None,
        remark: str = None,
        resource_directory_account_id: int = None,
        rule_condition_list: List[main_models.HandleObjectScanEventRequestRuleConditionList] = None,
        status: int = None,
    ):
        # The batch processing type for similar alerts. Valid values:
        # 
        # - **sha256**: By file content.
        # - **eventName**: By alert name.
        self.batch_type = batch_type
        # The event ID. You must specify at least one of the EventId and EventIdList parameters to identify the target scan event to process.
        self.event_id = event_id
        # The list of event IDs. You must specify at least one of the EventId and EventIdList parameters to identify the target scan event to process.
        self.event_id_list = event_id_list
        # The language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The remark.
        self.remark = remark
        self.resource_directory_account_id = resource_directory_account_id
        # The list of whitelist rules. This parameter is valid only when the alert is whitelisted.
        self.rule_condition_list = rule_condition_list
        # The target status. Valid values:
        # 
        # - **0**: Unprocessed.
        # - **1**: Manually processed.
        # - **2**: Whitelisted.
        # - **3**: Ignored.
        # - **4**: Access denied.
        self.status = status

    def validate(self):
        if self.rule_condition_list:
            for v1 in self.rule_condition_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.batch_type is not None:
            result['BatchType'] = self.batch_type

        if self.event_id is not None:
            result['EventId'] = self.event_id

        if self.event_id_list is not None:
            result['EventIdList'] = self.event_id_list

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        result['RuleConditionList'] = []
        if self.rule_condition_list is not None:
            for k1 in self.rule_condition_list:
                result['RuleConditionList'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BatchType') is not None:
            self.batch_type = m.get('BatchType')

        if m.get('EventId') is not None:
            self.event_id = m.get('EventId')

        if m.get('EventIdList') is not None:
            self.event_id_list = m.get('EventIdList')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        self.rule_condition_list = []
        if m.get('RuleConditionList') is not None:
            for k1 in m.get('RuleConditionList'):
                temp_model = main_models.HandleObjectScanEventRequestRuleConditionList()
                self.rule_condition_list.append(temp_model.from_map(k1))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class HandleObjectScanEventRequestRuleConditionList(DaraModel):
    def __init__(
        self,
        key: str = None,
        operate: str = None,
        value: str = None,
    ):
        # The whitelist field. Valid values:
        # 
        # - **ossKey**: File path.
        # - **bucketName**: Bucket name.
        # - **md5**: File MD5.
        # - **sha256**: File SHA-256.
        self.key = key
        # The operator. Valid values:
        # 
        # - **contains**: Contains.
        # - **not_contains**: Does not contain.
        # - **str_equal**: Equals.
        # - **str_not_equal**: Does not equal.
        # - **regex**: Regular expression.
        self.operate = operate
        # The value to match.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.operate is not None:
            result['Operate'] = self.operate

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Operate') is not None:
            self.operate = m.get('Operate')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

