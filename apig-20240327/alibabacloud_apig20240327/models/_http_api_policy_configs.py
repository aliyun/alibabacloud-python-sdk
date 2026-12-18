# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class HttpApiPolicyConfigs(DaraModel):
    def __init__(
        self,
        ai_basic_guardrail_config: main_models.AiBasicGuardrailConfig = None,
        ai_cache_config: main_models.AiCacheConfig = None,
        ai_fallback_config: main_models.AiFallbackConfig = None,
        ai_network_search_config: main_models.AiNetworkSearchConfig = None,
        ai_security_guard_config: main_models.AiSecurityGuardConfig = None,
        ai_statistics_config: main_models.AiStatisticsConfig = None,
        ai_token_rate_limit_config: main_models.AiTokenRateLimitConfig = None,
        ai_tool_selection_config: main_models.AiToolSelectionConfig = None,
        enable: bool = None,
        policy_reference: main_models.HttpApiPolicyReference = None,
        semantic_router_config: main_models.HttpApiPolicyConfigsSemanticRouterConfig = None,
        system_parameters_config: main_models.HttpRouteSystemParameters = None,
        type: str = None,
    ):
        # The optional configuration object used only for the AiBasicGuardrail policy. This object is at the same level as the enable field of the policy item. The display field indicates read-only display eligibility. The responseEnabled field controls response detection, and the responseMode field only processes asynchronous requests. If an update omits the response fields or the configuration object, the saved values are retained. If no saved values exist, Detection and Response is enabled by default and no response pattern is declared. To only enable or disable protection, modify the outer enable field and retain other required API parameters. You do not need to pass this object.
        self.ai_basic_guardrail_config = ai_basic_guardrail_config
        # The AI cache configuration.
        self.ai_cache_config = ai_cache_config
        # The AI fallback configuration.
        self.ai_fallback_config = ai_fallback_config
        # The AI web search configuration.
        self.ai_network_search_config = ai_network_search_config
        # The AI security Protection Settings.
        self.ai_security_guard_config = ai_security_guard_config
        # The AI statistics configuration.
        self.ai_statistics_config = ai_statistics_config
        # The AI token rate limit configuration.
        self.ai_token_rate_limit_config = ai_token_rate_limit_config
        # The AI tool selection configuration.
        self.ai_tool_selection_config = ai_tool_selection_config
        # Specifies whether the policy is enabled.
        self.enable = enable
        # The read-only compatibility reference. GetHttpApi returns the policyId or policyAttachmentId for ModelAPI AiTokenRateLimit. This reference must be removed before the write path is persisted and must not be used as a bind or unbind instruction.
        self.policy_reference = policy_reference
        # The semantic routing configuration.
        self.semantic_router_config = semantic_router_config
        # The SystemParameters policy used only for standard HTTP routes of the dedicated gateway in the Professional Edition. You must provide the configuration object when the policy is enabled and can omit it when the policy is disabled. The policy takes effect when the route is published.
        self.system_parameters_config = system_parameters_config
        # The policy templatetype.
        self.type = type

    def validate(self):
        if self.ai_basic_guardrail_config:
            self.ai_basic_guardrail_config.validate()
        if self.ai_cache_config:
            self.ai_cache_config.validate()
        if self.ai_fallback_config:
            self.ai_fallback_config.validate()
        if self.ai_network_search_config:
            self.ai_network_search_config.validate()
        if self.ai_security_guard_config:
            self.ai_security_guard_config.validate()
        if self.ai_statistics_config:
            self.ai_statistics_config.validate()
        if self.ai_token_rate_limit_config:
            self.ai_token_rate_limit_config.validate()
        if self.ai_tool_selection_config:
            self.ai_tool_selection_config.validate()
        if self.policy_reference:
            self.policy_reference.validate()
        if self.semantic_router_config:
            self.semantic_router_config.validate()
        if self.system_parameters_config:
            self.system_parameters_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_basic_guardrail_config is not None:
            result['aiBasicGuardrailConfig'] = self.ai_basic_guardrail_config.to_map()

        if self.ai_cache_config is not None:
            result['aiCacheConfig'] = self.ai_cache_config.to_map()

        if self.ai_fallback_config is not None:
            result['aiFallbackConfig'] = self.ai_fallback_config.to_map()

        if self.ai_network_search_config is not None:
            result['aiNetworkSearchConfig'] = self.ai_network_search_config.to_map()

        if self.ai_security_guard_config is not None:
            result['aiSecurityGuardConfig'] = self.ai_security_guard_config.to_map()

        if self.ai_statistics_config is not None:
            result['aiStatisticsConfig'] = self.ai_statistics_config.to_map()

        if self.ai_token_rate_limit_config is not None:
            result['aiTokenRateLimitConfig'] = self.ai_token_rate_limit_config.to_map()

        if self.ai_tool_selection_config is not None:
            result['aiToolSelectionConfig'] = self.ai_tool_selection_config.to_map()

        if self.enable is not None:
            result['enable'] = self.enable

        if self.policy_reference is not None:
            result['policyReference'] = self.policy_reference.to_map()

        if self.semantic_router_config is not None:
            result['semanticRouterConfig'] = self.semantic_router_config.to_map()

        if self.system_parameters_config is not None:
            result['systemParametersConfig'] = self.system_parameters_config.to_map()

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aiBasicGuardrailConfig') is not None:
            temp_model = main_models.AiBasicGuardrailConfig()
            self.ai_basic_guardrail_config = temp_model.from_map(m.get('aiBasicGuardrailConfig'))

        if m.get('aiCacheConfig') is not None:
            temp_model = main_models.AiCacheConfig()
            self.ai_cache_config = temp_model.from_map(m.get('aiCacheConfig'))

        if m.get('aiFallbackConfig') is not None:
            temp_model = main_models.AiFallbackConfig()
            self.ai_fallback_config = temp_model.from_map(m.get('aiFallbackConfig'))

        if m.get('aiNetworkSearchConfig') is not None:
            temp_model = main_models.AiNetworkSearchConfig()
            self.ai_network_search_config = temp_model.from_map(m.get('aiNetworkSearchConfig'))

        if m.get('aiSecurityGuardConfig') is not None:
            temp_model = main_models.AiSecurityGuardConfig()
            self.ai_security_guard_config = temp_model.from_map(m.get('aiSecurityGuardConfig'))

        if m.get('aiStatisticsConfig') is not None:
            temp_model = main_models.AiStatisticsConfig()
            self.ai_statistics_config = temp_model.from_map(m.get('aiStatisticsConfig'))

        if m.get('aiTokenRateLimitConfig') is not None:
            temp_model = main_models.AiTokenRateLimitConfig()
            self.ai_token_rate_limit_config = temp_model.from_map(m.get('aiTokenRateLimitConfig'))

        if m.get('aiToolSelectionConfig') is not None:
            temp_model = main_models.AiToolSelectionConfig()
            self.ai_tool_selection_config = temp_model.from_map(m.get('aiToolSelectionConfig'))

        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('policyReference') is not None:
            temp_model = main_models.HttpApiPolicyReference()
            self.policy_reference = temp_model.from_map(m.get('policyReference'))

        if m.get('semanticRouterConfig') is not None:
            temp_model = main_models.HttpApiPolicyConfigsSemanticRouterConfig()
            self.semantic_router_config = temp_model.from_map(m.get('semanticRouterConfig'))

        if m.get('systemParametersConfig') is not None:
            temp_model = main_models.HttpRouteSystemParameters()
            self.system_parameters_config = temp_model.from_map(m.get('systemParametersConfig'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class HttpApiPolicyConfigsSemanticRouterConfig(DaraModel):
    def __init__(
        self,
        timeout_millisecond: int = None,
    ):
        # The timeout period in milliseconds.
        self.timeout_millisecond = timeout_millisecond

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.timeout_millisecond is not None:
            result['timeoutMillisecond'] = self.timeout_millisecond

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('timeoutMillisecond') is not None:
            self.timeout_millisecond = m.get('timeoutMillisecond')

        return self

