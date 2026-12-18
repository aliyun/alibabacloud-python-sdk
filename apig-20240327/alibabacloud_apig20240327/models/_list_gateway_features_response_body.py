# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class ListGatewayFeaturesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListGatewayFeaturesResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The response status code. A value of Ok indicates that the request is successful.
        self.code = code
        # The response data, which contains the list of feature parameter configurations for the gateway.
        self.data = data
        # The response message, which describes the result of the request.
        self.message = message
        # The request ID, which is used to track the API call.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.ListGatewayFeaturesResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListGatewayFeaturesResponseBodyData(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListGatewayFeaturesResponseBodyDataItems] = None,
    ):
        # The list of feature parameter configurations for the gateway.
        self.items = items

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
        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListGatewayFeaturesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        return self

class ListGatewayFeaturesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        constraints: main_models.ListGatewayFeaturesResponseBodyDataItemsConstraints = None,
        definition: main_models.ListGatewayFeaturesResponseBodyDataItemsDefinition = None,
        value: str = None,
        value_state: str = None,
    ):
        # The runtime constraints calculated based on the current gateway deployment mode. This field is returned only for specific features.
        self.constraints = constraints
        # The definition of the feature parameter, including the name, type, and value constraints.
        self.definition = definition
        # The current configuration value of the parameter.
        self.value = value
        # The current value state. This field is returned only for the client address preservation parameter of a managed Internet-facing NLB. A value of Determined indicates that the value is true or false. A value of Undetermined indicates that the value is undetermined and omitted, and the existing configuration is retained. This field is omitted for other parameters.
        self.value_state = value_state

    def validate(self):
        if self.constraints:
            self.constraints.validate()
        if self.definition:
            self.definition.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.constraints is not None:
            result['constraints'] = self.constraints.to_map()

        if self.definition is not None:
            result['definition'] = self.definition.to_map()

        if self.value is not None:
            result['value'] = self.value

        if self.value_state is not None:
            result['valueState'] = self.value_state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('constraints') is not None:
            temp_model = main_models.ListGatewayFeaturesResponseBodyDataItemsConstraints()
            self.constraints = temp_model.from_map(m.get('constraints'))

        if m.get('definition') is not None:
            temp_model = main_models.ListGatewayFeaturesResponseBodyDataItemsDefinition()
            self.definition = temp_model.from_map(m.get('definition'))

        if m.get('value') is not None:
            self.value = m.get('value')

        if m.get('valueState') is not None:
            self.value_state = m.get('valueState')

        return self

