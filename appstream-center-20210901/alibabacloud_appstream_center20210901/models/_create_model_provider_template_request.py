# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateModelProviderTemplateRequest(DaraModel):
    def __init__(
        self,
        agent_platform: str = None,
        agent_provider: str = None,
        biz_type: int = None,
        config: str = None,
        description: str = None,
        enable_wuying_proxy: bool = None,
        model_template_id: str = None,
        name: str = None,
        provider_name: str = None,
        provider_type: str = None,
    ):
        # The business platform to which the agent belongs. This value must be consistent with the target model group. If this parameter is not provided or an unrecognized value is passed, `ENTERPRISE` is used.
        # 
        # Valid values:
        # 
        # - `COMMON`: common model group
        # - `JVS`: JVS Claw business
        # - `ENTERPRISE`: Enterprise Edition business
        # - `ENTERPRISE_JVS`: Enterprise Edition JVS Computer business
        # - `ENTERPRISE_SEAT`: Enterprise Edition seat business
        # - `ENTERPRISE_AGENTIC_COMPUTER`: AI cloud computer business
        # - `AGENTIC_COMPUTER`: Agentic Computer business
        # - `FIXED_API_KEY`: fixed API key call business
        # 
        # The platform identifier does not automatically supplement the configuration capabilities or system templates for the corresponding agent.
        self.agent_platform = agent_platform
        # The agent type, which must be consistent with the target model group.
        # 
        # When you create a custom or managed model connection configuration, the following types are supported:
        # 
        # - `OpenClaw`: OpenClaw agent
        # - `HermesAgent`: Hermes agent
        # - `AgenticComputer`: Agentic Computer agent
        # - `Common`: common model group
        # 
        # The provider configuration for `Common` uses the same field format as `OpenClaw`. The presence of an agent name in other businesses does not mean that this operation supports its model connection configuration.
        # 
        # This parameter is required.
        self.agent_provider = agent_provider
        # The business type, which is used to identify the business to which the model provider template belongs. Set this parameter to `1` for Enterprise Edition. This operation does not provide a default value for this parameter.
        # 
        # This parameter is required.
        self.biz_type = biz_type
        # The connection configuration of the model provider, passed as a JSON string.
        # 
        # **When `ProviderType` is `Managed` or `Custom`, you must provide the service endpoint and key.** The field names depend on `AgentProvider`:
        # 
        # - `OpenClaw`, `AgenticComputer`, and `Common`: use `baseUrl` and `apiKey`. The protocol configuration field is `api`.
        # - `HermesAgent`: use `base_url` and `api_key`. The protocol configuration field is `api_mode`.
        # 
        # Do not mix the two field formats. The key is encrypted and saved after creation. When `ProviderType` is `WuyingPlan` or `WuyingCredit`, the configuration is copied from the system template, and you do not need to pass this parameter.
        # 
        # ### Endpoint and key verification
        # 
        # - `Managed`: The service endpoint must exactly match the available endpoint configured by the platform for the provider. Bailian, Moonshot, and SiliconFlow use the provided key to request the `/models` API under the service endpoint. If the verification request fails, the creation fails and `ApiKey.Invalid` is returned. Invalid, inactive, or mismatched keys, as well as connection failures during the verification request, may trigger this error.
        # - `Custom`: The provider name must start with `provider-`, and the service endpoint must be a valid public HTTP or HTTPS address. The preceding online key verification for the model list API is not performed during creation.
        # 
        # Other supported managed providers do not perform the preceding `/models` online verification. Successful creation does not replace actual model call verification. The keys in the examples are desensitized. You must use valid keys for actual calls.
        # 
        # This parameter is required.
        self.config = config
        # The description of the model provider template.
        self.description = description
        # Specifies whether to enable the Wuying secure proxy.
        # 
        # - `true`: Yes.
        # - `false`: No.
        # 
        # When `ProviderType` is `Managed` or `Custom`, this parameter takes effect only when the service provides proxy capabilities. If the service does not provide proxy capabilities, setting this parameter to `true` does not enable the proxy.
        # 
        # When `ProviderType` is `WuyingPlan` or `WuyingCredit`, the actual proxy configuration is copied with the preset template and is not overridden by this parameter. Set this parameter to `true` when you use `WuyingCredit`. If the service requires the secure proxy to be enabled but the request is not set to `true`, `ModelProviderTemplate.WuyingProxyRequired` is returned.
        self.enable_wuying_proxy = enable_wuying_proxy
        # The ID of the associated model group.
        self.model_template_id = model_template_id
        # The name of the model provider template.
        self.name = name
        # The name of the model provider. The name must be unique within the same model group.
        # 
        # - If `ProviderType` is `WuyingPlan`, set this parameter to `wuying-plan`.
        # - If `ProviderType` is `WuyingCredit`, set this parameter to `wuying-credit`.
        # - If `ProviderType` is `Custom`, the name must start with `provider-`.
        # - If `ProviderType` is `Managed`, use one of the following provider names. `OpenClaw`, `AgenticComputer`, and `Common` use the values in the list. `HermesAgent` uses the names with the `wuying-` prefix, such as `wuying-bailian`.
        # 
        # - `bailian`: Alibaba Cloud Bailian
        # - `moonshot`: Moonshot
        # - `siliconflow`: SiliconFlow
        # - `bailian-coding`: Alibaba Cloud Bailian Coding Plan
        # - `bailian-token-plan`: Alibaba Cloud Bailian Token Plan
        # - `kimi-coding`: Kimi Coding Plan
        # - `zhipu`: Zhipu AI
        # - `zhipu-coding`: Zhipu AI Coding Plan
        # - `minimax-token-plan`: MiniMax Token Plan
        # 
        # Whether the provider can be created also depends on whether the corresponding service endpoint and business configuration are available.
        # 
        # This parameter is required.
        self.provider_name = provider_name
        # The access type of the model provider. We recommend that you explicitly pass this parameter. The value is case-sensitive.
        # 
        # - `WuyingPlan`: Wuying plan model. `ProviderName` must be `wuying-plan`. The configuration is copied from the system template applicable to the current business and agent type. You do not need to provide `Config`.
        # - `WuyingCredit`: Wuying credit package model. `ProviderName` must be `wuying-credit`. The configuration is copied from the system template. You do not need to provide `Config`. Set `EnableWuyingProxy` to `true`.
        # - `Managed`: third-party model provider managed by the platform. You must provide `Config`, and the `ProviderName` and service endpoint must fall within the supported scope of the selected agent.
        # - `Custom`: custom model provider. `ProviderName` must start with `provider-`. You must provide `Config`.
        # 
        # `WuyingPlan` and `WuyingCredit` rely on the corresponding system templates being configured. If no template is found, `ModelProviderTemplate.NotFound` is returned. If this parameter is not provided, the preceding plan or credit package configuration is not automatically adopted.
        # 
        # `WuyingPreset` indicates the system-preset intelligent models in the common model group. Do not mistake it for the template copying method of `WuyingPlan` or `WuyingCredit`.
        self.provider_type = provider_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_platform is not None:
            result['AgentPlatform'] = self.agent_platform

        if self.agent_provider is not None:
            result['AgentProvider'] = self.agent_provider

        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.config is not None:
            result['Config'] = self.config

        if self.description is not None:
            result['Description'] = self.description

        if self.enable_wuying_proxy is not None:
            result['EnableWuyingProxy'] = self.enable_wuying_proxy

        if self.model_template_id is not None:
            result['ModelTemplateId'] = self.model_template_id

        if self.name is not None:
            result['Name'] = self.name

        if self.provider_name is not None:
            result['ProviderName'] = self.provider_name

        if self.provider_type is not None:
            result['ProviderType'] = self.provider_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentPlatform') is not None:
            self.agent_platform = m.get('AgentPlatform')

        if m.get('AgentProvider') is not None:
            self.agent_provider = m.get('AgentProvider')

        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EnableWuyingProxy') is not None:
            self.enable_wuying_proxy = m.get('EnableWuyingProxy')

        if m.get('ModelTemplateId') is not None:
            self.model_template_id = m.get('ModelTemplateId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProviderName') is not None:
            self.provider_name = m.get('ProviderName')

        if m.get('ProviderType') is not None:
            self.provider_type = m.get('ProviderType')

        return self

