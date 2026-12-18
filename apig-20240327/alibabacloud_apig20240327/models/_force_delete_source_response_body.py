# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class ForceDeleteSourceResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ForceDeleteSourceResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The business status code. Ok is returned when the request is successful. When the preview is successful, you must also check data.blocker.
        self.code = code
        # The impact preview for a force delete. This field is empty when the confirmation is successful.
        self.data = data
        # The error message returned when the request fails. This field can be omitted when the request is successful.
        self.message = message
        # The request ID.
        self.request_id = request_id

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

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.ForceDeleteSourceResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ForceDeleteSourceResponseBodyData(DaraModel):
    def __init__(
        self,
        blocker: str = None,
        confirmation_token: str = None,
        remaining_sources: List[main_models.ForceDeleteSourceResponseBodyDataRemainingSources] = None,
        routes: List[main_models.ForceDeleteSourceResponseBodyDataRoutes] = None,
        services: List[main_models.ForceDeleteSourceResponseBodyDataServices] = None,
        source: main_models.ForceDeleteSourceResponseBodyDataSource = None,
        warning: str = None,
    ):
        # The business reason that prevents a force delete. The confirmation token is not returned when a blocker exists.
        self.blocker = blocker
        # The short-lived confirmation token for the user, source, and impact list.
        self.confirmation_token = confirmation_token
        # Other mounted ACK sources on the same gateway. A maximum of one item is returned for each cluster. You must verify whether these clusters can provide services with the same name, namespace, and port, and whether the backend instances are available.
        self.remaining_sources = remaining_sources
        # The routes or HTTP API publishing environments that reference the affected services, including saved or published backend references. The serviceIds field lists the IDs of the associated affected services.
        self.routes = routes
        # The gateway services to be verified, including services that have recorded references to the target source and Kubernetes services that may be affected in the same gateway. The referencesSource field indicates whether a reference to the target source is recorded.
        self.services = services
        # The target ACK source.
        self.source = source
        # The traffic interruption risks and the items to be verified by the user.
        self.warning = warning

    def validate(self):
        if self.remaining_sources:
            for v1 in self.remaining_sources:
                 if v1:
                    v1.validate()
        if self.routes:
            for v1 in self.routes:
                 if v1:
                    v1.validate()
        if self.services:
            for v1 in self.services:
                 if v1:
                    v1.validate()
        if self.source:
            self.source.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.blocker is not None:
            result['blocker'] = self.blocker

        if self.confirmation_token is not None:
            result['confirmationToken'] = self.confirmation_token

        result['remainingSources'] = []
        if self.remaining_sources is not None:
            for k1 in self.remaining_sources:
                result['remainingSources'].append(k1.to_map() if k1 else None)

        result['routes'] = []
        if self.routes is not None:
            for k1 in self.routes:
                result['routes'].append(k1.to_map() if k1 else None)

        result['services'] = []
        if self.services is not None:
            for k1 in self.services:
                result['services'].append(k1.to_map() if k1 else None)

        if self.source is not None:
            result['source'] = self.source.to_map()

        if self.warning is not None:
            result['warning'] = self.warning

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('blocker') is not None:
            self.blocker = m.get('blocker')

        if m.get('confirmationToken') is not None:
            self.confirmation_token = m.get('confirmationToken')

        self.remaining_sources = []
        if m.get('remainingSources') is not None:
            for k1 in m.get('remainingSources'):
                temp_model = main_models.ForceDeleteSourceResponseBodyDataRemainingSources()
                self.remaining_sources.append(temp_model.from_map(k1))

        self.routes = []
        if m.get('routes') is not None:
            for k1 in m.get('routes'):
                temp_model = main_models.ForceDeleteSourceResponseBodyDataRoutes()
                self.routes.append(temp_model.from_map(k1))

        self.services = []
        if m.get('services') is not None:
            for k1 in m.get('services'):
                temp_model = main_models.ForceDeleteSourceResponseBodyDataServices()
                self.services.append(temp_model.from_map(k1))

        if m.get('source') is not None:
            temp_model = main_models.ForceDeleteSourceResponseBodyDataSource()
            self.source = temp_model.from_map(m.get('source'))

        if m.get('warning') is not None:
            self.warning = m.get('warning')

        return self

class ForceDeleteSourceResponseBodyDataSource(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        name: str = None,
        source_id: str = None,
    ):
        # The ID of the ACK cluster to which the target service source belongs.
        self.cluster_id = cluster_id
        # The name of the target ACK service source in the gateway.
        self.name = name
        # The ID of the target ACK service source.
        self.source_id = source_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['clusterId'] = self.cluster_id

        if self.name is not None:
            result['name'] = self.name

        if self.source_id is not None:
            result['sourceId'] = self.source_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('sourceId') is not None:
            self.source_id = m.get('sourceId')

        return self

