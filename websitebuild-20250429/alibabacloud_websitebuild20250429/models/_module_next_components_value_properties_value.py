# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class ModuleNextComponentsValuePropertiesValue(DaraModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
        value: str = None,
        values: List[main_models.ModuleNextComponentsValuePropertiesValueValues] = None,
    ):
        # The property code (internal system identifier).
        self.code = code
        # The display name of the property (user-visible name).
        self.name = name
        # The property value code (internal system value).
        self.value = value
        # The list of module property values.
        self.values = values

    def validate(self):
        if self.values:
            for v1 in self.values:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.name is not None:
            result['Name'] = self.name

        if self.value is not None:
            result['Value'] = self.value

        result['Values'] = []
        if self.values is not None:
            for k1 in self.values:
                result['Values'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        self.values = []
        if m.get('Values') is not None:
            for k1 in m.get('Values'):
                temp_model = main_models.ModuleNextComponentsValuePropertiesValueValues()
                self.values.append(temp_model.from_map(k1))

        return self

class ModuleNextComponentsValuePropertiesValueValues(DaraModel):
    def __init__(
        self,
        code: str = None,
        value: str = None,
        name: str = None,
    ):
        # The property code (internal system identifier).
        self.code = code
        # The property value code (internal system value).
        self.value = value
        # The display name of the property (user-visible name).
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.value is not None:
            result['Value'] = self.value

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

