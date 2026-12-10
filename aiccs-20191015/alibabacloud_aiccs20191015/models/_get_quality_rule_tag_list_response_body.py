# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aiccs20191015 import models as main_models
from darabonba.model import DaraModel

class GetQualityRuleTagListResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.GetQualityRuleTagListResponseBodyData] = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code. A value of 200 indicates that the request is successful.
        self.code = code
        # The list of rule tags.
        self.data = data
        # The description of the status code.
        self.message = message
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the API call was successful.
        self.success = success

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.GetQualityRuleTagListResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetQualityRuleTagListResponseBodyData(DaraModel):
    def __init__(
        self,
        rule_tag_id: int = None,
        rule_tag_name: str = None,
    ):
        # The ID of the rule tag.
        self.rule_tag_id = rule_tag_id
        # The name of the rule tag.
        self.rule_tag_name = rule_tag_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.rule_tag_id is not None:
            result['RuleTagId'] = self.rule_tag_id

        if self.rule_tag_name is not None:
            result['RuleTagName'] = self.rule_tag_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RuleTagId') is not None:
            self.rule_tag_id = m.get('RuleTagId')

        if m.get('RuleTagName') is not None:
            self.rule_tag_name = m.get('RuleTagName')

        return self

