# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class DetectHttpApiConflictsRequest(DaraModel):
    def __init__(
        self,
        rest_api_config: main_models.DetectHttpApiConflictsRequestRestApiConfig = None,
        route_id: str = None,
    ):
        # The conflict detection configuration before a REST API is published. When checking the current version, you can use gatewayId to specify the target gateway.
        self.rest_api_config = rest_api_config
        # The ID of the route to be checked. Specify this parameter when checking an HTTP or WebSocket route. The route must belong to the API specified by the httpApiId path parameter.
        self.route_id = route_id

    def validate(self):
        if self.rest_api_config:
            self.rest_api_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.rest_api_config is not None:
            result['restApiConfig'] = self.rest_api_config.to_map()

        if self.route_id is not None:
            result['routeId'] = self.route_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('restApiConfig') is not None:
            temp_model = main_models.DetectHttpApiConflictsRequestRestApiConfig()
            self.rest_api_config = temp_model.from_map(m.get('restApiConfig'))

        if m.get('routeId') is not None:
            self.route_id = m.get('routeId')

        return self

class DetectHttpApiConflictsRequestRestApiConfig(DaraModel):
    def __init__(
        self,
        backend_scene: str = None,
        custom_domain_ids: List[str] = None,
        environment_id: str = None,
        gateway_id: str = None,
        service_configs: List[main_models.DetectHttpApiConflictsRequestRestApiConfigServiceConfigs] = None,
    ):
        # The backend service scenario. For example, SingleService indicates a single service. Route conflict dry runs are performed based on route matching rules. You do not need to pass the backend service scenario.
        self.backend_scene = backend_scene
        # The list of custom domain name IDs. When using gatewayId for a dry run, you can omit this field. The server reads the domain name configuration saved for the API in the target environment.
        self.custom_domain_ids = custom_domain_ids
        # The environment ID. When checking the current version, use gatewayId to locate the default environment of the gateway. Specifying only this environmentId cannot locate the detection target.
        self.environment_id = environment_id
        # The ID of the target gateway instance. If only the gateway ID is provided, the server uses the only valid default environment of the gateway. If the default environment cannot be found or multiple default environments exist, the request fails.
        self.gateway_id = gateway_id
        # The list of backend service configurations. You do not need to specify this list for a conflict dry run, and the backend services of the API are not modified through this list.
        self.service_configs = service_configs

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
        if self.backend_scene is not None:
            result['backendScene'] = self.backend_scene

        if self.custom_domain_ids is not None:
            result['customDomainIds'] = self.custom_domain_ids

        if self.environment_id is not None:
            result['environmentId'] = self.environment_id

        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        result['serviceConfigs'] = []
        if self.service_configs is not None:
            for k1 in self.service_configs:
                result['serviceConfigs'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backendScene') is not None:
            self.backend_scene = m.get('backendScene')

        if m.get('customDomainIds') is not None:
            self.custom_domain_ids = m.get('customDomainIds')

        if m.get('environmentId') is not None:
            self.environment_id = m.get('environmentId')

        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        self.service_configs = []
        if m.get('serviceConfigs') is not None:
            for k1 in m.get('serviceConfigs'):
                temp_model = main_models.DetectHttpApiConflictsRequestRestApiConfigServiceConfigs()
                self.service_configs.append(temp_model.from_map(k1))

        return self

class DetectHttpApiConflictsRequestRestApiConfigServiceConfigs(DaraModel):
    def __init__(
        self,
        match: main_models.HttpApiBackendMatchConditions = None,
        port: int = None,
        protocol: str = None,
        service_id: str = None,
        version: str = None,
        weight: int = None,
    ):
        # The matching condition used to select the backend when traffic is distributed based on request content. For example, `{"default":true}` indicates that this backend is used when no other conditions are met.
        self.match = match
        # The port number of the backend service. Omit this parameter when the service uses a dynamic port.
        self.port = port
        # The protocol used to access the backend service. Valid values: HTTP and HTTPS.
        self.protocol = protocol
        # The ID of the backend service.
        self.service_id = service_id
        # The version identifier of the backend service.
        self.version = version
        # The weight of the service when traffic is distributed by ratio. Valid values: 1 to 100.
        self.weight = weight

    def validate(self):
        if self.match:
            self.match.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.match is not None:
            result['match'] = self.match.to_map()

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
        if m.get('match') is not None:
            temp_model = main_models.HttpApiBackendMatchConditions()
            self.match = temp_model.from_map(m.get('match'))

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

