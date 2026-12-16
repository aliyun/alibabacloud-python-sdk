# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class CreateServiceRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        resource_group_id: str = None,
        service_configs: List[main_models.CreateServiceRequestServiceConfigs] = None,
        source_type: str = None,
        client_token: str = None,
    ):
        # The gateway ID.
        self.gateway_id = gateway_id
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The list of service configurations. At least one service configuration must be included.
        self.service_configs = service_configs
        # The service source. Valid values:
        # - MSE_NACOS: Services in MSE Nacos
        # - K8S: Services in a Container Service for Kubernetes cluster
        # - VIP: Fixed address services
        # - DNS: DNS domain name services
        # - FC3: Services in Function Compute
        # - SAE_K8S_SERVICE: SAE Kubernetes services
        # - AI: AI services
        # - AGENT: Agent services
        self.source_type = source_type
        # The client token. You can generate a globally unique value (a UUID is recommended) with a maximum length of 64 characters to ensure idempotency. If the first request succeeds, repeated requests with the same ClientToken and identical parameters within approximately 24 hours directly return the serviceIds created in the first request without creating services again. If a repeated request has the same ClientToken but different parameters, the IdempotentParameterMismatch error is returned. If the first request is still being processed, the IdempotentProcessing error is returned. If this parameter is not specified, idempotency control is disabled, and the behavior is consistent with the existing version.
        self.client_token = client_token

    def validate(self):
        if self.service_configs:
            for v1 in self.service_configs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        result['serviceConfigs'] = []
        if self.service_configs is not None:
            for k1 in self.service_configs:
                result['serviceConfigs'].append(k1.to_map() if k1 else None)

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        self.service_configs = []
        if m.get('serviceConfigs') is not None:
            for k1 in m.get('serviceConfigs'):
                temp_model = main_models.CreateServiceRequestServiceConfigs()
                self.service_configs.append(temp_model.from_map(k1))

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class CreateServiceRequestServiceConfigs(DaraModel):
    def __init__(
        self,
        addresses: List[str] = None,
        agent_service_config: main_models.AgentServiceConfig = None,
        ai_service_config: main_models.AiServiceConfig = None,
        dns_servers: List[str] = None,
        express_type: str = None,
        group_name: str = None,
        model_provider_id: str = None,
        name: str = None,
        namespace: str = None,
        qualifier: str = None,
        source_id: str = None,
        use_socks_5proxy: bool = None,
        validation_options: main_models.CreateServiceRequestServiceConfigsValidationOptions = None,
    ):
        # The list of domain names or fixed addresses.
        self.addresses = addresses
        # The Agent service configuration. This parameter is required when sourceType is set to AGENT.
        self.agent_service_config = agent_service_config
        # The AI service configuration. This parameter is required when sourceType is set to AI.
        self.ai_service_config = ai_service_config
        # The list of DNS server addresses.
        self.dns_servers = dns_servers
        # The service expression type, which identifies the special type or mode of the service.
        self.express_type = express_type
        # The service group name. This parameter is required when sourceType is set to MSE_NACOS.
        self.group_name = group_name
        # The model provider ID. This parameter is applicable only to AI services.
        self.model_provider_id = model_provider_id
        # The service name. This parameter is required for FC3.
        self.name = name
        # The namespace of the service.
        # - If sourceType is set to K8S, this parameter specifies the namespace where the Kubernetes service resides.
        # - If sourceType is set to MSE_NACOS, this parameter specifies the namespace in Nacos.
        # This parameter is required when sourceType is set to K8S or MSE_NACOS.
        self.namespace = namespace
        # The function version or alias.
        self.qualifier = qualifier
        # The service source ID. This parameter is required in scenarios with multiple Nacos instances.
        self.source_id = source_id
        # Specifies whether to access backend services through a VPC. If not specified, the default value is determined by the service type.
        self.use_socks_5proxy = use_socks_5proxy
        # The validation options, which include configuration options related to service validation.
        self.validation_options = validation_options

    def validate(self):
        if self.agent_service_config:
            self.agent_service_config.validate()
        if self.ai_service_config:
            self.ai_service_config.validate()
        if self.validation_options:
            self.validation_options.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.addresses is not None:
            result['addresses'] = self.addresses

        if self.agent_service_config is not None:
            result['agentServiceConfig'] = self.agent_service_config.to_map()

        if self.ai_service_config is not None:
            result['aiServiceConfig'] = self.ai_service_config.to_map()

        if self.dns_servers is not None:
            result['dnsServers'] = self.dns_servers

        if self.express_type is not None:
            result['expressType'] = self.express_type

        if self.group_name is not None:
            result['groupName'] = self.group_name

        if self.model_provider_id is not None:
            result['modelProviderId'] = self.model_provider_id

        if self.name is not None:
            result['name'] = self.name

        if self.namespace is not None:
            result['namespace'] = self.namespace

        if self.qualifier is not None:
            result['qualifier'] = self.qualifier

        if self.source_id is not None:
            result['sourceId'] = self.source_id

        if self.use_socks_5proxy is not None:
            result['useSocks5Proxy'] = self.use_socks_5proxy

        if self.validation_options is not None:
            result['validationOptions'] = self.validation_options.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('addresses') is not None:
            self.addresses = m.get('addresses')

        if m.get('agentServiceConfig') is not None:
            temp_model = main_models.AgentServiceConfig()
            self.agent_service_config = temp_model.from_map(m.get('agentServiceConfig'))

        if m.get('aiServiceConfig') is not None:
            temp_model = main_models.AiServiceConfig()
            self.ai_service_config = temp_model.from_map(m.get('aiServiceConfig'))

        if m.get('dnsServers') is not None:
            self.dns_servers = m.get('dnsServers')

        if m.get('expressType') is not None:
            self.express_type = m.get('expressType')

        if m.get('groupName') is not None:
            self.group_name = m.get('groupName')

        if m.get('modelProviderId') is not None:
            self.model_provider_id = m.get('modelProviderId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        if m.get('qualifier') is not None:
            self.qualifier = m.get('qualifier')

        if m.get('sourceId') is not None:
            self.source_id = m.get('sourceId')

        if m.get('useSocks5Proxy') is not None:
            self.use_socks_5proxy = m.get('useSocks5Proxy')

        if m.get('validationOptions') is not None:
            temp_model = main_models.CreateServiceRequestServiceConfigsValidationOptions()
            self.validation_options = temp_model.from_map(m.get('validationOptions'))

        return self

class CreateServiceRequestServiceConfigsValidationOptions(DaraModel):
    def __init__(
        self,
        skip_verify_aichat_completion: bool = None,
    ):
        # Specifies whether to skip the AI chat completion validation.
        self.skip_verify_aichat_completion = skip_verify_aichat_completion

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.skip_verify_aichat_completion is not None:
            result['skipVerifyAIChatCompletion'] = self.skip_verify_aichat_completion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('skipVerifyAIChatCompletion') is not None:
            self.skip_verify_aichat_completion = m.get('skipVerifyAIChatCompletion')

        return self

