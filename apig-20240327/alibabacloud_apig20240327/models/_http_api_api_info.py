# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class HttpApiApiInfo(DaraModel):
    def __init__(
        self,
        agent_protocols: List[str] = None,
        ai_protocols: List[str] = None,
        auth_config: main_models.AuthConfig = None,
        base_path: str = None,
        deploy_cnt_map: Dict[str, main_models.HttpApiApiInfoDeployCntMapValue] = None,
        deploy_configs: List[main_models.HttpApiDeployConfig] = None,
        description: str = None,
        enable_auth: bool = None,
        environments: List[main_models.HttpApiApiInfoEnvironments] = None,
        gateway_id: str = None,
        http_api_id: str = None,
        ingress_info: main_models.HttpApiApiInfoIngressInfo = None,
        model_category: str = None,
        name: str = None,
        protocols: List[str] = None,
        resource_group_id: str = None,
        type: str = None,
        version_info: main_models.HttpApiVersionInfo = None,
    ):
        # The list of agent protocols.
        self.agent_protocols = agent_protocols
        # The list of AI protocols.
        self.ai_protocols = ai_protocols
        # The authentication configuration.
        self.auth_config = auth_config
        # The base path of the API.
        self.base_path = base_path
        # The publishing status of API operations.
        self.deploy_cnt_map = deploy_cnt_map
        # The list of API deployment configurations.
        self.deploy_configs = deploy_configs
        # The description of the API.
        self.description = description
        # Specifies whether authentication is enabled.
        self.enable_auth = enable_auth
        # The publish environment context of the API.
        self.environments = environments
        # The ID of the gateway instance to which the API belongs.
        self.gateway_id = gateway_id
        # The ID of the HTTP API.
        self.http_api_id = http_api_id
        # The information about the HTTP Ingress API.
        self.ingress_info = ingress_info
        # The model category.
        self.model_category = model_category
        # The API name.
        self.name = name
        # The list of API protocols.
        self.protocols = protocols
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The API type.
        self.type = type
        # The versioning information of the API.
        self.version_info = version_info

    def validate(self):
        if self.auth_config:
            self.auth_config.validate()
        if self.deploy_cnt_map:
            for v1 in self.deploy_cnt_map.values():
                 if v1:
                    v1.validate()
        if self.deploy_configs:
            for v1 in self.deploy_configs:
                 if v1:
                    v1.validate()
        if self.environments:
            for v1 in self.environments:
                 if v1:
                    v1.validate()
        if self.ingress_info:
            self.ingress_info.validate()
        if self.version_info:
            self.version_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_protocols is not None:
            result['agentProtocols'] = self.agent_protocols

        if self.ai_protocols is not None:
            result['aiProtocols'] = self.ai_protocols

        if self.auth_config is not None:
            result['authConfig'] = self.auth_config.to_map()

        if self.base_path is not None:
            result['basePath'] = self.base_path

        result['deployCntMap'] = {}
        if self.deploy_cnt_map is not None:
            for k1, v1 in self.deploy_cnt_map.items():
                result['deployCntMap'][k1] = v1.to_map() if v1 else None

        result['deployConfigs'] = []
        if self.deploy_configs is not None:
            for k1 in self.deploy_configs:
                result['deployConfigs'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['description'] = self.description

        if self.enable_auth is not None:
            result['enableAuth'] = self.enable_auth

        result['environments'] = []
        if self.environments is not None:
            for k1 in self.environments:
                result['environments'].append(k1.to_map() if k1 else None)

        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.http_api_id is not None:
            result['httpApiId'] = self.http_api_id

        if self.ingress_info is not None:
            result['ingressInfo'] = self.ingress_info.to_map()

        if self.model_category is not None:
            result['modelCategory'] = self.model_category

        if self.name is not None:
            result['name'] = self.name

        if self.protocols is not None:
            result['protocols'] = self.protocols

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.type is not None:
            result['type'] = self.type

        if self.version_info is not None:
            result['versionInfo'] = self.version_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentProtocols') is not None:
            self.agent_protocols = m.get('agentProtocols')

        if m.get('aiProtocols') is not None:
            self.ai_protocols = m.get('aiProtocols')

        if m.get('authConfig') is not None:
            temp_model = main_models.AuthConfig()
            self.auth_config = temp_model.from_map(m.get('authConfig'))

        if m.get('basePath') is not None:
            self.base_path = m.get('basePath')

        self.deploy_cnt_map = {}
        if m.get('deployCntMap') is not None:
            for k1, v1 in m.get('deployCntMap').items():
                temp_model = main_models.HttpApiApiInfoDeployCntMapValue()
                self.deploy_cnt_map[k1] = temp_model.from_map(v1)

        self.deploy_configs = []
        if m.get('deployConfigs') is not None:
            for k1 in m.get('deployConfigs'):
                temp_model = main_models.HttpApiDeployConfig()
                self.deploy_configs.append(temp_model.from_map(k1))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('enableAuth') is not None:
            self.enable_auth = m.get('enableAuth')

        self.environments = []
        if m.get('environments') is not None:
            for k1 in m.get('environments'):
                temp_model = main_models.HttpApiApiInfoEnvironments()
                self.environments.append(temp_model.from_map(k1))

        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('httpApiId') is not None:
            self.http_api_id = m.get('httpApiId')

        if m.get('ingressInfo') is not None:
            temp_model = main_models.HttpApiApiInfoIngressInfo()
            self.ingress_info = temp_model.from_map(m.get('ingressInfo'))

        if m.get('modelCategory') is not None:
            self.model_category = m.get('modelCategory')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('protocols') is not None:
            self.protocols = m.get('protocols')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('versionInfo') is not None:
            temp_model = main_models.HttpApiVersionInfo()
            self.version_info = temp_model.from_map(m.get('versionInfo'))

        return self

class HttpApiApiInfoIngressInfo(DaraModel):
    def __init__(
        self,
        environment_info: main_models.HttpApiApiInfoIngressInfoEnvironmentInfo = None,
        ingress_class: str = None,
        k_8s_cluster_info: main_models.HttpApiApiInfoIngressInfoK8sClusterInfo = None,
        override_ingress_ip: bool = None,
        source_id: str = None,
        watch_namespace: str = None,
    ):
        # The environment context.
        self.environment_info = environment_info
        # The Ingress class to listen on.
        self.ingress_class = ingress_class
        # The Kubernetes cluster information.
        self.k_8s_cluster_info = k_8s_cluster_info
        # Specifies whether to update the address in the Ingress status.
        self.override_ingress_ip = override_ingress_ip
        # The source ID.
        self.source_id = source_id
        # The namespace to watch.
        self.watch_namespace = watch_namespace

    def validate(self):
        if self.environment_info:
            self.environment_info.validate()
        if self.k_8s_cluster_info:
            self.k_8s_cluster_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.environment_info is not None:
            result['environmentInfo'] = self.environment_info.to_map()

        if self.ingress_class is not None:
            result['ingressClass'] = self.ingress_class

        if self.k_8s_cluster_info is not None:
            result['k8sClusterInfo'] = self.k_8s_cluster_info.to_map()

        if self.override_ingress_ip is not None:
            result['overrideIngressIp'] = self.override_ingress_ip

        if self.source_id is not None:
            result['sourceId'] = self.source_id

        if self.watch_namespace is not None:
            result['watchNamespace'] = self.watch_namespace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('environmentInfo') is not None:
            temp_model = main_models.HttpApiApiInfoIngressInfoEnvironmentInfo()
            self.environment_info = temp_model.from_map(m.get('environmentInfo'))

        if m.get('ingressClass') is not None:
            self.ingress_class = m.get('ingressClass')

        if m.get('k8sClusterInfo') is not None:
            temp_model = main_models.HttpApiApiInfoIngressInfoK8sClusterInfo()
            self.k_8s_cluster_info = temp_model.from_map(m.get('k8sClusterInfo'))

        if m.get('overrideIngressIp') is not None:
            self.override_ingress_ip = m.get('overrideIngressIp')

        if m.get('sourceId') is not None:
            self.source_id = m.get('sourceId')

        if m.get('watchNamespace') is not None:
            self.watch_namespace = m.get('watchNamespace')

        return self

class HttpApiApiInfoIngressInfoK8sClusterInfo(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
    ):
        # The cluster ID.
        self.cluster_id = cluster_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['clusterId'] = self.cluster_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')

        return self

class HttpApiApiInfoIngressInfoEnvironmentInfo(DaraModel):
    def __init__(
        self,
        environment_id: str = None,
    ):
        # The environment ID.
        self.environment_id = environment_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.environment_id is not None:
            result['environmentId'] = self.environment_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('environmentId') is not None:
            self.environment_id = m.get('environmentId')

        return self

class HttpApiApiInfoEnvironments(DaraModel):
    def __init__(
        self,
        alias: str = None,
        api_instance_id: str = None,
        backend_scene: str = None,
        backend_type: str = None,
        current_revision_id: str = None,
        custom_domains: List[main_models.HttpApiDomainInfo] = None,
        deploy_error_message: str = None,
        deploy_status: str = None,
        environment_id: str = None,
        gateway_info: main_models.HttpApiApiInfoEnvironmentsGatewayInfo = None,
        name: str = None,
        published_domains: List[main_models.HttpApiApiInfoEnvironmentsPublishedDomains] = None,
        service_configs: List[main_models.HttpApiApiInfoEnvironmentsServiceConfigs] = None,
        sub_domains: List[main_models.HttpApiApiInfoEnvironmentsSubDomains] = None,
        sub_domains_published: bool = None,
    ):
        # The environment alias.
        self.alias = alias
        # The API deployment instance ID. This is returned only for REST APIs. Each deployment within the same gateway has a unique ID.
        self.api_instance_id = api_instance_id
        # The deployment scenario.
        self.backend_scene = backend_scene
        # The backend type.
        self.backend_type = backend_type
        # The ID of the API revision used in the current deployment. This parameter is not returned if no revision exists.
        self.current_revision_id = current_revision_id
        # The custom domain name information.
        self.custom_domains = custom_domains
        # The cause of the most recent deployment failure.
        self.deploy_error_message = deploy_error_message
        # The deployment status of the API in the current environment.
        self.deploy_status = deploy_status
        # The environment ID.
        self.environment_id = environment_id
        # The gateway instance information for the current environment.
        self.gateway_info = gateway_info
        # The environment name.
        self.name = name
        # The domain names actually published in the current deployment. An empty array indicates that no domain names are published. If this parameter is not returned, the domain names cannot be obtained.
        self.published_domains = published_domains
        # The existing service configuration.
        self.service_configs = service_configs
        # The list of default domain names for the environment.
        self.sub_domains = sub_domains
        # Specifies whether to display only the default domain names of the environment that are successfully published. If this parameter is set to true and no default domain name is returned, it indicates that no default entry is published. If this parameter is not returned, the original semantics of candidate domain names for the environment apply.
        self.sub_domains_published = sub_domains_published

    def validate(self):
        if self.custom_domains:
            for v1 in self.custom_domains:
                 if v1:
                    v1.validate()
        if self.gateway_info:
            self.gateway_info.validate()
        if self.published_domains:
            for v1 in self.published_domains:
                 if v1:
                    v1.validate()
        if self.service_configs:
            for v1 in self.service_configs:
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

        if self.api_instance_id is not None:
            result['apiInstanceId'] = self.api_instance_id

        if self.backend_scene is not None:
            result['backendScene'] = self.backend_scene

        if self.backend_type is not None:
            result['backendType'] = self.backend_type

        if self.current_revision_id is not None:
            result['currentRevisionId'] = self.current_revision_id

        result['customDomains'] = []
        if self.custom_domains is not None:
            for k1 in self.custom_domains:
                result['customDomains'].append(k1.to_map() if k1 else None)

        if self.deploy_error_message is not None:
            result['deployErrorMessage'] = self.deploy_error_message

        if self.deploy_status is not None:
            result['deployStatus'] = self.deploy_status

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

        result['serviceConfigs'] = []
        if self.service_configs is not None:
            for k1 in self.service_configs:
                result['serviceConfigs'].append(k1.to_map() if k1 else None)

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

        if m.get('apiInstanceId') is not None:
            self.api_instance_id = m.get('apiInstanceId')

        if m.get('backendScene') is not None:
            self.backend_scene = m.get('backendScene')

        if m.get('backendType') is not None:
            self.backend_type = m.get('backendType')

        if m.get('currentRevisionId') is not None:
            self.current_revision_id = m.get('currentRevisionId')

        self.custom_domains = []
        if m.get('customDomains') is not None:
            for k1 in m.get('customDomains'):
                temp_model = main_models.HttpApiDomainInfo()
                self.custom_domains.append(temp_model.from_map(k1))

        if m.get('deployErrorMessage') is not None:
            self.deploy_error_message = m.get('deployErrorMessage')

        if m.get('deployStatus') is not None:
            self.deploy_status = m.get('deployStatus')

        if m.get('environmentId') is not None:
            self.environment_id = m.get('environmentId')

        if m.get('gatewayInfo') is not None:
            temp_model = main_models.HttpApiApiInfoEnvironmentsGatewayInfo()
            self.gateway_info = temp_model.from_map(m.get('gatewayInfo'))

        if m.get('name') is not None:
            self.name = m.get('name')

        self.published_domains = []
        if m.get('publishedDomains') is not None:
            for k1 in m.get('publishedDomains'):
                temp_model = main_models.HttpApiApiInfoEnvironmentsPublishedDomains()
                self.published_domains.append(temp_model.from_map(k1))

        self.service_configs = []
        if m.get('serviceConfigs') is not None:
            for k1 in m.get('serviceConfigs'):
                temp_model = main_models.HttpApiApiInfoEnvironmentsServiceConfigs()
                self.service_configs.append(temp_model.from_map(k1))

        self.sub_domains = []
        if m.get('subDomains') is not None:
            for k1 in m.get('subDomains'):
                temp_model = main_models.HttpApiApiInfoEnvironmentsSubDomains()
                self.sub_domains.append(temp_model.from_map(k1))

        if m.get('subDomainsPublished') is not None:
            self.sub_domains_published = m.get('subDomainsPublished')

        return self

class HttpApiApiInfoEnvironmentsSubDomains(DaraModel):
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
        # The network type.
        self.network_type = network_type
        # The access protocol.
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

class HttpApiApiInfoEnvironmentsServiceConfigs(DaraModel):
    def __init__(
        self,
        gateway_service_id: str = None,
        match: main_models.HttpApiBackendMatchConditions = None,
        name: str = None,
        port: str = None,
        protocol: str = None,
        service_id: str = None,
        version: str = None,
        weight: int = None,
    ):
        # The service ID.
        self.gateway_service_id = gateway_service_id
        # The matching condition.
        self.match = match
        # The service name.
        self.name = name
        # The service port.
        self.port = port
        # The protocol.
        self.protocol = protocol
        # The service ID.
        self.service_id = service_id
        # The service version.
        self.version = version
        # The weight.
        self.weight = weight

    def validate(self):
        if self.match:
            self.match.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_service_id is not None:
            result['gatewayServiceId'] = self.gateway_service_id

        if self.match is not None:
            result['match'] = self.match.to_map()

        if self.name is not None:
            result['name'] = self.name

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
        if m.get('gatewayServiceId') is not None:
            self.gateway_service_id = m.get('gatewayServiceId')

        if m.get('match') is not None:
            temp_model = main_models.HttpApiBackendMatchConditions()
            self.match = temp_model.from_map(m.get('match'))

        if m.get('name') is not None:
            self.name = m.get('name')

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

class HttpApiApiInfoEnvironmentsPublishedDomains(DaraModel):
    def __init__(
        self,
        domain_id: str = None,
        name: str = None,
        network_type: str = None,
        protocol: str = None,
    ):
        # The domain name ID. This parameter is not returned if it cannot be mapped to an existing domain name record.
        self.domain_id = domain_id
        # The domain name.
        self.name = name
        # The network type. Valid values: Internet and Intranet. This parameter is returned only for the default domain name of the environment.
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

class HttpApiApiInfoEnvironmentsGatewayInfo(DaraModel):
    def __init__(
        self,
        gateway_edition: str = None,
        gateway_id: str = None,
        name: str = None,
    ):
        # The gateway instance edition. Valid values: Professional, Serverless, MultiTenantServerless, and Unknown.
        self.gateway_edition = gateway_edition
        # The gateway instance ID.
        self.gateway_id = gateway_id
        # The gateway instance name.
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

