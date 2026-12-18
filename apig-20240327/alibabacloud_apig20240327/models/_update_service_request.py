# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class UpdateServiceRequest(DaraModel):
    def __init__(
        self,
        addresses: List[str] = None,
        agent_service_config: main_models.AgentServiceConfig = None,
        ai_service_config: main_models.AiServiceConfig = None,
        api_key_index_to_remove: int = None,
        api_key_references_to_add: List[str] = None,
        api_keys_to_add: List[str] = None,
        dns_servers: List[str] = None,
        expected_config_revision: str = None,
        health_check_config: main_models.UpdateServiceRequestHealthCheckConfig = None,
        healthy_panic_threshold: float = None,
        model_provider_id: str = None,
        outlier_detection_config: main_models.UpdateServiceRequestOutlierDetectionConfig = None,
        ports: List[main_models.UpdateServiceRequestPorts] = None,
        protocol: str = None,
        use_socks_5proxy: bool = None,
    ):
        # The list of domain names or static addresses.
        self.addresses = addresses
        # The agent service configuration.
        self.agent_service_config = agent_service_config
        # The configuration information of the AI service.
        self.ai_service_config = ai_service_config
        # The index of the custom upstream API key to remove from the current configuration. The index starts from 1. You must pass expectedConfigRevision. The order of the remaining keys is retained, and at least one key must be retained.
        self.api_key_index_to_remove = api_key_index_to_remove
        # The list of Key Management Service (KMS) reference names to append. This parameter is only available in Reference mode. The KMS content is not read.
        self.api_key_references_to_add = api_key_references_to_add
        # The list of API keys to append. This parameter is only available in the Custom API Key mode for AI services. It must be used with fully masked apiKeys or omitted apiKeys. Existing keys are not read or returned.
        self.api_keys_to_add = api_keys_to_add
        # The DNS server addresses.
        self.dns_servers = dns_servers
        # The conditional update version for AI services. If this parameter is not passed, it is compatible with legacy calls. If the version changes, Conflict.ServiceConfigurationChanged is returned.
        self.expected_config_revision = expected_config_revision
        # The health check configuration of the service.
        self.health_check_config = health_check_config
        # The panic threshold for health checks. When the proportion of healthy nodes is higher than this threshold, requests are sent only to healthy nodes. When the proportion is lower than or equal to this threshold, health checks are effectively disabled, and requests are sent to all nodes.
        self.healthy_panic_threshold = healthy_panic_threshold
        # The ID of the model provider.
        self.model_provider_id = model_provider_id
        # The parameter settings for passive health checks.
        self.outlier_detection_config = outlier_detection_config
        # The list of ports listened to by the service.
        self.ports = ports
        # The protocol type of the service, such as HTTP.
        self.protocol = protocol
        # Specifies whether to access backend services through a VPC. If omitted, the original setting is retained.
        self.use_socks_5proxy = use_socks_5proxy

    def validate(self):
        if self.agent_service_config:
            self.agent_service_config.validate()
        if self.ai_service_config:
            self.ai_service_config.validate()
        if self.health_check_config:
            self.health_check_config.validate()
        if self.outlier_detection_config:
            self.outlier_detection_config.validate()
        if self.ports:
            for v1 in self.ports:
                 if v1:
                    v1.validate()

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

        if self.api_key_index_to_remove is not None:
            result['apiKeyIndexToRemove'] = self.api_key_index_to_remove

        if self.api_key_references_to_add is not None:
            result['apiKeyReferencesToAdd'] = self.api_key_references_to_add

        if self.api_keys_to_add is not None:
            result['apiKeysToAdd'] = self.api_keys_to_add

        if self.dns_servers is not None:
            result['dnsServers'] = self.dns_servers

        if self.expected_config_revision is not None:
            result['expectedConfigRevision'] = self.expected_config_revision

        if self.health_check_config is not None:
            result['healthCheckConfig'] = self.health_check_config.to_map()

        if self.healthy_panic_threshold is not None:
            result['healthyPanicThreshold'] = self.healthy_panic_threshold

        if self.model_provider_id is not None:
            result['modelProviderId'] = self.model_provider_id

        if self.outlier_detection_config is not None:
            result['outlierDetectionConfig'] = self.outlier_detection_config.to_map()

        result['ports'] = []
        if self.ports is not None:
            for k1 in self.ports:
                result['ports'].append(k1.to_map() if k1 else None)

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.use_socks_5proxy is not None:
            result['useSocks5Proxy'] = self.use_socks_5proxy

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

        if m.get('apiKeyIndexToRemove') is not None:
            self.api_key_index_to_remove = m.get('apiKeyIndexToRemove')

        if m.get('apiKeyReferencesToAdd') is not None:
            self.api_key_references_to_add = m.get('apiKeyReferencesToAdd')

        if m.get('apiKeysToAdd') is not None:
            self.api_keys_to_add = m.get('apiKeysToAdd')

        if m.get('dnsServers') is not None:
            self.dns_servers = m.get('dnsServers')

        if m.get('expectedConfigRevision') is not None:
            self.expected_config_revision = m.get('expectedConfigRevision')

        if m.get('healthCheckConfig') is not None:
            temp_model = main_models.UpdateServiceRequestHealthCheckConfig()
            self.health_check_config = temp_model.from_map(m.get('healthCheckConfig'))

        if m.get('healthyPanicThreshold') is not None:
            self.healthy_panic_threshold = m.get('healthyPanicThreshold')

        if m.get('modelProviderId') is not None:
            self.model_provider_id = m.get('modelProviderId')

        if m.get('outlierDetectionConfig') is not None:
            temp_model = main_models.UpdateServiceRequestOutlierDetectionConfig()
            self.outlier_detection_config = temp_model.from_map(m.get('outlierDetectionConfig'))

        self.ports = []
        if m.get('ports') is not None:
            for k1 in m.get('ports'):
                temp_model = main_models.UpdateServiceRequestPorts()
                self.ports.append(temp_model.from_map(k1))

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('useSocks5Proxy') is not None:
            self.use_socks_5proxy = m.get('useSocks5Proxy')

        return self