class ListGatewayFeaturesResponseBodyDataItemsDefinition(DaraModel):
    def __init__(
        self,
        default_value: str = None,
        description: str = None,
        display_name: str = None,
        group: str = None,
        input_type: str = None,
        max_length: int = None,
        max_value: str = None,
        min_length: int = None,
        min_value: str = None,
        name: str = None,
        read_only: bool = None,
        regex: str = None,
        value_options: List[main_models.ListGatewayFeaturesResponseBodyDataItemsDefinitionValueOptions] = None,
        value_type: str = None,
        value_unit: str = None,
    ):
        # The default value of the parameter.
        self.default_value = default_value
        # The functional description of the parameter.
        self.description = description
        # The display name of the parameter, such as EnableGzip.
        self.display_name = display_name
        # The parameter group. Valid values:
        # - Telemetry: Observability parameters.
        # - Engine: Engine parameters.
        self.group = group
        # The input type of the parameter. Valid values:
        # - Trigger: Switch.
        # - Input: Text input.
        # - SingleSelect: Single selection.
        # - MultiSelect: Multiple selection.
        self.input_type = input_type
        # The maximum length supported for the parameter value. This field is valid only when the value type is string.
        self.max_length = max_length
        # The maximum value supported for the parameter. This field is valid only when the value type is int32, int64, or float.
        self.max_value = max_value
        # The minimum length supported for the parameter value. This field is valid only when the value type is string.
        self.min_length = min_length
        # The minimum value supported for the parameter. This field is valid only when the value type is int32, int64, or float.
        self.min_value = min_value
        # The name of the parameter, such as enable-gzip.
        self.name = name
        # Specifies whether the parameter is read-only.
        self.read_only = read_only
        # The regular expression that the parameter value must match. This field is valid only when the value type is string.
        self.regex = regex
        # The list of supported options for the parameter value.
        self.value_options = value_options
        # The supported types of the parameter value. Valid values:
        # - bool: Boolean.
        # - string: String.
        # - int32: 32-bit integer.
        # - int64: 64-bit integer.
        # - json: JSON format.
        # - array: JSON array format.
        # - float: Floating-point number.
        self.value_type = value_type
        # The unit of the parameter value, such as byte.
        self.value_unit = value_unit

    def validate(self):
        if self.value_options:
            for v1 in self.value_options:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_value is not None:
            result['defaultValue'] = self.default_value

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.group is not None:
            result['group'] = self.group

        if self.input_type is not None:
            result['inputType'] = self.input_type

        if self.max_length is not None:
            result['maxLength'] = self.max_length

        if self.max_value is not None:
            result['maxValue'] = self.max_value

        if self.min_length is not None:
            result['minLength'] = self.min_length

        if self.min_value is not None:
            result['minValue'] = self.min_value

        if self.name is not None:
            result['name'] = self.name

        if self.read_only is not None:
            result['readOnly'] = self.read_only

        if self.regex is not None:
            result['regex'] = self.regex

        result['valueOptions'] = []
        if self.value_options is not None:
            for k1 in self.value_options:
                result['valueOptions'].append(k1.to_map() if k1 else None)

        if self.value_type is not None:
            result['valueType'] = self.value_type

        if self.value_unit is not None:
            result['valueUnit'] = self.value_unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('defaultValue') is not None:
            self.default_value = m.get('defaultValue')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('group') is not None:
            self.group = m.get('group')

        if m.get('inputType') is not None:
            self.input_type = m.get('inputType')

        if m.get('maxLength') is not None:
            self.max_length = m.get('maxLength')

        if m.get('maxValue') is not None:
            self.max_value = m.get('maxValue')

        if m.get('minLength') is not None:
            self.min_length = m.get('minLength')

        if m.get('minValue') is not None:
            self.min_value = m.get('minValue')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('readOnly') is not None:
            self.read_only = m.get('readOnly')

        if m.get('regex') is not None:
            self.regex = m.get('regex')

        self.value_options = []
        if m.get('valueOptions') is not None:
            for k1 in m.get('valueOptions'):
                temp_model = main_models.ListGatewayFeaturesResponseBodyDataItemsDefinitionValueOptions()
                self.value_options.append(temp_model.from_map(k1))

        if m.get('valueType') is not None:
            self.value_type = m.get('valueType')

        if m.get('valueUnit') is not None:
            self.value_unit = m.get('valueUnit')

        return self

class ListGatewayFeaturesResponseBodyDataItemsDefinitionValueOptions(DaraModel):
    def __init__(
        self,
        key: str = None,
        label: str = None,
    ):
        # The value passed for the option, which is the actual submitted value.
        self.key = key
        # The display name of the option.
        self.label = label

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.label is not None:
            result['label'] = self.label

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('label') is not None:
            self.label = m.get('label')

        return self

class ListGatewayFeaturesResponseBodyDataItemsConstraints(DaraModel):
    def __init__(
        self,
        body_max_size_limit: int = None,
    ):
        # The maximum size limit for a single body collection, in bytes. This field is returned based on the managed mode of the gateway deployment cluster and is returned only for log-request-response.
        self.body_max_size_limit = body_max_size_limit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body_max_size_limit is not None:
            result['bodyMaxSizeLimit'] = self.body_max_size_limit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bodyMaxSizeLimit') is not None:
            self.body_max_size_limit = m.get('bodyMaxSizeLimit')

        return self

