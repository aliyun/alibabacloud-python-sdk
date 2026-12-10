# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class GetModelConnectionResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetModelConnectionResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business status code. A value of SUCCESS indicates success.
        self.code = code
        # The detailed information about the model connection.
        self.data = data
        # The HTTP status code. A value of 200 indicates success.
        self.http_status_code = http_status_code
        # The request processing result message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request succeeded.
        self.success = success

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

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.GetModelConnectionResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class GetModelConnectionResponseBodyData(DaraModel):
    def __init__(
        self,
        api_key_count: int = None,
        api_keys: List[str] = None,
        connection_id: str = None,
        created_at: str = None,
        credential_configured: bool = None,
        description: str = None,
        endpoint: str = None,
        governance: main_models.GetModelConnectionResponseBodyDataGovernance = None,
        name: str = None,
        protocol: str = None,
        provider_type: str = None,
        region_id: str = None,
        status: str = None,
        status_reason: str = None,
        updated_at: str = None,
        workspace_id: str = None,
    ):
        # The number of API keys configured in the model connection.
        self.api_key_count = api_key_count
        # The list of API keys used to access the upstream model service. The list must contain at least one non-empty value.
        self.api_keys = api_keys
        # The model connection ID.
        self.connection_id = connection_id
        # The time when the resource was created. The time follows the RFC 3339 UTC format.
        self.created_at = created_at
        # Indicates whether access credentials are configured for the model connection.
        self.credential_configured = credential_configured
        # The description of the model connection. The description can be up to 255 characters in length.
        self.description = description
        # The absolute HTTP or HTTPS URL of the upstream model service. The URL can be up to 1,024 characters in length.
        self.endpoint = endpoint
        # The current governance configuration saved for the model connection, including rate limiting, request timeout, basic retry, and fallback model policies.
        self.governance = governance
        # The name of the model connection. The name must be 1 to 128 non-whitespace characters in length.
        self.name = name
        # The protocol to invoke the model. Currently, only OpenAI/v1 is supported. If Settings are not specified during model creation for the connection, this default value is used.
        self.protocol = protocol
        # The model provider type.
        self.provider_type = provider_type
        # The region ID of the resource.
        self.region_id = region_id
        # The resource status.
        self.status = status
        # The failure summary returned when the model connection fails to be published or when deletion fails but the connection remains in the Deleting state. This field is empty for other states.
        self.status_reason = status_reason
        # The time when the resource was last updated. The time follows the RFC 3339 UTC format.
        self.updated_at = updated_at
        # The workspace ID.
        self.workspace_id = workspace_id

    def validate(self):
        if self.governance:
            self.governance.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_key_count is not None:
            result['apiKeyCount'] = self.api_key_count

        if self.api_keys is not None:
            result['apiKeys'] = self.api_keys

        if self.connection_id is not None:
            result['connectionId'] = self.connection_id

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.credential_configured is not None:
            result['credentialConfigured'] = self.credential_configured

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

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.status is not None:
            result['status'] = self.status

        if self.status_reason is not None:
            result['statusReason'] = self.status_reason

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('apiKeyCount') is not None:
            self.api_key_count = m.get('apiKeyCount')

        if m.get('apiKeys') is not None:
            self.api_keys = m.get('apiKeys')

        if m.get('connectionId') is not None:
            self.connection_id = m.get('connectionId')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('credentialConfigured') is not None:
            self.credential_configured = m.get('credentialConfigured')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')

        if m.get('governance') is not None:
            temp_model = main_models.GetModelConnectionResponseBodyDataGovernance()
            self.governance = temp_model.from_map(m.get('governance'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('providerType') is not None:
            self.provider_type = m.get('providerType')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('statusReason') is not None:
            self.status_reason = m.get('statusReason')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class GetModelConnectionResponseBodyDataGovernance(DaraModel):
    def __init__(
        self,
        fallback: main_models.GetModelConnectionResponseBodyDataGovernanceFallback = None,
        retry: main_models.GetModelConnectionResponseBodyDataGovernanceRetry = None,
        timeout: main_models.GetModelConnectionResponseBodyDataGovernanceTimeout = None,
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
            temp_model = main_models.GetModelConnectionResponseBodyDataGovernanceFallback()
            self.fallback = temp_model.from_map(m.get('fallback'))

        if m.get('retry') is not None:
            temp_model = main_models.GetModelConnectionResponseBodyDataGovernanceRetry()
            self.retry = temp_model.from_map(m.get('retry'))

        if m.get('timeout') is not None:
            temp_model = main_models.GetModelConnectionResponseBodyDataGovernanceTimeout()
            self.timeout = temp_model.from_map(m.get('timeout'))

        return self

class GetModelConnectionResponseBodyDataGovernanceTimeout(DaraModel):
    def __init__(
        self,
        config: main_models.GetModelConnectionResponseBodyDataGovernanceTimeoutConfig = None,
        enabled: bool = None,
    ):
        # The request timeout parameters. The entire configuration is replaced when this parameter is passed. Null values are not accepted.
        self.config = config
        # The switch. The original value is retained if this parameter is missing.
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
            temp_model = main_models.GetModelConnectionResponseBodyDataGovernanceTimeoutConfig()
            self.config = temp_model.from_map(m.get('config'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

class GetModelConnectionResponseBodyDataGovernanceTimeoutConfig(DaraModel):
    def __init__(
        self,
        seconds: int = None,
    ):
        # The timeout period in seconds. The value must be a non-negative integer. A value of 0 indicates no limit for this item.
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

class GetModelConnectionResponseBodyDataGovernanceRetry(DaraModel):
    def __init__(
        self,
        config: main_models.GetModelConnectionResponseBodyDataGovernanceRetryConfig = None,
        enabled: bool = None,
    ):
        # The basic retry parameters. The entire configuration is replaced when this parameter is passed. Null values are not accepted.
        self.config = config
        # The switch. The original value is retained if this parameter is missing.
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
            temp_model = main_models.GetModelConnectionResponseBodyDataGovernanceRetryConfig()
            self.config = temp_model.from_map(m.get('config'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

class GetModelConnectionResponseBodyDataGovernanceRetryConfig(DaraModel):
    def __init__(
        self,
        max_retries: int = None,
    ):
        # The number of retries. Valid values: 1 to 10, excluding the initial call.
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

class GetModelConnectionResponseBodyDataGovernanceFallback(DaraModel):
    def __init__(
        self,
        config: main_models.GetModelConnectionResponseBodyDataGovernanceFallbackConfig = None,
        enabled: bool = None,
    ):
        # The fallback parameters. The entire configuration is replaced when this parameter is passed. Null values are not accepted.
        self.config = config
        # The switch. Parameters are retained when the feature is disabled. Fallback is not executed when the feature is enabled and the target is empty.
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
            temp_model = main_models.GetModelConnectionResponseBodyDataGovernanceFallbackConfig()
            self.config = temp_model.from_map(m.get('config'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

class GetModelConnectionResponseBodyDataGovernanceFallbackConfig(DaraModel):
    def __init__(
        self,
        target: main_models.GetModelConnectionResponseBodyDataGovernanceFallbackConfigTarget = None,
        trigger_scope: str = None,
    ):
        # The fallback target. A value of null clears the target but retains the switch.
        self.target = target
        # The trigger scope. Valid values: UPSTREAM_ONLY for upstream errors only, and GATEWAY_AND_UPSTREAM for both gateway and upstream errors.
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
            temp_model = main_models.GetModelConnectionResponseBodyDataGovernanceFallbackConfigTarget()
            self.target = temp_model.from_map(m.get('target'))

        if m.get('triggerScope') is not None:
            self.trigger_scope = m.get('triggerScope')

        return self

class GetModelConnectionResponseBodyDataGovernanceFallbackConfigTarget(DaraModel):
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

