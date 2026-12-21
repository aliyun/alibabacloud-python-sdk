# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class CreateManagedCollectorRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        name: str = None,
        spec: main_models.CreateManagedCollectorRequestSpec = None,
        telemetry: main_models.CreateManagedCollectorRequestTelemetry = None,
    ):
        # The idempotency token. It is required for create and update requests that are not dry runs. The length must be 1 to 64 visible ASCII characters. Use the original value when retrying the same request, and use a new value for different configuration changes.
        self.client_token = client_token
        # Specifies whether to perform only a control plane dry run. Valid values:
        # - true: Returns only the dry run result without creating or updating the instance.
        # - false: Processes the actual changes.
        # Default value: false.
        self.dry_run = dry_run
        # The name of the managed Collector instance.
        self.name = name
        # The initial runtime version, complete native YAML, and customer network configuration of the instance.
        self.spec = spec
        # The configuration or result of delivering Collector self-monitoring logs and metrics to the customer Simple Log Service (SLS) project.
        self.telemetry = telemetry

    def validate(self):
        if self.spec:
            self.spec.validate()
        if self.telemetry:
            self.telemetry.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.dry_run is not None:
            result['dryRun'] = self.dry_run

        if self.name is not None:
            result['name'] = self.name

        if self.spec is not None:
            result['spec'] = self.spec.to_map()

        if self.telemetry is not None:
            result['telemetry'] = self.telemetry.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('dryRun') is not None:
            self.dry_run = m.get('dryRun')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('spec') is not None:
            temp_model = main_models.CreateManagedCollectorRequestSpec()
            self.spec = temp_model.from_map(m.get('spec'))

        if m.get('telemetry') is not None:
            temp_model = main_models.CreateManagedCollectorRequestTelemetry()
            self.telemetry = temp_model.from_map(m.get('telemetry'))

        return self

class CreateManagedCollectorRequestTelemetry(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        project: str = None,
        region_id: str = None,
    ):
        # Specifies whether to deliver Collector self-monitoring logs and metrics to the specified customer SLS project. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.enabled = enabled
        # The name of the destination SLS project for customer self-monitoring logs and metrics. When delivery is enabled, use an existing and authorized project under the current account.
        self.project = project
        # The region ID of the destination SLS project for self-monitoring. It must match the actual region of the specified project.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.project is not None:
            result['project'] = self.project

        if self.region_id is not None:
            result['regionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        return self

class CreateManagedCollectorRequestSpec(DaraModel):
    def __init__(
        self,
        collector_version: str = None,
        config_yaml: str = None,
        network: main_models.CreateManagedCollectorRequestSpecNetwork = None,
    ):
        # The open-source version number of the Collector. Valid values are returned by ListManagedCollectorRuntimeVersions in the current region. When switching versions, submit the complete configYaml that matches the target version at the same time.
        self.collector_version = collector_version
        # The complete native YAML string used by this version of the Collector. The UTF-8 encoded size must not exceed 256 KiB. The OTLP receiver protocol must match the selected protocols. The trace pipeline can reference the platform-injected otlp_grpc or arms exporter.
        self.config_yaml = config_yaml
        # The customer VPC, vSwitch, security group, OTLP receiving protocols, and TLS credential references used by the instance.
        self.network = network

    def validate(self):
        if self.network:
            self.network.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.collector_version is not None:
            result['collectorVersion'] = self.collector_version

        if self.config_yaml is not None:
            result['configYaml'] = self.config_yaml

        if self.network is not None:
            result['network'] = self.network.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('collectorVersion') is not None:
            self.collector_version = m.get('collectorVersion')

        if m.get('configYaml') is not None:
            self.config_yaml = m.get('configYaml')

        if m.get('network') is not None:
            temp_model = main_models.CreateManagedCollectorRequestSpecNetwork()
            self.network = temp_model.from_map(m.get('network'))

        return self

class CreateManagedCollectorRequestSpecNetwork(DaraModel):
    def __init__(
        self,
        protocols: List[str] = None,
        resource_profile: str = None,
        security_group_id: str = None,
        tls_secret_ref: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # The set of enabled OTLP receiving protocols. It can include grpc and http, which correspond to ports 4317 and 4318, respectively.
        self.protocols = protocols
        # The resource specifications for running the Collector. Currently, standard is supported. If omitted, the platform standard specifications are used.
        self.resource_profile = resource_profile
        # The ID of the security group in the customer VPC. It must belong to the specified vpcId, and the corresponding network rules must be configured based on the receiving protocols and access sources.
        self.security_group_id = security_group_id
        # The reference name of the authorized mutual TLS credentials for the OTLP receiver. Use a reference that can be resolved by the platform. Do not submit the certificate or private key content in this parameter.
        self.tls_secret_ref = tls_secret_ref
        # The ID of the vSwitch in the customer VPC, which is used to allocate the elastic network interface (ENI) address for accessing the customer network. It must belong to the specified vpcId.
        self.v_switch_id = v_switch_id
        # The ID of the customer VPC. It must belong to the same VPC as the vSwitch and security group, and the region must match the instance region.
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

