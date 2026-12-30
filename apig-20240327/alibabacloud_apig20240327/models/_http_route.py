# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class HttpRoute(DaraModel):
    def __init__(
        self,
        backend: main_models.Backend = None,
        builtin: str = None,
        create_timestamp: int = None,
        deploy_error_message: str = None,
        deploy_status: str = None,
        description: str = None,
        dfp_config: main_models.HttpRouteDfpConfig = None,
        domain_infos: List[main_models.HttpRouteDomainInfos] = None,
        environment_info: main_models.HttpRouteEnvironmentInfo = None,
        gateway_status: Dict[str, str] = None,
        match: main_models.HttpRouteMatch = None,
        mcp_server_info: main_models.HttpRouteMcpServerInfo = None,
        name: str = None,
        policy_configs: List[main_models.HttpApiPolicyConfigs] = None,
        policy_revision: str = None,
        route_id: str = None,
        update_timestamp: int = None,
    ):
        # The backend service.
        self.backend = backend
        # Specifies whether the route is a built-in system route.
        self.builtin = builtin
        # The creation time, in milliseconds.
        self.create_timestamp = create_timestamp
        # The reason for the last deployment failure.
        self.deploy_error_message = deploy_error_message
        # The deployment status.
        self.deploy_status = deploy_status
        # The route description.
        self.description = description
        # The ExtProc service selection mounted to the fixed dynamic forwarding route. This field is not returned when there is no matching binding.
        self.dfp_config = dfp_config
        # The list of domain name information.
        self.domain_infos = domain_infos
        # The environment context of the routing.
        self.environment_info = environment_info
        # The routing publish status.
        self.gateway_status = gateway_status
        # The matching rules for the route.
        self.match = match
        # The MCP service information.
        self.mcp_server_info = mcp_server_info
        # The route name.
        self.name = name
        # The saved inline policies returned by GetHttpApiRoute and ListHttpApiRoutes. Draft modifications take effect after the next successful publication.
        self.policy_configs = policy_configs
        # The version of the current policy list returned by GetHttpApiRoute. Pass this value to expectedPolicyRevision when updating.
        self.policy_revision = policy_revision
        # The HTTP API route ID.
        self.route_id = route_id
        # The update time, in milliseconds.
        self.update_timestamp = update_timestamp

    def validate(self):
        if self.backend:
            self.backend.validate()
        if self.dfp_config:
            self.dfp_config.validate()
        if self.domain_infos:
            for v1 in self.domain_infos:
                 if v1:
                    v1.validate()
        if self.environment_info:
            self.environment_info.validate()
        if self.match:
            self.match.validate()
        if self.mcp_server_info:
            self.mcp_server_info.validate()
        if self.policy_configs:
            for v1 in self.policy_configs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backend is not None:
            result['backend'] = self.backend.to_map()

        if self.builtin is not None:
            result['builtin'] = self.builtin

        if self.create_timestamp is not None:
            result['createTimestamp'] = self.create_timestamp

        if self.deploy_error_message is not None:
            result['deployErrorMessage'] = self.deploy_error_message

        if self.deploy_status is not None:
            result['deployStatus'] = self.deploy_status

        if self.description is not None:
            result['description'] = self.description

        if self.dfp_config is not None:
            result['dfpConfig'] = self.dfp_config.to_map()

        result['domainInfos'] = []
        if self.domain_infos is not None:
            for k1 in self.domain_infos:
                result['domainInfos'].append(k1.to_map() if k1 else None)

        if self.environment_info is not None:
            result['environmentInfo'] = self.environment_info.to_map()

        if self.gateway_status is not None:
            result['gatewayStatus'] = self.gateway_status

        if self.match is not None:
            result['match'] = self.match.to_map()

        if self.mcp_server_info is not None:
            result['mcpServerInfo'] = self.mcp_server_info.to_map()

        if self.name is not None:
            result['name'] = self.name

        result['policyConfigs'] = []
        if self.policy_configs is not None:
            for k1 in self.policy_configs:
                result['policyConfigs'].append(k1.to_map() if k1 else None)

        if self.policy_revision is not None:
            result['policyRevision'] = self.policy_revision

        if self.route_id is not None:
            result['routeId'] = self.route_id

        if self.update_timestamp is not None:
            result['updateTimestamp'] = self.update_timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backend') is not None:
            temp_model = main_models.Backend()
            self.backend = temp_model.from_map(m.get('backend'))

        if m.get('builtin') is not None:
            self.builtin = m.get('builtin')

        if m.get('createTimestamp') is not None:
            self.create_timestamp = m.get('createTimestamp')

        if m.get('deployErrorMessage') is not None:
            self.deploy_error_message = m.get('deployErrorMessage')

        if m.get('deployStatus') is not None:
            self.deploy_status = m.get('deployStatus')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('dfpConfig') is not None:
            temp_model = main_models.HttpRouteDfpConfig()
            self.dfp_config = temp_model.from_map(m.get('dfpConfig'))

        self.domain_infos = []
        if m.get('domainInfos') is not None:
            for k1 in m.get('domainInfos'):
                temp_model = main_models.HttpRouteDomainInfos()
                self.domain_infos.append(temp_model.from_map(k1))

        if m.get('environmentInfo') is not None:
            temp_model = main_models.HttpRouteEnvironmentInfo()
            self.environment_info = temp_model.from_map(m.get('environmentInfo'))

        if m.get('gatewayStatus') is not None:
            self.gateway_status = m.get('gatewayStatus')

        if m.get('match') is not None:
            temp_model = main_models.HttpRouteMatch()
            self.match = temp_model.from_map(m.get('match'))

        if m.get('mcpServerInfo') is not None:
            temp_model = main_models.HttpRouteMcpServerInfo()
            self.mcp_server_info = temp_model.from_map(m.get('mcpServerInfo'))

        if m.get('name') is not None:
            self.name = m.get('name')

        self.policy_configs = []
        if m.get('policyConfigs') is not None:
            for k1 in m.get('policyConfigs'):
                temp_model = main_models.HttpApiPolicyConfigs()
                self.policy_configs.append(temp_model.from_map(k1))

        if m.get('policyRevision') is not None:
            self.policy_revision = m.get('policyRevision')

        if m.get('routeId') is not None:
            self.route_id = m.get('routeId')

        if m.get('updateTimestamp') is not None:
            self.update_timestamp = m.get('updateTimestamp')

        return self

