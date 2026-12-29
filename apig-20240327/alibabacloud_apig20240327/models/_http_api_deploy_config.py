# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class HttpApiDeployConfig(DaraModel):
    def __init__(
        self,
        ai_auto_router_subtype: str = None,
        auto_deploy: bool = None,
        backend_scene: str = None,
        builtin_route_names: List[str] = None,
        custom_domain_ids: List[str] = None,
        custom_domain_infos: List[main_models.HttpApiDeployConfigCustomDomainInfos] = None,
        dfp_config: main_models.HttpApiDeployConfigDfpConfig = None,
        enable_system_models: bool = None,
        env_domain_ids: List[str] = None,
        env_domain_infos: List[main_models.HttpApiDeployConfigEnvDomainInfos] = None,
        environment_id: str = None,
        gateway_id: str = None,
        gateway_info: main_models.GatewayInfo = None,
        gateway_type: str = None,
        mock: main_models.HttpApiMockContract = None,
        policy_configs: List[main_models.HttpApiPolicyConfigs] = None,
        rest_api_route_mode: str = None,
        route_backend: main_models.Backend = None,
        service_configs: List[main_models.HttpApiDeployConfigServiceConfigs] = None,
        sub_domains: List[main_models.HttpApiDeployConfigSubDomains] = None,
        system_model_tiers: List[str] = None,
        task_difficulty_routing: main_models.TaskDifficultyRouting = None,
        task_scenario_routing: main_models.TaskScenarioRouting = None,
    ):
        # The intelligent routing subtype. TaskDifficulty routes by task difficulty, and TaskScenario routes by task scenario. If this field is omitted during creation, task difficulty is used. If omitted during an update to an existing API, the saved value is retained.
        self.ai_auto_router_subtype = ai_auto_router_subtype
        # Specifies whether to deploy automatically.
        self.auto_deploy = auto_deploy
        # The publish scenario.
        self.backend_scene = backend_scene
        # The list of built-in route names.
        self.builtin_route_names = builtin_route_names
        # The list of custom domain IDs.
        self.custom_domain_ids = custom_domain_ids
        # The list of custom domain content.
        self.custom_domain_infos = custom_domain_infos
        # The combination of fixed dynamic forwarding and ExtProc. For REST APIs, this is submitted in the deployConfigs of the operation. For ModelAPIs, this is submitted in the deployConfigs of the API. When creating either, both gatewayId and dfpConfig.serviceId must be submitted in the same configuration item. The server verifies that the gateway and service belong to the same entity and determines the default environment and backend. GetHttpApiOperation, ListHttpApiOperations, GetHttpApi, and ListHttpApis return the entire object only when the corresponding resource is precisely mounted with the plugin bound to the current gateway. API-level configurations for standard HTTP APIs do not support this field.
        self.dfp_config = dfp_config
        # Specifies whether to enable gateway system models. This takes effect only when the publish scenario is AiAutoRouter. Default value: false. This field is used for backward compatibility with older clients. If systemModelTiers is not submitted, true indicates that all three tiers of system models are enabled, and false indicates that none are enabled.
        self.enable_system_models = enable_system_models
        # The list of environment domain IDs. If not provided, all environment domains are bound. An empty array indicates that no environment domains are bound.
        self.env_domain_ids = env_domain_ids
        # The list of environment domain names.
        self.env_domain_infos = env_domain_infos
        # The environment ID.
        self.environment_id = environment_id
        # The gateway instance ID.
        self.gateway_id = gateway_id
        # The gateway information.
        self.gateway_info = gateway_info
        # The gateway type.
        self.gateway_type = gateway_type
        # The mock configuration.
        self.mock = mock
        # The list of policy configurations.
        self.policy_configs = policy_configs
        # The current online routing mode for REST APIs. ordinary indicates operation-by-operation routing, and compressed indicates single-prefix routing for the API. This field is not returned for non-REST APIs.
        self.rest_api_route_mode = rest_api_route_mode
        # The backend service information.
        self.route_backend = route_backend
        # The list of service configurations.
        self.service_configs = service_configs
        # The list of subdomains.
        self.sub_domains = sub_domains
        # The collection of explicitly enabled gateway system model capability tiers. This takes effect only when the publish scenario is AiAutoRouter. Valid values: economy, standard, and premium. An explicitly empty array indicates that no system models are enabled.
        self.system_model_tiers = system_model_tiers
        # The three-tier target configuration by task difficulty. This applies only to dedicated instances that support this capability and have only Chat enabled. If the entire item is omitted during an update, the original configuration is retained.
        self.task_difficulty_routing = task_difficulty_routing
        # The routing configuration by task scenario. This includes up to 10 customer categories and one required fallback model.
        self.task_scenario_routing = task_scenario_routing

    def validate(self):
        if self.custom_domain_infos:
            for v1 in self.custom_domain_infos:
                 if v1:
                    v1.validate()
        if self.dfp_config:
            self.dfp_config.validate()
        if self.env_domain_infos:
            for v1 in self.env_domain_infos:
                 if v1:
                    v1.validate()
        if self.gateway_info:
            self.gateway_info.validate()
        if self.mock:
            self.mock.validate()
        if self.policy_configs:
            for v1 in self.policy_configs:
                 if v1:
                    v1.validate()
        if self.route_backend:
            self.route_backend.validate()
        if self.service_configs:
            for v1 in self.service_configs:
                 if v1:
                    v1.validate()
        if self.sub_domains:
            for v1 in self.sub_domains:
                 if v1:
                    v1.validate()
        if self.task_difficulty_routing:
            self.task_difficulty_routing.validate()
        if self.task_scenario_routing:
            self.task_scenario_routing.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_auto_router_subtype is not None:
            result['aiAutoRouterSubtype'] = self.ai_auto_router_subtype

        if self.auto_deploy is not None:
            result['autoDeploy'] = self.auto_deploy

        if self.backend_scene is not None:
            result['backendScene'] = self.backend_scene

        if self.builtin_route_names is not None:
            result['builtinRouteNames'] = self.builtin_route_names

        if self.custom_domain_ids is not None:
            result['customDomainIds'] = self.custom_domain_ids

        result['customDomainInfos'] = []
        if self.custom_domain_infos is not None:
            for k1 in self.custom_domain_infos:
                result['customDomainInfos'].append(k1.to_map() if k1 else None)

        if self.dfp_config is not None:
            result['dfpConfig'] = self.dfp_config.to_map()

        if self.enable_system_models is not None:
            result['enableSystemModels'] = self.enable_system_models

        if self.env_domain_ids is not None:
            result['envDomainIds'] = self.env_domain_ids

        result['envDomainInfos'] = []
        if self.env_domain_infos is not None:
            for k1 in self.env_domain_infos:
                result['envDomainInfos'].append(k1.to_map() if k1 else None)

        if self.environment_id is not None:
            result['environmentId'] = self.environment_id

        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.gateway_info is not None:
            result['gatewayInfo'] = self.gateway_info.to_map()

        if self.gateway_type is not None:
            result['gatewayType'] = self.gateway_type

        if self.mock is not None:
            result['mock'] = self.mock.to_map()

        result['policyConfigs'] = []
        if self.policy_configs is not None:
            for k1 in self.policy_configs:
                result['policyConfigs'].append(k1.to_map() if k1 else None)

        if self.rest_api_route_mode is not None:
            result['restApiRouteMode'] = self.rest_api_route_mode

        if self.route_backend is not None:
            result['routeBackend'] = self.route_backend.to_map()

        result['serviceConfigs'] = []
        if self.service_configs is not None:
            for k1 in self.service_configs:
                result['serviceConfigs'].append(k1.to_map() if k1 else None)

        result['subDomains'] = []
        if self.sub_domains is not None:
            for k1 in self.sub_domains:
                result['subDomains'].append(k1.to_map() if k1 else None)

        if self.system_model_tiers is not None:
            result['systemModelTiers'] = self.system_model_tiers

        if self.task_difficulty_routing is not None:
            result['taskDifficultyRouting'] = self.task_difficulty_routing.to_map()

        if self.task_scenario_routing is not None:
            result['taskScenarioRouting'] = self.task_scenario_routing.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aiAutoRouterSubtype') is not None:
            self.ai_auto_router_subtype = m.get('aiAutoRouterSubtype')

        if m.get('autoDeploy') is not None:
            self.auto_deploy = m.get('autoDeploy')

        if m.get('backendScene') is not None:
            self.backend_scene = m.get('backendScene')

        if m.get('builtinRouteNames') is not None:
            self.builtin_route_names = m.get('builtinRouteNames')

        if m.get('customDomainIds') is not None:
            self.custom_domain_ids = m.get('customDomainIds')

        self.custom_domain_infos = []
        if m.get('customDomainInfos') is not None:
            for k1 in m.get('customDomainInfos'):
                temp_model = main_models.HttpApiDeployConfigCustomDomainInfos()
                self.custom_domain_infos.append(temp_model.from_map(k1))

        if m.get('dfpConfig') is not None:
            temp_model = main_models.HttpApiDeployConfigDfpConfig()
            self.dfp_config = temp_model.from_map(m.get('dfpConfig'))

        if m.get('enableSystemModels') is not None:
            self.enable_system_models = m.get('enableSystemModels')

        if m.get('envDomainIds') is not None:
            self.env_domain_ids = m.get('envDomainIds')

        self.env_domain_infos = []
        if m.get('envDomainInfos') is not None:
            for k1 in m.get('envDomainInfos'):
                temp_model = main_models.HttpApiDeployConfigEnvDomainInfos()
                self.env_domain_infos.append(temp_model.from_map(k1))

        if m.get('environmentId') is not None:
            self.environment_id = m.get('environmentId')

        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('gatewayInfo') is not None:
            temp_model = main_models.GatewayInfo()
            self.gateway_info = temp_model.from_map(m.get('gatewayInfo'))

        if m.get('gatewayType') is not None:
            self.gateway_type = m.get('gatewayType')

        if m.get('mock') is not None:
            temp_model = main_models.HttpApiMockContract()
            self.mock = temp_model.from_map(m.get('mock'))

        self.policy_configs = []
        if m.get('policyConfigs') is not None:
            for k1 in m.get('policyConfigs'):
                temp_model = main_models.HttpApiPolicyConfigs()
                self.policy_configs.append(temp_model.from_map(k1))

        if m.get('restApiRouteMode') is not None:
            self.rest_api_route_mode = m.get('restApiRouteMode')

        if m.get('routeBackend') is not None:
            temp_model = main_models.Backend()
            self.route_backend = temp_model.from_map(m.get('routeBackend'))

        self.service_configs = []
        if m.get('serviceConfigs') is not None:
            for k1 in m.get('serviceConfigs'):
                temp_model = main_models.HttpApiDeployConfigServiceConfigs()
                self.service_configs.append(temp_model.from_map(k1))

        self.sub_domains = []
        if m.get('subDomains') is not None:
            for k1 in m.get('subDomains'):
                temp_model = main_models.HttpApiDeployConfigSubDomains()
                self.sub_domains.append(temp_model.from_map(k1))

        if m.get('systemModelTiers') is not None:
            self.system_model_tiers = m.get('systemModelTiers')

        if m.get('taskDifficultyRouting') is not None:
            temp_model = main_models.TaskDifficultyRouting()
            self.task_difficulty_routing = temp_model.from_map(m.get('taskDifficultyRouting'))

        if m.get('taskScenarioRouting') is not None:
            temp_model = main_models.TaskScenarioRouting()
            self.task_scenario_routing = temp_model.from_map(m.get('taskScenarioRouting'))

        return self

