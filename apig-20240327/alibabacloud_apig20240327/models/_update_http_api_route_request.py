# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class UpdateHttpApiRouteRequest(DaraModel):
    def __init__(
        self,
        backend_config: main_models.UpdateHttpApiRouteRequestBackendConfig = None,
        description: str = None,
        dfp_config: main_models.UpdateHttpApiRouteRequestDfpConfig = None,
        domain_ids: List[str] = None,
        environment_id: str = None,
        expected_policy_revision: str = None,
        gateway_id: str = None,
        match: main_models.HttpRouteMatch = None,
        mcp_route_config: main_models.UpdateHttpApiRouteRequestMcpRouteConfig = None,
        policy_configs: List[main_models.HttpApiPolicyConfigs] = None,
    ):
        # The backend service configurations of the route.
        self.backend_config = backend_config
        # The description of the route.
        self.description = description
        # The current ExtProc service selection for fixed DFP routes. Only mounted routes can be edited. This parameter cannot be submitted together with backendConfig, mcpRouteConfig, or policyConfigs.
        self.dfp_config = dfp_config
        # The list of domain name IDs bound to the route.
        self.domain_ids = domain_ids
        # The deprecated ID of the release environment. Use gatewayId to verify or maintain route ownership. This parameter is retained for compatibility with legacy calls. If only the environment ID is specified and it belongs to another gateway, the historical explicit rebinding semantics are still applied.
        self.environment_id = environment_id
        # The conditional update version of the route policy. This parameter is optional. If it is not specified, compatibility with legacy calls is maintained. If you specify the policyRevision returned by GetHttpApiRoute and the policy has changed, Conflict.RoutePolicyChanged is returned.
        self.expected_policy_revision = expected_policy_revision
        # The ID of the gateway. This parameter replaces the deprecated environment ID to verify the gateway to which the route belongs. If the gateway ID does not match the gateway to which the route record belongs, the request is rejected. If the environment ID is omitted, the route ownership remains unchanged.
        self.gateway_id = gateway_id
        # The match rules of the route.
        self.match = match
        # The MCP route configuration.
        self.mcp_route_config = mcp_route_config
        # The route-level policy configurations.
        self.policy_configs = policy_configs

    def validate(self):
        if self.backend_config:
            self.backend_config.validate()
        if self.dfp_config:
            self.dfp_config.validate()
        if self.match:
            self.match.validate()
        if self.mcp_route_config:
            self.mcp_route_config.validate()
        if self.policy_configs:
            for v1 in self.policy_configs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backend_config is not None:
            result['backendConfig'] = self.backend_config.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.dfp_config is not None:
            result['dfpConfig'] = self.dfp_config.to_map()

        if self.domain_ids is not None:
            result['domainIds'] = self.domain_ids

        if self.environment_id is not None:
            result['environmentId'] = self.environment_id

        if self.expected_policy_revision is not None:
            result['expectedPolicyRevision'] = self.expected_policy_revision

        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.match is not None:
            result['match'] = self.match.to_map()

        if self.mcp_route_config is not None:
            result['mcpRouteConfig'] = self.mcp_route_config.to_map()

        result['policyConfigs'] = []
        if self.policy_configs is not None:
            for k1 in self.policy_configs:
                result['policyConfigs'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backendConfig') is not None:
            temp_model = main_models.UpdateHttpApiRouteRequestBackendConfig()
            self.backend_config = temp_model.from_map(m.get('backendConfig'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('dfpConfig') is not None:
            temp_model = main_models.UpdateHttpApiRouteRequestDfpConfig()
            self.dfp_config = temp_model.from_map(m.get('dfpConfig'))

        if m.get('domainIds') is not None:
            self.domain_ids = m.get('domainIds')

        if m.get('environmentId') is not None:
            self.environment_id = m.get('environmentId')

        if m.get('expectedPolicyRevision') is not None:
            self.expected_policy_revision = m.get('expectedPolicyRevision')

        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('match') is not None:
            temp_model = main_models.HttpRouteMatch()
            self.match = temp_model.from_map(m.get('match'))

        if m.get('mcpRouteConfig') is not None:
            temp_model = main_models.UpdateHttpApiRouteRequestMcpRouteConfig()
            self.mcp_route_config = temp_model.from_map(m.get('mcpRouteConfig'))

        self.policy_configs = []
        if m.get('policyConfigs') is not None:
            for k1 in m.get('policyConfigs'):
                temp_model = main_models.HttpApiPolicyConfigs()
                self.policy_configs.append(temp_model.from_map(k1))

        return self

class UpdateHttpApiRouteRequestMcpRouteConfig(DaraModel):
    def __init__(
        self,
        exposed_uri_path: str = None,
        mcp_statistics_enable: bool = None,
        protocol: str = None,
    ):
        # The exposed URI path.
        self.exposed_uri_path = exposed_uri_path
        # Specifies whether to enable MCP statistics.
        self.mcp_statistics_enable = mcp_statistics_enable
        # The MCP routing protocol, such as SSE.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.exposed_uri_path is not None:
            result['exposedUriPath'] = self.exposed_uri_path

        if self.mcp_statistics_enable is not None:
            result['mcpStatisticsEnable'] = self.mcp_statistics_enable

        if self.protocol is not None:
            result['protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('exposedUriPath') is not None:
            self.exposed_uri_path = m.get('exposedUriPath')

        if m.get('mcpStatisticsEnable') is not None:
            self.mcp_statistics_enable = m.get('mcpStatisticsEnable')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        return self

class UpdateHttpApiRouteRequestDfpConfig(DaraModel):
    def __init__(
        self,
        service_id: str = None,
    ):
        # The ID of the ExtProc service mounted to the current route. When you update a fixed DFP route, this value must be consistent with the existing service. Service switching is not supported.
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

class UpdateHttpApiRouteRequestBackendConfig(DaraModel):
    def __init__(
        self,
        scene: str = None,
        services: List[main_models.UpdateHttpApiRouteRequestBackendConfigServices] = None,
    ):
        # The backend service scenario, such as SingleService.
        self.scene = scene
        # The list of backend services for the route.
        self.services = services

    def validate(self):
        if self.services:
            for v1 in self.services:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.scene is not None:
            result['scene'] = self.scene

        result['services'] = []
        if self.services is not None:
            for k1 in self.services:
                result['services'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('scene') is not None:
            self.scene = m.get('scene')

        self.services = []
        if m.get('services') is not None:
            for k1 in m.get('services'):
                temp_model = main_models.UpdateHttpApiRouteRequestBackendConfigServices()
                self.services.append(temp_model.from_map(k1))

        return self

class UpdateHttpApiRouteRequestBackendConfigServices(DaraModel):
    def __init__(
        self,
        group_name: str = None,
        http_dubbo_transcoder: main_models.HttpDubboTranscoder = None,
        model_name: str = None,
        namespace: str = None,
        port: int = None,
        protocol: str = None,
        service_id: str = None,
        source_type: str = None,
        version: str = None,
        weight: int = None,
    ):
        # The group of the service. This is used for HTTP-to-Dubbo conversion scenarios.
        self.group_name = group_name
        # The HTTP-to-Dubbo protocol conversion configuration. This is only supported for SingleService MSE_NACOS DUBBO backends of HTTP APIs.
        self.http_dubbo_transcoder = http_dubbo_transcoder
        # The name of the target model. This field is shared by multiple existing model backend scenarios. The specific routing or model rewriting semantics are determined by backendConfig.scene. This field is required for the SemanticRouter scenario. If this field is not specified for the AiAutoRouter scenario, the default model of the AI service is used.
        self.model_name = model_name
        # The namespace of the service. This is used for HTTP-to-Dubbo conversion scenarios.
        self.namespace = namespace
        # The service port. Do not specify this parameter for dynamic ports.
        self.port = port
        # The service protocol:
        # - HTTP.
        # - HTTPS.
        self.protocol = protocol
        # The ID of the backend service.
        self.service_id = service_id
        # The source type of the service. MSE_NACOS is used for HTTP-to-Dubbo conversion scenarios.
        self.source_type = source_type
        # The version of the backend service, such as v1.
        self.version = version
        # The percentage value of the traffic ratio.
        self.weight = weight

    def validate(self):
        if self.http_dubbo_transcoder:
            self.http_dubbo_transcoder.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_name is not None:
            result['groupName'] = self.group_name

        if self.http_dubbo_transcoder is not None:
            result['httpDubboTranscoder'] = self.http_dubbo_transcoder.to_map()

        if self.model_name is not None:
            result['modelName'] = self.model_name

        if self.namespace is not None:
            result['namespace'] = self.namespace

        if self.port is not None:
            result['port'] = self.port

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        if self.version is not None:
            result['version'] = self.version

        if self.weight is not None:
            result['weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('groupName') is not None:
            self.group_name = m.get('groupName')

        if m.get('httpDubboTranscoder') is not None:
            temp_model = main_models.HttpDubboTranscoder()
            self.http_dubbo_transcoder = temp_model.from_map(m.get('httpDubboTranscoder'))

        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        if m.get('port') is not None:
            self.port = m.get('port')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('weight') is not None:
            self.weight = m.get('weight')

        return self

