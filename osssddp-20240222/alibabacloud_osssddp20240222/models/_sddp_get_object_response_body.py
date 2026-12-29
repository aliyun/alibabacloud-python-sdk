# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpGetObjectResponseBody(DaraModel):
    def __init__(
        self,
        oss_object_detail: main_models.SddpGetObjectResponseBodyOssObjectDetail = None,
        request_id: str = None,
    ):
        # The details of rule hits for the current object.
        self.oss_object_detail = oss_object_detail
        # The unique identifier of the request. You can use this ID to query call records.
        self.request_id = request_id

    def validate(self):
        if self.oss_object_detail:
            self.oss_object_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.oss_object_detail is not None:
            result['OssObjectDetail'] = self.oss_object_detail.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OssObjectDetail') is not None:
            temp_model = main_models.SddpGetObjectResponseBodyOssObjectDetail()
            self.oss_object_detail = temp_model.from_map(m.get('OssObjectDetail'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class SddpGetObjectResponseBodyOssObjectDetail(DaraModel):
    def __init__(
        self,
        rule_list: List[main_models.SddpGetObjectResponseBodyOssObjectDetailRuleList] = None,
    ):
        # The hit details sorted by rule ID. An empty list is returned if no rules are hit for the object.
        self.rule_list = rule_list

    def validate(self):
        if self.rule_list:
            for v1 in self.rule_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['RuleList'] = []
        if self.rule_list is not None:
            for k1 in self.rule_list:
                result['RuleList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.rule_list = []
        if m.get('RuleList') is not None:
            for k1 in m.get('RuleList'):
                temp_model = main_models.SddpGetObjectResponseBodyOssObjectDetailRuleList()
                self.rule_list.append(temp_model.from_map(k1))

        return self

class SddpGetObjectResponseBodyOssObjectDetailRuleList(DaraModel):
    def __init__(
        self,
        category_name: str = None,
        count: int = None,
        model_tags: List[main_models.SddpGetObjectResponseBodyOssObjectDetailRuleListModelTags] = None,
        risk_level_id: int = None,
        rule_name: str = None,
        sample_list: List[str] = None,
        sample_list_string: str = None,
    ):
        # The categorization name of the rule hits.
        self.category_name = category_name
        # The number of times the rule is hit.
        self.count = count
        # The list of tags associated with the hit model.
        self.model_tags = model_tags
        # The risk level of the rule hits. The risk level ID. An ID of `1` corresponds to `S0`, and IDs `2` to `11` correspond to `S1` to `S10` in sequence. A larger number indicates a higher risk level.
        self.risk_level_id = risk_level_id
        # The name of the hit recognition rule.
        self.rule_name = rule_name
        # The list of hit samples returned for the rule.
        self.sample_list = sample_list
        # The original JSON array string of the hit samples. After parsing, it becomes a string array where each string represents a sample. For example, the following array contains one email sample. You can directly use the parsed SampleList field.
        # 
        # ```json
        # [
        #   "name@example.com"
        # ]
        # ```
        self.sample_list_string = sample_list_string

    def validate(self):
        if self.model_tags:
            for v1 in self.model_tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_name is not None:
            result['CategoryName'] = self.category_name

        if self.count is not None:
            result['Count'] = self.count

        result['ModelTags'] = []
        if self.model_tags is not None:
            for k1 in self.model_tags:
                result['ModelTags'].append(k1.to_map() if k1 else None)

        if self.risk_level_id is not None:
            result['RiskLevelId'] = self.risk_level_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.sample_list is not None:
            result['SampleList'] = self.sample_list

        if self.sample_list_string is not None:
            result['SampleListString'] = self.sample_list_string

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryName') is not None:
            self.category_name = m.get('CategoryName')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        self.model_tags = []
        if m.get('ModelTags') is not None:
            for k1 in m.get('ModelTags'):
                temp_model = main_models.SddpGetObjectResponseBodyOssObjectDetailRuleListModelTags()
                self.model_tags.append(temp_model.from_map(k1))

        if m.get('RiskLevelId') is not None:
            self.risk_level_id = m.get('RiskLevelId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('SampleList') is not None:
            self.sample_list = m.get('SampleList')

        if m.get('SampleListString') is not None:
            self.sample_list_string = m.get('SampleListString')

        return self

class SddpGetObjectResponseBodyOssObjectDetailRuleListModelTags(DaraModel):
    def __init__(
        self,
        id: int = None,
        name: str = None,
    ):
        # The ID of the model tag.
        self.id = id
        # The name of the model tag. This field is available only when the name is included in the response.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