class HttpApiDeployConfigSubDomains(DaraModel):
    def __init__(
        self,
        domain_id: str = None,
        name: str = None,
        network_type: str = None,
        protocol: str = None,
    ):
        # The domain ID.
        self.domain_id = domain_id
        # The domain name.
        self.name = name
        # The network type.
        self.network_type = network_type
        # The protocol.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_id is not None:
            result['domainId'] = self.domain_id

        if self.name is not None:
            result['name'] = self.name

        if self.network_type is not None:
            result['networkType'] = self.network_type

        if self.protocol is not None:
            result['protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('domainId') is not None:
            self.domain_id = m.get('domainId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('networkType') is not None:
            self.network_type = m.get('networkType')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        return self

class HttpApiDeployConfigServiceConfigs(DaraModel):
    def __init__(
        self,
        capability_tier: str = None,
        gateway_service_id: str = None,
        intent_code: str = None,
        match: main_models.HttpApiBackendMatchConditions = None,
        model_name: str = None,
        model_name_pattern: str = None,
        multi_service_route_strategy: str = None,
        name: str = None,
        observability_route_config: main_models.HttpApiDeployConfigServiceConfigsObservabilityRouteConfig = None,
        port: int = None,
        protocol: str = None,
        service_id: str = None,
        version: str = None,
        weight: int = None,
    ):
        # The capability tier for intelligent routing candidates. Specify this only when the publish scenario is AiAutoRouter. Valid values: economy, standard, and premium.
        self.capability_tier = capability_tier
        # The gateway service ID.
        self.gateway_service_id = gateway_service_id
        # The intent code.
        self.intent_code = intent_code
        # The matching conditions.
        self.match = match
        # The model name.
        self.model_name = model_name
        # The model name matching rule.
        self.model_name_pattern = model_name_pattern
        # The multi-service routing strategy type.
        self.multi_service_route_strategy = multi_service_route_strategy
        # The service display name.
        self.name = name
        # The observability metric routing configuration.
        self.observability_route_config = observability_route_config
        # The service port number.
        self.port = port
        # The service protocol (HTTP/HTTPS).
        self.protocol = protocol
        # The service ID.
        self.service_id = service_id
        # The service version tag.
        self.version = version
        # The service weight.
        self.weight = weight

    def validate(self):
        if self.match:
            self.match.validate()
        if self.observability_route_config:
            self.observability_route_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.capability_tier is not None:
            result['capabilityTier'] = self.capability_tier

        if self.gateway_service_id is not None:
            result['gatewayServiceId'] = self.gateway_service_id

        if self.intent_code is not None:
            result['intentCode'] = self.intent_code

        if self.match is not None:
            result['match'] = self.match.to_map()

        if self.model_name is not None:
            result['modelName'] = self.model_name

        if self.model_name_pattern is not None:
            result['modelNamePattern'] = self.model_name_pattern

        if self.multi_service_route_strategy is not None:
            result['multiServiceRouteStrategy'] = self.multi_service_route_strategy

        if self.name is not None:
            result['name'] = self.name

        if self.observability_route_config is not None:
            result['observabilityRouteConfig'] = self.observability_route_config.to_map()

        if self.port is not None:
            result['port'] = self.port

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        if self.version is not None:
            result['version'] = self.version

        if self.weight is not None:
            result['weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('capabilityTier') is not None:
            self.capability_tier = m.get('capabilityTier')

        if m.get('gatewayServiceId') is not None:
            self.gateway_service_id = m.get('gatewayServiceId')

        if m.get('intentCode') is not None:
            self.intent_code = m.get('intentCode')

        if m.get('match') is not None:
            temp_model = main_models.HttpApiBackendMatchConditions()
            self.match = temp_model.from_map(m.get('match'))

        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        if m.get('modelNamePattern') is not None:
            self.model_name_pattern = m.get('modelNamePattern')

        if m.get('multiServiceRouteStrategy') is not None:
            self.multi_service_route_strategy = m.get('multiServiceRouteStrategy')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('observabilityRouteConfig') is not None:
            temp_model = main_models.HttpApiDeployConfigServiceConfigsObservabilityRouteConfig()
            self.observability_route_config = temp_model.from_map(m.get('observabilityRouteConfig'))

        if m.get('port') is not None:
            self.port = m.get('port')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('weight') is not None:
            self.weight = m.get('weight')

        return self

class HttpApiDeployConfigServiceConfigsObservabilityRouteConfig(DaraModel):
    def __init__(
        self,
        mode: str = None,
        queue_size: int = None,
        rate_limit: float = None,
    ):
        # The routing mode.
        self.mode = mode
        # The queue size.
        self.queue_size = queue_size
        # The maximum traffic proportion for a single service.
        self.rate_limit = rate_limit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['mode'] = self.mode

        if self.queue_size is not None:
            result['queueSize'] = self.queue_size

        if self.rate_limit is not None:
            result['rateLimit'] = self.rate_limit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('queueSize') is not None:
            self.queue_size = m.get('queueSize')

        if m.get('rateLimit') is not None:
            self.rate_limit = m.get('rateLimit')

        return self

class HttpApiDeployConfigEnvDomainInfos(DaraModel):
    def __init__(
        self,
        domain_id: str = None,
        name: str = None,
        protocol: str = None,
    ):
        # The domain ID.
        self.domain_id = domain_id
        # The domain name.
        self.name = name
        # The protocol.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_id is not None:
            result['domainId'] = self.domain_id

        if self.name is not None:
            result['name'] = self.name

        if self.protocol is not None:
            result['protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('domainId') is not None:
            self.domain_id = m.get('domainId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        return self

class HttpApiDeployConfigDfpConfig(DaraModel):
    def __init__(
        self,
        service_id: str = None,
    ):
        # The imported ExtProc gRPC service ID. This is required when creating a REST operation or ModelAPI. During an update, it must match the service currently bound to the resource.
        self.service_id = service_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.service_id is not None:
            result['serviceId'] = self.service_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        return self

class HttpApiDeployConfigCustomDomainInfos(DaraModel):
    def __init__(
        self,
        domain_id: str = None,
        name: str = None,
        protocol: str = None,
    ):
        # The domain ID.
        self.domain_id = domain_id
        # The domain name.
        self.name = name
        # The protocol.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_id is not None:
            result['domainId'] = self.domain_id

        if self.name is not None:
            result['name'] = self.name

        if self.protocol is not None:
            result['protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('domainId') is not None:
            self.domain_id = m.get('domainId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        return self

