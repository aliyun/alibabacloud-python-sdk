# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class DescribeSearchConditionResponseBody(DaraModel):
    def __init__(
        self,
        condition_list: List[main_models.DescribeSearchConditionResponseBodyConditionList] = None,
        request_id: str = None,
    ):
        # The list of filter conditions.
        self.condition_list = condition_list
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.condition_list:
            for v1 in self.condition_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ConditionList'] = []
        if self.condition_list is not None:
            for k1 in self.condition_list:
                result['ConditionList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.condition_list = []
        if m.get('ConditionList') is not None:
            for k1 in m.get('ConditionList'):
                temp_model = main_models.DescribeSearchConditionResponseBodyConditionList()
                self.condition_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeSearchConditionResponseBodyConditionList(DaraModel):
    def __init__(
        self,
        condition_type: str = None,
        filter_conditions: str = None,
        name: str = None,
        name_key: str = None,
    ):
        # The type of the filter condition. Valid values:
        # 
        # - **system**: the default filter condition provided by the system.
        # - **user**: the custom filter condition.
        self.condition_type = condition_type
        # The filter conditions. The value is in JSON format and contains the following fields:
        # 
        # - **filterParams**: the filter parameters. The value is in JSON format and contains the following fields:
        #     - **labelKey**: the key to be rendered.
        # 
        #     - **label**: the display name.
        #     - **value**: the value of the filter condition. The value is in JSON format and contains the following fields:
        #         -  **name**: the filter item.
        #         -  **value**: the value of the filter item.
        # - **LogicalExp**: the logical relationship between conditions. Valid values:
        #     - **AND**: the filter conditions are connected by the **AND** operator.
        #     - **OR**: the filter conditions are connected by the **OR** operator.
        # > When **ConditionType** is set to **system**, **labelKey** exists and is used only for internationalization rendering.
        self.filter_conditions = filter_conditions
        # The name of the filter condition.
        self.name = name
        # The key of the filter condition name.
        self.name_key = name_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition_type is not None:
            result['ConditionType'] = self.condition_type

        if self.filter_conditions is not None:
            result['FilterConditions'] = self.filter_conditions

        if self.name is not None:
            result['Name'] = self.name

        if self.name_key is not None:
            result['NameKey'] = self.name_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConditionType') is not None:
            self.condition_type = m.get('ConditionType')

        if m.get('FilterConditions') is not None:
            self.filter_conditions = m.get('FilterConditions')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NameKey') is not None:
            self.name_key = m.get('NameKey')

        return self

