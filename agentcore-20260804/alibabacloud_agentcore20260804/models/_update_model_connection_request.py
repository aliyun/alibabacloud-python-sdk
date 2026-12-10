# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateModelConnectionRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateModelConnectionRequestBody = None,
        client_token: str = None,
    ):
        # The request body.
        self.body = body
        # The client token used for idempotence. This parameter is not supported.
        self.client_token = client_token

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.UpdateModelConnectionRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class UpdateModelConnectionRequestBody(DaraModel):
    def __init__(
        self,
        api_keys: List[str] = None,
        description: str = None,
        endpoint: str = None,
        governance: main_models.UpdateModelConnectionRequestBodyGovernance = None,
        name: str = None,
        protocol: str = None,
        provider_type: str = None,
    ):
        # The list of API keys used to access the upstream model service. The list must contain at least one non-empty value. When submitted, the provided list completely replaces all existing keys. If omitted or set to null, the original key list is retained.
        self.api_keys = api_keys
        # The description of the model connection. The maximum length is 255 characters.
        self.description = description
        # The absolute HTTP or HTTPS URL of the upstream model service. The maximum length is 1,024 characters.
        self.endpoint = endpoint
        # The model governance configurations. Only the policies provided in this request are updated. Omitted policies remain unchanged. The enabled parameter of each policy controls whether the policy is enabled or disabled. When config is provided, it completely replaces the parameters of the policy.
        self.governance = governance
        # The name of the model connection. The length is 1 to 128 non-whitespace characters.
        self.name = name
        # The model invoke protocol. Currently, only OpenAI/v1 is supported. If the Settings are not provided during model creation for the connection, this default value is used.
        self.protocol = protocol
        # The model provider type. You can query predefined providers by calling [ListPredefinedModelProviders](https://api.aliyun.com/document/AgentCore/2026-08-04/ListPredefinedModelProviders). Custom, anthropic, and gemini are also supported.
        self.provider_type = provider_type

    def validate(self):
        if self.governance:
            self.governance.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_keys is not None:
            result['apiKeys'] = self.api_keys

        if self.description is not None:
            result['description'] = self.description

        if self.endpoint is not None:
            result['endpoint'] = self.endpoint

        if self.governance is not None:
            result['governance'] = self.governance.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.provider_type is not None:
            result['providerType'] = self.provider_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('apiKeys') is not None:
            self.api_keys = m.get('apiKeys')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')

        if m.get('governance') is not None:
            temp_model = main_models.UpdateModelConnectionRequestBodyGovernance()
            self.governance = temp_model.from_map(m.get('governance'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('providerType') is not None:
            self.provider_type = m.get('providerType')

        return self

class UpdateModelConnectionRequestBodyGovernance(DaraModel):
    def __init__(
        self,
        fallback: main_models.UpdateModelConnectionRequestBodyGovernanceFallback = None,
        retry: main_models.UpdateModelConnectionRequestBodyGovernanceRetry = None,
        timeout: main_models.UpdateModelConnectionRequestBodyGovernanceTimeout = None,
    ):
        # The fallback model configuration.
        self.fallback = fallback
        # The basic retry configuration.
        self.retry = retry
        # The request timeout configuration.
        self.timeout = timeout

    def validate(self):
        if self.fallback:
            self.fallback.validate()
        if self.retry:
            self.retry.validate()
        if self.timeout:
            self.timeout.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fallback is not None:
            result['fallback'] = self.fallback.to_map()

        if self.retry is not None:
            result['retry'] = self.retry.to_map()

        if self.timeout is not None:
            result['timeout'] = self.timeout.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fallback') is not None:
            temp_model = main_models.UpdateModelConnectionRequestBodyGovernanceFallback()
            self.fallback = temp_model.from_map(m.get('fallback'))

        if m.get('retry') is not None:
            temp_model = main_models.UpdateModelConnectionRequestBodyGovernanceRetry()
            self.retry = temp_model.from_map(m.get('retry'))

        if m.get('timeout') is not None:
            temp_model = main_models.UpdateModelConnectionRequestBodyGovernanceTimeout()
            self.timeout = temp_model.from_map(m.get('timeout'))

        return self

class UpdateModelConnectionRequestBodyGovernanceTimeout(DaraModel):
    def __init__(
        self,
        config: main_models.UpdateModelConnectionRequestBodyGovernanceTimeoutConfig = None,
        enabled: bool = None,
    ):
        # The request timeout parameters. When provided, the parameters completely replace the existing ones. Null values are not accepted.
        self.config = config
        # Specifies whether the timeout policy is enabled. If this parameter is missing, the original value is retained.
        self.enabled = enabled

    def validate(self):
        if self.config:
            self.config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['config'] = self.config.to_map()

        if self.enabled is not None:
            result['enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('config') is not None:
            temp_model = main_models.UpdateModelConnectionRequestBodyGovernanceTimeoutConfig()
            self.config = temp_model.from_map(m.get('config'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

class UpdateModelConnectionRequestBodyGovernanceTimeoutConfig(DaraModel):
    def __init__(
        self,
        seconds: int = None,
    ):
        # The timeout period in seconds. The value must be a non-negative integer. A value of 0 indicates no limit.
        self.seconds = seconds

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.seconds is not None:
            result['seconds'] = self.seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('seconds') is not None:
            self.seconds = m.get('seconds')

        return self

class UpdateModelConnectionRequestBodyGovernanceRetry(DaraModel):
    def __init__(
        self,
        config: main_models.UpdateModelConnectionRequestBodyGovernanceRetryConfig = None,
        enabled: bool = None,
    ):
        # The basic retry parameters. When provided, the parameters completely replace the existing ones. Null values are not accepted.
        self.config = config
        # Specifies whether the timeout policy is enabled. If this parameter is missing, the original value is retained.
        self.enabled = enabled

    def validate(self):
        if self.config:
            self.config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['config'] = self.config.to_map()

        if self.enabled is not None:
            result['enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('config') is not None:
            temp_model = main_models.UpdateModelConnectionRequestBodyGovernanceRetryConfig()
            self.config = temp_model.from_map(m.get('config'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

class UpdateModelConnectionRequestBodyGovernanceRetryConfig(DaraModel):
    def __init__(
        self,
        max_retries: int = None,
    ):
        # The maximum number of retries. Valid values: 1 to 10. This number does not include the initial call.
        self.max_retries = max_retries

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_retries is not None:
            result['maxRetries'] = self.max_retries

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxRetries') is not None:
            self.max_retries = m.get('maxRetries')

        return self

class UpdateModelConnectionRequestBodyGovernanceFallback(DaraModel):
    def __init__(
        self,
        config: main_models.UpdateModelConnectionRequestBodyGovernanceFallbackConfig = None,
        enabled: bool = None,
    ):
        # The fallback parameters. When provided, the parameters completely replace the existing ones. Null values are not accepted.
        self.config = config
        # Specifies whether the fallback policy is enabled. If disabled, the parameters are retained. If enabled and the target is empty, the fallback is not executed.
        self.enabled = enabled

    def validate(self):
        if self.config:
            self.config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['config'] = self.config.to_map()

        if self.enabled is not None:
            result['enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('config') is not None:
            temp_model = main_models.UpdateModelConnectionRequestBodyGovernanceFallbackConfig()
            self.config = temp_model.from_map(m.get('config'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

class UpdateModelConnectionRequestBodyGovernanceFallbackConfig(DaraModel):
    def __init__(
        self,
        target: main_models.UpdateModelConnectionRequestBodyGovernanceFallbackConfigTarget = None,
        trigger_scope: str = None,
    ):
        # The fallback target. A value of null clears the target but retains the switch status.
        self.target = target
        # The trigger scope. UPSTREAM_ONLY indicates upstream errors only. GATEWAY_AND_UPSTREAM indicates both gateway and upstream errors.
        self.trigger_scope = trigger_scope

    def validate(self):
        if self.target:
            self.target.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.target is not None:
            result['target'] = self.target.to_map()

        if self.trigger_scope is not None:
            result['triggerScope'] = self.trigger_scope

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('target') is not None:
            temp_model = main_models.UpdateModelConnectionRequestBodyGovernanceFallbackConfigTarget()
            self.target = temp_model.from_map(m.get('target'))

        if m.get('triggerScope') is not None:
            self.trigger_scope = m.get('triggerScope')

        return self

class UpdateModelConnectionRequestBodyGovernanceFallbackConfigTarget(DaraModel):
    def __init__(
        self,
        connection_id: str = None,
        model_id: str = None,
    ):
        # The ID of the fallback connection in the same workspace.
        self.connection_id = connection_id
        # The model ID in the fallback connection.
        self.model_id = model_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connection_id is not None:
            result['connectionId'] = self.connection_id

        if self.model_id is not None:
            result['modelId'] = self.model_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('connectionId') is not None:
            self.connection_id = m.get('connectionId')

        if m.get('modelId') is not None:
            self.model_id = m.get('modelId')

        return self