class HttpRouteMcpServerInfo(DaraModel):
    def __init__(
        self,
        create_from_type: str = None,
        import_instance_id: str = None,
        import_mcp_server_id: str = None,
        import_namespace: str = None,
        mcp_route_config: main_models.HttpRouteMcpServerInfoMcpRouteConfig = None,
        mcp_server_config: str = None,
    ):
        # The creation type.
        self.create_from_type = create_from_type
        # The Nacos instance ID.
        self.import_instance_id = import_instance_id
        # The Nacos MCP server ID.
        self.import_mcp_server_id = import_mcp_server_id
        # The Nacos namespace.
        self.import_namespace = import_namespace
        # The MCP route information.
        self.mcp_route_config = mcp_route_config
        # The MCP server metadata configuration.
        self.mcp_server_config = mcp_server_config

    def validate(self):
        if self.mcp_route_config:
            self.mcp_route_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_from_type is not None:
            result['createFromType'] = self.create_from_type

        if self.import_instance_id is not None:
            result['importInstanceId'] = self.import_instance_id

        if self.import_mcp_server_id is not None:
            result['importMcpServerId'] = self.import_mcp_server_id

        if self.import_namespace is not None:
            result['importNamespace'] = self.import_namespace

        if self.mcp_route_config is not None:
            result['mcpRouteConfig'] = self.mcp_route_config.to_map()

        if self.mcp_server_config is not None:
            result['mcpServerConfig'] = self.mcp_server_config

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createFromType') is not None:
            self.create_from_type = m.get('createFromType')

        if m.get('importInstanceId') is not None:
            self.import_instance_id = m.get('importInstanceId')

        if m.get('importMcpServerId') is not None:
            self.import_mcp_server_id = m.get('importMcpServerId')

        if m.get('importNamespace') is not None:
            self.import_namespace = m.get('importNamespace')

        if m.get('mcpRouteConfig') is not None:
            temp_model = main_models.HttpRouteMcpServerInfoMcpRouteConfig()
            self.mcp_route_config = temp_model.from_map(m.get('mcpRouteConfig'))

        if m.get('mcpServerConfig') is not None:
            self.mcp_server_config = m.get('mcpServerConfig')

        return self