class UpdateServiceRequestPorts(DaraModel):
    def __init__(
        self,
        name: str = None,
        port: int = None,
        protocol: str = None,
    ):
        # The name of the service port.
        self.name = name
        # The port number listened to by the service.
        self.port = port
        # The protocol used by the port, such as TCP or UDP.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.port is not None:
            result['port'] = self.port

        if self.protocol is not None:
            result['protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('port') is not None:
            self.port = m.get('port')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        return self

class UpdateServiceRequestOutlierDetectionConfig(DaraModel):
    def __init__(
        self,
        base_ejection_time: int = None,
        enable: bool = None,
        failure_percentage_minimum_hosts: int = None,
        failure_percentage_threshold: int = None,
        interval: int = None,
    ):
        # The initial isolation duration after a node is ejected, such as 30 seconds. The isolation time is calculated as k * base_ejection_time, where the initial value of k is 1. The isolation time is extended each time the node is ejected by incrementing k by 1. If consecutive health checks are normal, the isolation time is gradually reduced by decrementing k by 1.
        self.base_ejection_time = base_ejection_time
        # Specifies whether to enable outlier detection.
        self.enable = enable
        # The panic threshold.
        # 
        # When the proportion of healthy nodes in the service is greater than the panic threshold, health checks take effect normally, and requests are sent only to healthy nodes, not to ejected nodes.
        # When the proportion of healthy nodes in the service is less than or equal to the panic threshold, health checks are effectively disabled, and requests are sent to all nodes, including ejected nodes.
        self.failure_percentage_minimum_hosts = failure_percentage_minimum_hosts
        # The failure percentage threshold. When the proportion of failed requests for a node reaches this threshold, the system triggers the ejection mechanism for the node.
        self.failure_percentage_threshold = failure_percentage_threshold
        # The interval for outlier detection. Unit: seconds.
        self.interval = interval

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.base_ejection_time is not None:
            result['baseEjectionTime'] = self.base_ejection_time

        if self.enable is not None:
            result['enable'] = self.enable

        if self.failure_percentage_minimum_hosts is not None:
            result['failurePercentageMinimumHosts'] = self.failure_percentage_minimum_hosts

        if self.failure_percentage_threshold is not None:
            result['failurePercentageThreshold'] = self.failure_percentage_threshold

        if self.interval is not None:
            result['interval'] = self.interval

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('baseEjectionTime') is not None:
            self.base_ejection_time = m.get('baseEjectionTime')

        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('failurePercentageMinimumHosts') is not None:
            self.failure_percentage_minimum_hosts = m.get('failurePercentageMinimumHosts')

        if m.get('failurePercentageThreshold') is not None:
            self.failure_percentage_threshold = m.get('failurePercentageThreshold')

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        return self

class UpdateServiceRequestHealthCheckConfig(DaraModel):
    def __init__(
        self,
        enable: bool = None,
        expected_statuses: List[str] = None,
        healthy_threshold: int = None,
        http_host: str = None,
        http_path: str = None,
        interval: int = None,
        protocol: str = None,
        timeout: int = None,
        unhealthy_threshold: int = None,
    ):
        # Specifies whether to enable health checks for the service.
        self.enable = enable
        # The list of normal HTTP status codes returned in responses. This parameter is required when the protocol is HTTP.
        self.expected_statuses = expected_statuses
        # The healthy threshold for health checks.
        self.healthy_threshold = healthy_threshold
        # The domain name for health checks. This parameter is optional and can be configured when the protocol is HTTP.
        self.http_host = http_host
        # The request path for health checks. This parameter is required when the protocol is HTTP.
        self.http_path = http_path
        # The health check interval. Unit: seconds.
        self.interval = interval
        # The protocol used for health checks.
        self.protocol = protocol
        # The response timeout period for health checks. Unit: seconds.
        self.timeout = timeout
        # The unhealthy threshold for health checks.
        self.unhealthy_threshold = unhealthy_threshold

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable is not None:
            result['enable'] = self.enable

        if self.expected_statuses is not None:
            result['expectedStatuses'] = self.expected_statuses

        if self.healthy_threshold is not None:
            result['healthyThreshold'] = self.healthy_threshold

        if self.http_host is not None:
            result['httpHost'] = self.http_host

        if self.http_path is not None:
            result['httpPath'] = self.http_path

        if self.interval is not None:
            result['interval'] = self.interval

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.timeout is not None:
            result['timeout'] = self.timeout

        if self.unhealthy_threshold is not None:
            result['unhealthyThreshold'] = self.unhealthy_threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('expectedStatuses') is not None:
            self.expected_statuses = m.get('expectedStatuses')

        if m.get('healthyThreshold') is not None:
            self.healthy_threshold = m.get('healthyThreshold')

        if m.get('httpHost') is not None:
            self.http_host = m.get('httpHost')

        if m.get('httpPath') is not None:
            self.http_path = m.get('httpPath')

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('timeout') is not None:
            self.timeout = m.get('timeout')

        if m.get('unhealthyThreshold') is not None:
            self.unhealthy_threshold = m.get('unhealthyThreshold')

        return self

