# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListManagedCollectorsResponseBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListManagedCollectorsResponseBodyItems] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The query results on the current page. To query the next page, use the nextToken value in the response.
        self.items = items
        # The actual page size used. If omitted or set to 0, the default value 20 is used. The maximum value is 100.
        self.max_results = max_results
        # The pagination token. Do not specify this parameter in the first request. For subsequent requests, use the nextToken value returned from the previous response. Make sure that the account, region, workspace, and filter conditions remain the same. An empty response indicates that no more pages exist. The example only demonstrates the encoding format. Do not manually construct the token for actual requests.
        self.next_token = next_token
        # The unique identifier of the request. This ID is used to locate server-side requests and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListManagedCollectorsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListManagedCollectorsResponseBodyItems(DaraModel):
    def __init__(
        self,
        arms_export_enabled: bool = None,
        collector_id: str = None,
        collector_version: str = None,
        config_yaml: str = None,
        endpoint: main_models.ListManagedCollectorsResponseBodyItemsEndpoint = None,
        last_change: main_models.ListManagedCollectorsResponseBodyItemsLastChange = None,
        name: str = None,
        network: main_models.ListManagedCollectorsResponseBodyItemsNetwork = None,
        region_id: str = None,
        revision: int = None,
        status: str = None,
        telemetry: main_models.ListManagedCollectorsResponseBodyItemsTelemetry = None,
        vpc_id: str = None,
        workspace: str = None,
    ):
        # Indicates whether the current active configuration references and enables the platform ARMS trace exporter. A value of true indicates that the exporter is enabled. A value of false indicates that the exporter is disabled. This value does not indicate whether the target workspace has successfully received and stored the data.
        self.arms_export_enabled = arms_export_enabled
        # The identity of the managed Collector instance. This value is returned by the create operation. Use the same instance identity for query, update, and delete operations.
        self.collector_id = collector_id
        # The open-source version number of the Collector. Valid values are returned by the ListManagedCollectorRuntimeVersions operation in the current region. When switching versions, submit the complete configYaml that matches the target version at the same time.
        self.collector_version = collector_version
        # The active native YAML configuration provided by the customer. This is returned only by the GetManagedCollector operation when includeConfig is set to true and an active configuration exists. List queries do not return the configuration content.
        self.config_yaml = config_yaml
        # The private access address, protocol ports, and TLS server name provided by the instance to the customer VPC.
        self.endpoint = endpoint
        # The accepted revision, processing result, and desensitized reason for the latest runtime configuration change.
        self.last_change = last_change
        # The name of the managed Collector instance.
        self.name = name
        # The customer VPC, vSwitch, security group, OTLP receiving protocols, and TLS credential references used by the instance.
        self.network = network
        # The Alibaba Cloud region ID.
        self.region_id = region_id
        # The instance revision number, which indicates the revision of instance changes accepted by the control plane. When updating the instance, pass the current value obtained from a query to expectedVersion.
        self.revision = revision
        # Instance status of the instance. Valid values: Creating, Running, Updating, Failed, Deleting, and Deleted. Instance status after an operation is accepted does not indicate that the asynchronous deployment or cleanup is complete.
        self.status = status
        # The configuration or result of delivering Collector self-monitoring logs and metrics to the customer Simple Log Service (SLS) project.
        self.telemetry = telemetry
        # The ID of the virtual private cloud (VPC). The VPC must be the same as the VPC to which the vSwitch and security group belong, and the region must be the same as the region of the instance.
        self.vpc_id = vpc_id
        # The name of the workspace. The workspace must exist in the current account and the requested region. To use the default workspace, set this parameter to default.
        self.workspace = workspace

    def validate(self):
        if self.endpoint:
            self.endpoint.validate()
        if self.last_change:
            self.last_change.validate()
        if self.network:
            self.network.validate()
        if self.telemetry:
            self.telemetry.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.arms_export_enabled is not None:
            result['armsExportEnabled'] = self.arms_export_enabled

        if self.collector_id is not None:
            result['collectorId'] = self.collector_id

        if self.collector_version is not None:
            result['collectorVersion'] = self.collector_version

        if self.config_yaml is not None:
            result['configYaml'] = self.config_yaml

        if self.endpoint is not None:
            result['endpoint'] = self.endpoint.to_map()

        if self.last_change is not None:
            result['lastChange'] = self.last_change.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.network is not None:
            result['network'] = self.network.to_map()

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.revision is not None:
            result['revision'] = self.revision

        if self.status is not None:
            result['status'] = self.status

        if self.telemetry is not None:
            result['telemetry'] = self.telemetry.to_map()

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('armsExportEnabled') is not None:
            self.arms_export_enabled = m.get('armsExportEnabled')

        if m.get('collectorId') is not None:
            self.collector_id = m.get('collectorId')

        if m.get('collectorVersion') is not None:
            self.collector_version = m.get('collectorVersion')

        if m.get('configYaml') is not None:
            self.config_yaml = m.get('configYaml')

        if m.get('endpoint') is not None:
            temp_model = main_models.ListManagedCollectorsResponseBodyItemsEndpoint()
            self.endpoint = temp_model.from_map(m.get('endpoint'))

        if m.get('lastChange') is not None:
            temp_model = main_models.ListManagedCollectorsResponseBodyItemsLastChange()
            self.last_change = temp_model.from_map(m.get('lastChange'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('network') is not None:
            temp_model = main_models.ListManagedCollectorsResponseBodyItemsNetwork()
            self.network = temp_model.from_map(m.get('network'))

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('telemetry') is not None:
            temp_model = main_models.ListManagedCollectorsResponseBodyItemsTelemetry()
            self.telemetry = temp_model.from_map(m.get('telemetry'))

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class ListManagedCollectorsResponseBodyItemsTelemetry(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        logs: main_models.ListManagedCollectorsResponseBodyItemsTelemetryLogs = None,
        metrics: main_models.ListManagedCollectorsResponseBodyItemsTelemetryMetrics = None,
        project: str = None,
        region_id: str = None,
    ):
        # Specifies whether to deliver Collector self-monitoring logs and metrics to the specified customer SLS project. A value of true indicates that the delivery is enabled. A value of false indicates that the delivery is disabled.
        self.enabled = enabled
        # The target storage, status, success time, and diagnostic reason for self-monitoring log delivery.
        self.logs = logs
        # The target storage, status, success time, and diagnostic reason for the delivery of monitoring metrics for self-monitoring.
        self.metrics = metrics
        # The name of the target SLS project for customer self-monitoring logs and metrics. When delivery is enabled, use an existing and authorized project under the current account.
        self.project = project
        # The region ID of the target SLS project for self-monitoring. This must match the actual region of the specified project.
        self.region_id = region_id

    def validate(self):
        if self.logs:
            self.logs.validate()
        if self.metrics:
            self.metrics.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.logs is not None:
            result['logs'] = self.logs.to_map()

        if self.metrics is not None:
            result['metrics'] = self.metrics.to_map()

        if self.project is not None:
            result['project'] = self.project

        if self.region_id is not None:
            result['regionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('logs') is not None:
            temp_model = main_models.ListManagedCollectorsResponseBodyItemsTelemetryLogs()
            self.logs = temp_model.from_map(m.get('logs'))

        if m.get('metrics') is not None:
            temp_model = main_models.ListManagedCollectorsResponseBodyItemsTelemetryMetrics()
            self.metrics = temp_model.from_map(m.get('metrics'))

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        return self

class ListManagedCollectorsResponseBodyItemsTelemetryMetrics(DaraModel):
    def __init__(
        self,
        delivery_status: str = None,
        last_delivered_at: str = None,
        reason: str = None,
        store: str = None,
    ):
        # The self-monitoring delivery status. Valid values: Disabled, Pending, Active, and Failed. The time of the latest successful delivery is separately indicated by lastDeliveredAt.
        self.delivery_status = delivery_status
        # The time when data was last successfully delivered, in UTC ISO 8601 format, such as 2026-12-10T02:00:00Z. This field can be empty if no successful delivery has been observed.
        self.last_delivered_at = last_delivered_at
        # The desensitized reason why self-monitoring delivery has not succeeded or failed. This field can be empty during normal delivery.
        self.reason = reason
        # The name of the target store maintained by the platform in the specified customer project. The store is a Logstore for logs and a MetricStore for metrics. The actual value returned prevails.
        self.store = store

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.delivery_status is not None:
            result['deliveryStatus'] = self.delivery_status

        if self.last_delivered_at is not None:
            result['lastDeliveredAt'] = self.last_delivered_at

        if self.reason is not None:
            result['reason'] = self.reason

        if self.store is not None:
            result['store'] = self.store

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deliveryStatus') is not None:
            self.delivery_status = m.get('deliveryStatus')

        if m.get('lastDeliveredAt') is not None:
            self.last_delivered_at = m.get('lastDeliveredAt')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        if m.get('store') is not None:
            self.store = m.get('store')

        return self

class ListManagedCollectorsResponseBodyItemsTelemetryLogs(DaraModel):
    def __init__(
        self,
        delivery_status: str = None,
        last_delivered_at: str = None,
        reason: str = None,
        store: str = None,
    ):
        # The self-monitoring delivery status. Valid values: Disabled, Pending, Active, and Failed. The time of the latest successful delivery is separately indicated by lastDeliveredAt.
        self.delivery_status = delivery_status
        # The time when data was last successfully delivered, in UTC ISO 8601 format, such as 2026-12-10T02:00:00Z. This field can be empty if no successful delivery has been observed.
        self.last_delivered_at = last_delivered_at
        # The desensitized reason why self-monitoring delivery has not succeeded or failed. This field can be empty during normal delivery.
        self.reason = reason
        # The name of the target store maintained by the platform in the specified customer project. The store is a Logstore for logs and a MetricStore for metrics. The actual value returned prevails.
        self.store = store

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.delivery_status is not None:
            result['deliveryStatus'] = self.delivery_status

        if self.last_delivered_at is not None:
            result['lastDeliveredAt'] = self.last_delivered_at

        if self.reason is not None:
            result['reason'] = self.reason

        if self.store is not None:
            result['store'] = self.store

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deliveryStatus') is not None:
            self.delivery_status = m.get('deliveryStatus')

        if m.get('lastDeliveredAt') is not None:
            self.last_delivered_at = m.get('lastDeliveredAt')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        if m.get('store') is not None:
            self.store = m.get('store')

        return self

class ListManagedCollectorsResponseBodyItemsNetwork(DaraModel):
    def __init__(
        self,
        protocols: List[str] = None,
        resource_profile: str = None,
        security_group_id: str = None,
        tls_secret_ref: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # The set of enabled OTLP receiving protocols. Valid values include grpc and http, which correspond to ports 4317 and 4318, respectively.
        self.protocols = protocols
        # The resource profile for running the Collector. Currently, only standard is supported. If omitted, the platform standard profile is used.
        self.resource_profile = resource_profile
        # The ID of the security group in the customer VPC. It must belong to the specified vpcId and have appropriate network rules configured based on the receiving protocols and access sources.
        self.security_group_id = security_group_id
        # The reference name of the authorized mutual TLS credentials for the OTLP receiver. Use a reference that can be resolved by the platform. Do not submit the certificate or private key content in this parameter.
        self.tls_secret_ref = tls_secret_ref
        # The ID of the vSwitch in the customer VPC. This vSwitch is used to allocate network interface addresses for accessing the customer network. It must belong to the specified vpcId.
        self.v_switch_id = v_switch_id
        # The ID of the virtual private cloud (VPC). The VPC must be the same as the VPC to which the vSwitch and security group belong, and the region must be the same as the region of the instance.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.protocols is not None:
            result['protocols'] = self.protocols

        if self.resource_profile is not None:
            result['resourceProfile'] = self.resource_profile

        if self.security_group_id is not None:
            result['securityGroupId'] = self.security_group_id

        if self.tls_secret_ref is not None:
            result['tlsSecretRef'] = self.tls_secret_ref

        if self.v_switch_id is not None:
            result['vSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('protocols') is not None:
            self.protocols = m.get('protocols')

        if m.get('resourceProfile') is not None:
            self.resource_profile = m.get('resourceProfile')

        if m.get('securityGroupId') is not None:
            self.security_group_id = m.get('securityGroupId')

        if m.get('tlsSecretRef') is not None:
            self.tls_secret_ref = m.get('tlsSecretRef')

        if m.get('vSwitchId') is not None:
            self.v_switch_id = m.get('vSwitchId')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        return self

class ListManagedCollectorsResponseBodyItemsLastChange(DaraModel):
    def __init__(
        self,
        reason: str = None,
        result: str = None,
        revision: int = None,
    ):
        # The reason for the result or the desensitized diagnostic information. This field can be empty if no diagnostic reason is available.
        self.reason = reason
        # The result of the latest runtime configuration change. Valid values: Pending, Succeeded, and Failed. If the instance has rolled back to the previous version and continues to run, the result of the failed change remains Failed.
        self.result = result
        # The instance revision number, which indicates the revision of instance changes accepted by the control plane. When updating the instance, pass the current value obtained from a query to expectedVersion.
        self.revision = revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.reason is not None:
            result['reason'] = self.reason

        if self.result is not None:
            result['result'] = self.result

        if self.revision is not None:
            result['revision'] = self.revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('reason') is not None:
            self.reason = m.get('reason')

        if m.get('result') is not None:
            self.result = m.get('result')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        return self

class ListManagedCollectorsResponseBodyItemsEndpoint(DaraModel):
    def __init__(
        self,
        host: str = None,
        ports: Dict[str, int] = None,
        tls_server_name: str = None,
    ):
        # The private OTLP access address of the instance, which can be a private IP address or a domain name. The client uses this value and the protocol ports in ports to establish a connection. The actual address is subject to the value returned by the instance.
        self.host = host
        # The mapping from enabled OTLP protocols to TCP port numbers. The grpc protocol corresponds to port 4317, and the http protocol corresponds to port 4318.
        self.ports = ports
        # The server name used by the client to validate the TLS certificate of the receiver. This is used in conjunction with the private access address.
        self.tls_server_name = tls_server_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.host is not None:
            result['host'] = self.host

        if self.ports is not None:
            result['ports'] = self.ports

        if self.tls_server_name is not None:
            result['tlsServerName'] = self.tls_server_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('host') is not None:
            self.host = m.get('host')

        if m.get('ports') is not None:
            self.ports = m.get('ports')

        if m.get('tlsServerName') is not None:
            self.tls_server_name = m.get('tlsServerName')

        return self

