# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpGetTemplateResponseBody(DaraModel):
    def __init__(
        self,
        category_list: List[main_models.SddpGetTemplateResponseBodyCategoryList] = None,
        request_id: str = None,
    ):
        # The list of categories and recognition models of the built-in template. Each record is categorized by CategoryType.
        self.category_list = category_list
        # The unique identifier of the request. You can use this ID to query call records.
        self.request_id = request_id

    def validate(self):
        if self.category_list:
            for v1 in self.category_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CategoryList'] = []
        if self.category_list is not None:
            for k1 in self.category_list:
                result['CategoryList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.category_list = []
        if m.get('CategoryList') is not None:
            for k1 in m.get('CategoryList'):
                temp_model = main_models.SddpGetTemplateResponseBodyCategoryList()
                self.category_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class SddpGetTemplateResponseBodyCategoryList(DaraModel):
    def __init__(
        self,
        category_type: int = None,
        confidence: str = None,
        description: str = None,
        gmt_modified: int = None,
        id: int = None,
        identification_rule_names: str = None,
        llm_status: int = None,
        name: str = None,
        parent_category_id: int = None,
        risk_level_id: int = None,
        status: int = None,
    ):
        # The record type in the template tree. `0` indicates a category node used to organize models. `1` indicates a model that performs recognition. Only model IDs can be passed to SddpUpdateTemplateRuleStatus.
        self.category_type = category_type
        # The hit threshold configuration of the model, returned as a JSON object string. OSS object recognition primarily reads the unstructuredAsset field.
        # 
        # | Key | JSON type | Description |
        # | --- | --- | --- |
        # | `unstructuredAsset` | integer | The minimum number of hits for unstructured assets. For example, if the value is 3, the threshold is 3 hits. |
        # | `structuredAsset` | number | The hit ratio for structured assets that may be provided in a shared model, ranging from 0 to 1. For example, 0.01 indicates 1%. |
        # 
        # ```json
        # {
        #   "unstructuredAsset": 3,
        #   "structuredAsset": 0.01
        # }
        # ```
        self.confidence = confidence
        # The description of the category or recognition model.
        self.description = description
        # The last modification time of the category or model record, as a UNIX timestamp in milliseconds.
        self.gmt_modified = gmt_modified
        # The ID of the category or recognition model.
        self.id = id
        # The names of the built-in rules associated with the recognition model.
        self.identification_rule_names = identification_rule_names
        # The AI recognition switch. A value of `1` indicates that AI recognition is enabled for the model. A value of `0` indicates that AI recognition is disabled. The model switch is managed separately by the Status parameter.
        self.llm_status = llm_status
        # The name of the category or recognition model.
        self.name = name
        # The ID of the parent category.
        self.parent_category_id = parent_category_id
        # The risk level ID. ID `1` corresponds to `S0`, and IDs `2` to `11` correspond to `S1` through `S10` in sequence. A larger number indicates a higher risk level. This level represents the risk associated with a model hit.
        self.risk_level_id = risk_level_id
        # The model switch. A value of `1` indicates that the model is enabled for recognition. A value of `0` indicates that the model is disabled. You can use this parameter to adjust the data categories covered by the fixed OSS recognition template.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_type is not None:
            result['CategoryType'] = self.category_type

        if self.confidence is not None:
            result['Confidence'] = self.confidence

        if self.description is not None:
            result['Description'] = self.description

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.identification_rule_names is not None:
            result['IdentificationRuleNames'] = self.identification_rule_names

        if self.llm_status is not None:
            result['LlmStatus'] = self.llm_status

        if self.name is not None:
            result['Name'] = self.name

        if self.parent_category_id is not None:
            result['ParentCategoryId'] = self.parent_category_id

        if self.risk_level_id is not None:
            result['RiskLevelId'] = self.risk_level_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryType') is not None:
            self.category_type = m.get('CategoryType')

        if m.get('Confidence') is not None:
            self.confidence = m.get('Confidence')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IdentificationRuleNames') is not None:
            self.identification_rule_names = m.get('IdentificationRuleNames')

        if m.get('LlmStatus') is not None:
            self.llm_status = m.get('LlmStatus')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ParentCategoryId') is not None:
            self.parent_category_id = m.get('ParentCategoryId')

        if m.get('RiskLevelId') is not None:
            self.risk_level_id = m.get('RiskLevelId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