class HttpRouteMcpServerInfoMcpRouteConfig(DaraModel):
    def __init__(
        self,
        exposed_uri_path: str = None,
        protocol: str = None,
    ):
        # The URI path exposed by the MCP route.
        self.exposed_uri_path = exposed_uri_path
        # The MCP protocol type.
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

        if self.protocol is not None:
            result['protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('exposedUriPath') is not None:
            self.exposed_uri_path = m.get('exposedUriPath')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        return self

class HttpRouteEnvironmentInfo(DaraModel):
    def __init__(
        self,
        alias: str = None,
        environment_id: str = None,
        gateway_info: main_models.HttpRouteEnvironmentInfoGatewayInfo = None,
        name: str = None,
        published_domains: List[main_models.HttpRouteEnvironmentInfoPublishedDomains] = None,
        sub_domains: List[main_models.HttpRouteEnvironmentInfoSubDomains] = None,
        sub_domains_published: bool = None,
    ):
        # The alias of the environment name.
        self.alias = alias
        # The environment ID.
        self.environment_id = environment_id
        # The gateway information.
        self.gateway_info = gateway_info
        # The environment name.
        self.name = name
        # The actually published domain names of the current route. This field is returned only for HTTP and WebSocket API routes. An empty array indicates that no domain names are published. If this field is not returned, it indicates that the information cannot be obtained.
        self.published_domains = published_domains
        # The list of default second-level domain names of the environment.
        self.sub_domains = sub_domains
        # Specifies whether to display only the successfully published default domain names of the environment. If set to true, the absence of a default domain name indicates that no default entry is currently published. If this field is not returned, the original semantics of environment candidate domain names apply.
        self.sub_domains_published = sub_domains_published

    def validate(self):
        if self.gateway_info:
            self.gateway_info.validate()
        if self.published_domains:
            for v1 in self.published_domains:
                 if v1:
                    v1.validate()
        if self.sub_domains:
            for v1 in self.sub_domains:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['alias'] = self.alias

        if self.environment_id is not None:
            result['environmentId'] = self.environment_id

        if self.gateway_info is not None:
            result['gatewayInfo'] = self.gateway_info.to_map()

        if self.name is not None:
            result['name'] = self.name

        result['publishedDomains'] = []
        if self.published_domains is not None:
            for k1 in self.published_domains:
                result['publishedDomains'].append(k1.to_map() if k1 else None)

        result['subDomains'] = []
        if self.sub_domains is not None:
            for k1 in self.sub_domains:
                result['subDomains'].append(k1.to_map() if k1 else None)

        if self.sub_domains_published is not None:
            result['subDomainsPublished'] = self.sub_domains_published

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alias') is not None:
            self.alias = m.get('alias')

        if m.get('environmentId') is not None:
            self.environment_id = m.get('environmentId')

        if m.get('gatewayInfo') is not None:
            temp_model = main_models.HttpRouteEnvironmentInfoGatewayInfo()
            self.gateway_info = temp_model.from_map(m.get('gatewayInfo'))

        if m.get('name') is not None:
            self.name = m.get('name')

        self.published_domains = []
        if m.get('publishedDomains') is not None:
            for k1 in m.get('publishedDomains'):
                temp_model = main_models.HttpRouteEnvironmentInfoPublishedDomains()
                self.published_domains.append(temp_model.from_map(k1))

        self.sub_domains = []
        if m.get('subDomains') is not None:
            for k1 in m.get('subDomains'):
                temp_model = main_models.HttpRouteEnvironmentInfoSubDomains()
                self.sub_domains.append(temp_model.from_map(k1))

        if m.get('subDomainsPublished') is not None:
            self.sub_domains_published = m.get('subDomainsPublished')

        return self

class HttpRouteEnvironmentInfoSubDomains(DaraModel):
    def __init__(
        self,
        domain_id: str = None,
        name: str = None,
        network_type: str = None,
        protocol: str = None,
    ):
        # The domain name ID.
        self.domain_id = domain_id
        # The domain name.
        self.name = name
        # The domain name access type.
        self.network_type = network_type
        # The domain name protocol.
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

class HttpRouteEnvironmentInfoPublishedDomains(DaraModel):
    def __init__(
        self,
        domain_id: str = None,
        name: str = None,
        network_type: str = None,
        protocol: str = None,
    ):
        # The domain name ID. This field is not returned when it cannot be mapped to an existing domain name record.
        self.domain_id = domain_id
        # The domain name.
        self.name = name
        # The network type. Valid values: Internet and Intranet. This field is returned only for the default domain names of the environment.
        self.network_type = network_type
        # The access protocol. Valid values: HTTP and HTTPS.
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

class HttpRouteEnvironmentInfoGatewayInfo(DaraModel):
    def __init__(
        self,
        gateway_edition: str = None,
        gateway_id: str = None,
        name: str = None,
    ):
        # The gateway instance edition. Valid values: Professional, Serverless, MultiTenantServerless, and Unknown.
        self.gateway_edition = gateway_edition
        # The gateway ID.
        self.gateway_id = gateway_id
        # The gateway name.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_edition is not None:
            result['gatewayEdition'] = self.gateway_edition

        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('gatewayEdition') is not None:
            self.gateway_edition = m.get('gatewayEdition')

        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class HttpRouteDomainInfos(DaraModel):
    def __init__(
        self,
        domain_id: str = None,
        name: str = None,
        protocol: str = None,
    ):
        # The domain name ID.
        self.domain_id = domain_id
        # The domain name.
        self.name = name
        # The domain name protocol.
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

class HttpRouteDfpConfig(DaraModel):
    def __init__(
        self,
        service_id: str = None,
    ):
        # The ExtProc gRPC service ID.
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