class ForceDeleteSourceResponseBodyDataServices(DaraModel):
    def __init__(
        self,
        name: str = None,
        namespace: str = None,
        ports: List[main_models.ForceDeleteSourceResponseBodyDataServicesPorts] = None,
        references_source: bool = None,
        service_id: str = None,
    ):
        # The name of the Kubernetes service.
        self.name = name
        # The namespace of the Kubernetes service.
        self.namespace = namespace
        # The list of ports listened to by the service.
        self.ports = ports
        # Indicates whether a reference to the target source is recorded. A value of false indicates that the service may be affected.
        self.references_source = references_source
        # The ID of the gateway service, which corresponds to the affected service to be verified.
        self.service_id = service_id

    def validate(self):
        if self.ports:
            for v1 in self.ports:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.namespace is not None:
            result['namespace'] = self.namespace

        result['ports'] = []
        if self.ports is not None:
            for k1 in self.ports:
                result['ports'].append(k1.to_map() if k1 else None)

        if self.references_source is not None:
            result['referencesSource'] = self.references_source

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        self.ports = []
        if m.get('ports') is not None:
            for k1 in m.get('ports'):
                temp_model = main_models.ForceDeleteSourceResponseBodyDataServicesPorts()
                self.ports.append(temp_model.from_map(k1))

        if m.get('referencesSource') is not None:
            self.references_source = m.get('referencesSource')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        return self

class ForceDeleteSourceResponseBodyDataServicesPorts(DaraModel):
    def __init__(
        self,
        name: str = None,
        port: int = None,
        protocol: str = None,
    ):
        # The name of the service port, such as http.
        self.name = name
        # The port number listened to by the service.
        self.port = port
        # The service protocol. Valid values: HTTP, HTTPS, TCP, UDP, GRPC, and DUBBO.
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

class ForceDeleteSourceResponseBodyDataRoutes(DaraModel):
    def __init__(
        self,
        deploy_status: str = None,
        environment_id: str = None,
        http_api_id: str = None,
        kind: str = None,
        name: str = None,
        route_id: str = None,
        service_ids: List[str] = None,
    ):
        # The deployment status. Valid values: NotDeployed, Deploying, Deployed, and DeployFailed.
        self.deploy_status = deploy_status
        # The ID of the environment where the route resides. This field is not returned when kind is GatewayRoute.
        self.environment_id = environment_id
        # The ID of the HTTP API to which the route belongs. This field is not returned when kind is GatewayRoute.
        self.http_api_id = http_api_id
        # The route type. Valid values: GatewayRoute, HttpApiRoute, HttpApiOperation, and HttpApiEnvironment.
        self.kind = kind
        # The name of the affected route.
        self.name = name
        # The ID of the affected route or HTTP API published route. The specific type is indicated by the kind field.
        self.route_id = route_id
        # The list of IDs of the affected services referenced by the route.
        self.service_ids = service_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deploy_status is not None:
            result['deployStatus'] = self.deploy_status

        if self.environment_id is not None:
            result['environmentId'] = self.environment_id

        if self.http_api_id is not None:
            result['httpApiId'] = self.http_api_id

        if self.kind is not None:
            result['kind'] = self.kind

        if self.name is not None:
            result['name'] = self.name

        if self.route_id is not None:
            result['routeId'] = self.route_id

        if self.service_ids is not None:
            result['serviceIds'] = self.service_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deployStatus') is not None:
            self.deploy_status = m.get('deployStatus')

        if m.get('environmentId') is not None:
            self.environment_id = m.get('environmentId')

        if m.get('httpApiId') is not None:
            self.http_api_id = m.get('httpApiId')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('routeId') is not None:
            self.route_id = m.get('routeId')

        if m.get('serviceIds') is not None:
            self.service_ids = m.get('serviceIds')

        return self

class ForceDeleteSourceResponseBodyDataRemainingSources(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        name: str = None,
        source_id: str = None,
    ):
        # The ID of the ACK cluster to which the target service source belongs.
        self.cluster_id = cluster_id
        # The name of the target ACK service source in the gateway.
        self.name = name
        # The ID of the target ACK service source.
        self.source_id = source_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['clusterId'] = self.cluster_id

        if self.name is not None:
            result['name'] = self.name

        if self.source_id is not None:
            result['sourceId'] = self.source_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('sourceId') is not None:
            self.source_id = m.get('sourceId')

        return self

