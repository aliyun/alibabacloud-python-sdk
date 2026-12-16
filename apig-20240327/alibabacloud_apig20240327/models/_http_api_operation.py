# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class HttpApiOperation(DaraModel):
    def __init__(
        self,
        auth_config: main_models.AuthConfig = None,
        deploy_configs: List[main_models.HttpApiDeployConfig] = None,
        description: str = None,
        enable_auth: bool = None,
        method: str = None,
        mock: main_models.HttpApiMockContract = None,
        name: str = None,
        path: str = None,
        request: main_models.HttpApiRequestContract = None,
        response: main_models.HttpApiResponseContract = None,
        system_parameters: main_models.HttpApiSystemParameters = None,
    ):
        # The authentication configuration.
        self.auth_config = auth_config
        # The deployment configurations.
        self.deploy_configs = deploy_configs
        # The API description.
        self.description = description
        # Specifies whether authentication is enabled.
        self.enable_auth = enable_auth
        # The method.
        # 
        # This parameter is required.
        self.method = method
        # The API mock configuration. This configuration takes effect only when the API publishing scenario is Mock.
        self.mock = mock
        # The API name.
        # 
        # This parameter is required.
        self.name = name
        # The API path.
        # 
        # This parameter is required.
        self.path = path
        # The request parameter definition.
        self.request = request
        # The response parameter definition.
        self.response = response
        # The system parameter configuration. This is supported only for operations of standard REST APIs. If you omit this parameter or set it to null during creation, no configuration is applied. If you omit this parameter or set it to null during an update, the original configuration is retained. To clear the configuration, explicitly pass an object without mappings, such as {}. Saving only modifies the draft, and the changes take effect after publishing.
        self.system_parameters = system_parameters

    def validate(self):
        if self.auth_config:
            self.auth_config.validate()
        if self.deploy_configs:
            for v1 in self.deploy_configs:
                 if v1:
                    v1.validate()
        if self.mock:
            self.mock.validate()
        if self.request:
            self.request.validate()
        if self.response:
            self.response.validate()
        if self.system_parameters:
            self.system_parameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_config is not None:
            result['authConfig'] = self.auth_config.to_map()

        result['deployConfigs'] = []
        if self.deploy_configs is not None:
            for k1 in self.deploy_configs:
                result['deployConfigs'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['description'] = self.description

        if self.enable_auth is not None:
            result['enableAuth'] = self.enable_auth

        if self.method is not None:
            result['method'] = self.method

        if self.mock is not None:
            result['mock'] = self.mock.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.path is not None:
            result['path'] = self.path

        if self.request is not None:
            result['request'] = self.request.to_map()

        if self.response is not None:
            result['response'] = self.response.to_map()

        if self.system_parameters is not None:
            result['systemParameters'] = self.system_parameters.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('authConfig') is not None:
            temp_model = main_models.AuthConfig()
            self.auth_config = temp_model.from_map(m.get('authConfig'))

        self.deploy_configs = []
        if m.get('deployConfigs') is not None:
            for k1 in m.get('deployConfigs'):
                temp_model = main_models.HttpApiDeployConfig()
                self.deploy_configs.append(temp_model.from_map(k1))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('enableAuth') is not None:
            self.enable_auth = m.get('enableAuth')

        if m.get('method') is not None:
            self.method = m.get('method')

        if m.get('mock') is not None:
            temp_model = main_models.HttpApiMockContract()
            self.mock = temp_model.from_map(m.get('mock'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('request') is not None:
            temp_model = main_models.HttpApiRequestContract()
            self.request = temp_model.from_map(m.get('request'))

        if m.get('response') is not None:
            temp_model = main_models.HttpApiResponseContract()
            self.response = temp_model.from_map(m.get('response'))

        if m.get('systemParameters') is not None:
            temp_model = main_models.HttpApiSystemParameters()
            self.system_parameters = temp_model.from_map(m.get('systemParameters'))

        return self

