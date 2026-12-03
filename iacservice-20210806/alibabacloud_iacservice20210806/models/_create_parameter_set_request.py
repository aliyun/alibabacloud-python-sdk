# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_iacservice20210806 import models as main_models
from darabonba.model import DaraModel

class CreateParameterSetRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        description: str = None,
        name: str = None,
        parameters: List[main_models.CreateParameterSetRequestParameters] = None,
    ):
        # The client token used to ensure request idempotence. Format: [0-9a-zA-Z-]{1,64}. We recommend that you use a UUID.
        # 
        # This parameter is required.
        self.client_token = client_token
        # The description of the parameter set. The description can be up to 1,024 characters in length.
        self.description = description
        # The name of the parameter set. The name can be up to 128 characters in length and can contain letters, digits, hyphens (-), and underscores (_). The name cannot start with aliyun, acs, alibaba, alicloud, or oos.
        # 
        # This parameter is required.
        self.name = name
        # The list of parameters.
        self.parameters = parameters

    def validate(self):
        if self.parameters:
            for v1 in self.parameters:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.description is not None:
            result['description'] = self.description

        if self.name is not None:
            result['name'] = self.name

        result['parameters'] = []
        if self.parameters is not None:
            for k1 in self.parameters:
                result['parameters'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('name') is not None:
            self.name = m.get('name')

        self.parameters = []
        if m.get('parameters') is not None:
            for k1 in m.get('parameters'):
                temp_model = main_models.CreateParameterSetRequestParameters()
                self.parameters.append(temp_model.from_map(k1))

        return self

class CreateParameterSetRequestParameters(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        secret: bool = None,
        status: str = None,
        type: str = None,
        value: str = None,
    ):
        # The description of the parameter.
        self.description = description
        # The name of the parameter.
        self.name = name
        # Specifies whether the parameter is confidential. Confidential parameters are hidden in API responses and the console, and are encrypted for storage.
        self.secret = secret
        # The status of the parameter. Valid values:
        # 
        # HAS_VALUE: A specific value is defined. This is the default value.
        # 
        # EXPLICIT_NULL: The value is explicitly set to null.
        self.status = status
        # The type of the parameter. Valid values: string, number, bool, map(string), and list(string).
        self.type = type
        # The value of the parameter. For nested lists or maps, submit the value as a JSON string.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.name is not None:
            result['name'] = self.name

        if self.secret is not None:
            result['secret'] = self.secret

        if self.status is not None:
            result['status'] = self.status

        if self.type is not None:
            result['type'] = self.type

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('secret') is not None:
            self.secret = m.get('secret')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

