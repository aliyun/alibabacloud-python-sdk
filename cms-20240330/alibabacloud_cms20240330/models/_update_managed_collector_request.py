# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UpdateManagedCollectorRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        collector_version: str = None,
        config_yaml: str = None,
        dry_run: bool = None,
        expected_version: int = None,
        protocols: List[str] = None,
        restore_previous: bool = None,
        telemetry: main_models.UpdateManagedCollectorRequestTelemetry = None,
        tls_secret_ref: str = None,
    ):
        # The idempotency token, which is required for create and update requests that are not dry runs. The token must be 1 to 64 printable ASCII characters in length. Use the original value when you retry the same request, and use a new value for different configuration changes.
        self.client_token = client_token
        # The open-source version number of the Collector. Valid values are returned by ListManagedCollectorRuntimeVersions in the current region. When you switch versions, submit the complete configYaml that matches the target version at the same time.
        self.collector_version = collector_version
        # The complete native YAML string used by this version of the Collector. The UTF-8 encoded string cannot exceed 256 KiB. The OTLP receiver protocols must be consistent with the selected protocols. The trace pipeline can reference the platform-injected otlp_grpc or arms exporter.
        self.config_yaml = config_yaml
        # Specifies whether to perform only a control plane dry run. If you set this parameter to true, only the dry run result is returned, and no instance is created or updated. If you set this parameter to false, the actual changes are processed. Default value: false.
        self.dry_run = dry_run
        # The instance revision number for concurrency validation. Call GetManagedCollector to obtain the collector.revision value and pass it as is. The update request is rejected if the revision does not match.
        self.expected_version = expected_version
        # The set of enabled OTLP receiver protocols. The set can include grpc and http, which correspond to ports 4317 and 4318, respectively.
        self.protocols = protocols
        # Specifies whether to restore the previous running configuration. If you set this parameter to true, do not submit new values for collectorVersion, configYaml, protocols, or tlsSecretRef at the same time. Default value: false.
        self.restore_previous = restore_previous
        # The configuration or result of delivering Collector self-monitoring logs and metrics to a customer Simple Log Service (SLS) project.
        self.telemetry = telemetry
        # The reference name of the authorized mutual TLS credentials for the OTLP receiver. Use a reference that can be resolved by the platform. Do not submit the certificate or private key content in this parameter.
        self.tls_secret_ref = tls_secret_ref

    def validate(self):
        if self.telemetry:
            self.telemetry.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.collector_version is not None:
            result['collectorVersion'] = self.collector_version

        if self.config_yaml is not None:
            result['configYaml'] = self.config_yaml

        if self.dry_run is not None:
            result['dryRun'] = self.dry_run

        if self.expected_version is not None:
            result['expectedVersion'] = self.expected_version

        if self.protocols is not None:
            result['protocols'] = self.protocols

        if self.restore_previous is not None:
            result['restorePrevious'] = self.restore_previous

        if self.telemetry is not None:
            result['telemetry'] = self.telemetry.to_map()

        if self.tls_secret_ref is not None:
            result['tlsSecretRef'] = self.tls_secret_ref

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('collectorVersion') is not None:
            self.collector_version = m.get('collectorVersion')

        if m.get('configYaml') is not None:
            self.config_yaml = m.get('configYaml')

        if m.get('dryRun') is not None:
            self.dry_run = m.get('dryRun')

        if m.get('expectedVersion') is not None:
            self.expected_version = m.get('expectedVersion')

        if m.get('protocols') is not None:
            self.protocols = m.get('protocols')

        if m.get('restorePrevious') is not None:
            self.restore_previous = m.get('restorePrevious')

        if m.get('telemetry') is not None:
            temp_model = main_models.UpdateManagedCollectorRequestTelemetry()
            self.telemetry = temp_model.from_map(m.get('telemetry'))

        if m.get('tlsSecretRef') is not None:
            self.tls_secret_ref = m.get('tlsSecretRef')

        return self

class UpdateManagedCollectorRequestTelemetry(DaraModel):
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
        # The region ID of the destination SLS project for self-monitoring. This value must be consistent with the actual region of the specified project.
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

