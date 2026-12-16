# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class HttpApiOperationInfo(DaraModel):
    def __init__(
        self,
        auth_config: main_models.AuthConfig = None,
        create_timestamp: int = None,
        deploy_configs: List[main_models.HttpApiDeployConfig] = None,
        description: str = None,
        enable_auth: bool = None,
        method: str = None,
        mock: main_models.HttpApiMockContract = None,
        name: str = None,
        operation_id: str = None,
        path: str = None,
        request: main_models.HttpApiRequestContract = None,
        response: main_models.HttpApiResponseContract = None,
        status: str = None,
        system_parameters: main_models.HttpApiSystemParameters = None,
    ):
        # The permission authentication configuration.
        self.auth_config = auth_config
        # The creation timestamp.
        self.create_timestamp = create_timestamp
        # The API operation backend service deployment information.
        self.deploy_configs = deploy_configs
        # The description.
        self.description = description
        # Specifies whether authentication is enabled.
        self.enable_auth = enable_auth
        # The API operation method.
        self.method = method
        # The API operation mock parameter settings.
        self.mock = mock
        # The API operation name.
        self.name = name
        # The API operation ID.
        self.operation_id = operation_id
        # The API operation path.
        self.path = path
        # The API operation request parameter definition.
        self.request = request
        # The API operation response parameter definition.
        self.response = response
        # The publish status of the API operation on the gateway.
        self.status = status
        # Maps the system parameters of the current API operation to backend request headers or query parameters. Each source can be configured only once across the two locations.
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

        if self.create_timestamp is not None:
            result['createTimestamp'] = self.create_timestamp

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

        if self.operation_id is not None:
            result['operationId'] = self.operation_id

        if self.path is not None:
            result['path'] = self.path

        if self.request is not None:
            result['request'] = self.request.to_map()

        if self.response is not None:
            result['response'] = self.response.to_map()

        if self.status is not None:
            result['status'] = self.status

        if self.system_parameters is not None:
            result['systemParameters'] = self.system_parameters.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('authConfig') is not None:
            temp_model = main_models.AuthConfig()
            self.auth_config = temp_model.from_map(m.get('authConfig'))

        if m.get('createTimestamp') is not None:
            self.create_timestamp = m.get('createTimestamp')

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

        if m.get('operationId') is not None:
            self.operation_id = m.get('operationId')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('request') is not None:
            temp_model = main_models.HttpApiRequestContract()
            self.request = temp_model.from_map(m.get('request'))

        if m.get('response') is not None:
            temp_model = main_models.HttpApiResponseContract()
            self.response = temp_model.from_map(m.get('response'))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('systemParameters') is not None:
            temp_model = main_models.HttpApiSystemParameters()
            self.system_parameters = temp_model.from_map(m.get('systemParameters'))

        return self

