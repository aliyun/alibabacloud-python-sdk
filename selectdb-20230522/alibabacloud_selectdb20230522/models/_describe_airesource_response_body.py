# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_selectdb20230522 import models as main_models
from darabonba.model import DaraModel

class DescribeAIResourceResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.DescribeAIResourceResponseBodyData = None,
        request_id: str = None,
    ):
        # The response data.
        self.data = data
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.DescribeAIResourceResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeAIResourceResponseBodyData(DaraModel):
    def __init__(
        self,
        enable_airesource: bool = None,
        items: List[main_models.DescribeAIResourceResponseBodyDataItems] = None,
        total_count: int = None,
    ):
        # Indicates whether the built-in AI resource is enabled.
        self.enable_airesource = enable_airesource
        # The list of resources.
        self.items = items
        # The total number of records.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_airesource is not None:
            result['EnableAIResource'] = self.enable_airesource

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableAIResource') is not None:
            self.enable_airesource = m.get('EnableAIResource')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.DescribeAIResourceResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeAIResourceResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        is_default: bool = None,
        models: List[str] = None,
        name: str = None,
        properties: Dict[str, Any] = None,
    ):
        # Indicates whether the resource is the built-in default resource.
        self.is_default = is_default
        # The list of model names.
        self.models = models
        # The name of the AI resource.
        self.name = name
        # The properties of the AI resource, which include multiple key-value pairs.
        self.properties = properties

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.is_default is not None:
            result['IsDefault'] = self.is_default

        if self.models is not None:
            result['Models'] = self.models

        if self.name is not None:
            result['Name'] = self.name

        if self.properties is not None:
            result['Properties'] = self.properties

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IsDefault') is not None:
            self.is_default = m.get('IsDefault')

        if m.get('Models') is not None:
            self.models = m.get('Models')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Properties') is not None:
            self.properties = m.get('Properties')

        return self

