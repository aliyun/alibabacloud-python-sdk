# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class CreateFileDetectCustomRuleRequest(DaraModel):
    def __init__(
        self,
        asset_selection_flag: str = None,
        bucket_list: List[str] = None,
        description: str = None,
        event_name: str = None,
        remark: str = None,
        risk_level: str = None,
        rule_content: List[main_models.CreateFileDetectCustomRuleRequestRuleContent] = None,
        source: str = None,
        status: int = None,
    ):
        self.asset_selection_flag = asset_selection_flag
        self.bucket_list = bucket_list
        self.description = description
        self.event_name = event_name
        self.remark = remark
        self.risk_level = risk_level
        self.rule_content = rule_content
        self.source = source
        self.status = status

    def validate(self):
        if self.rule_content:
            for v1 in self.rule_content:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_selection_flag is not None:
            result['AssetSelectionFlag'] = self.asset_selection_flag

        if self.bucket_list is not None:
            result['BucketList'] = self.bucket_list

        if self.description is not None:
            result['Description'] = self.description

        if self.event_name is not None:
            result['EventName'] = self.event_name

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        result['RuleContent'] = []
        if self.rule_content is not None:
            for k1 in self.rule_content:
                result['RuleContent'].append(k1.to_map() if k1 else None)

        if self.source is not None:
            result['Source'] = self.source

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetSelectionFlag') is not None:
            self.asset_selection_flag = m.get('AssetSelectionFlag')

        if m.get('BucketList') is not None:
            self.bucket_list = m.get('BucketList')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EventName') is not None:
            self.event_name = m.get('EventName')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        self.rule_content = []
        if m.get('RuleContent') is not None:
            for k1 in m.get('RuleContent'):
                temp_model = main_models.CreateFileDetectCustomRuleRequestRuleContent()
                self.rule_content.append(temp_model.from_map(k1))

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class CreateFileDetectCustomRuleRequestRuleContent(DaraModel):
    def __init__(
        self,
        item_type: str = None,
        item_value: str = None,
        operator: str = None,
    ):
        self.item_type = item_type
        self.item_value = item_value
        self.operator = operator

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.item_type is not None:
            result['ItemType'] = self.item_type

        if self.item_value is not None:
            result['ItemValue'] = self.item_value

        if self.operator is not None:
            result['Operator'] = self.operator

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ItemType') is not None:
            self.item_type = m.get('ItemType')

        if m.get('ItemValue') is not None:
            self.item_value = m.get('ItemValue')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        return self

