# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class PaiDashboard(DaraModel):
    def __init__(
        self,
        dashboard_id: str = None,
        display_name: str = None,
        enable_public_ingest: bool = None,
        failure_reason: str = None,
        import_allowlist: List[str] = None,
        import_failure_reason: str = None,
        import_mount_summary: main_models.PaiDashboardImportMountSummary = None,
        import_mounts: List[main_models.PaiDashboardImportMount] = None,
        import_status: str = None,
        nas_data_source_id: str = None,
        nas_path: str = None,
        nas_uri: str = None,
        pod_resources: main_models.PaiDashboardPodResources = None,
        priority: int = None,
        private_ip: str = None,
        public_eip_id: str = None,
        public_gateway_id: str = None,
        public_gateway_type: str = None,
        public_ingest_endpoint: str = None,
        public_ingest_port: int = None,
        public_ingest_reason: str = None,
        public_ingest_status: str = None,
        public_ingest_url: str = None,
        public_port: int = None,
        quota_id: str = None,
        revision: int = None,
        sdk_port: int = None,
        sdk_service_name: str = None,
        security_group_id: str = None,
        status: str = None,
        v_switch_id: str = None,
        vpc_domain_ingest_url: str = None,
        vpc_id: str = None,
        vpc_ingest_url: str = None,
        web_port: int = None,
        web_url: str = None,
        workspace_id: str = None,
    ):
        # The ID of the managed Dashboard instance.
        self.dashboard_id = dashboard_id
        # The user-specified name of the instance.
        self.display_name = display_name
        # Specifies whether to request enabling public network write access. This does not mean that the public network endpoint is ready.
        self.enable_public_ingest = enable_public_ingest
        # The reason for the instance operation or resource preparation failure. This is returned only when a failure occurs.
        self.failure_reason = failure_reason
        # The server-side import path whitelist. Whitelist details are returned only by GetPaiDashboard. An empty array disables path import.
        self.import_allowlist = import_allowlist
        # The reason why the import configuration is incomplete or rolled back.
        self.import_failure_reason = import_failure_reason
        # The import mount summary, including the count, storage type, and publish status.
        self.import_mount_summary = import_mount_summary
        # The read-only mounts and container paths. Mount details are returned only by GetPaiDashboard.
        self.import_mounts = import_mounts
        # The import configuration status. A value of Published indicates that the configuration has been published to the workload.
        self.import_status = import_status
        # The ID of the NAS data source used for persistence in the workspace.
        self.nas_data_source_id = nas_data_source_id
        # The absolute subdirectory in NAS dedicated to the instance.
        self.nas_path = nas_path
        # The direct mount URI for the home directory. This is returned by GetPaiDashboard when URI direct mounting is used.
        self.nas_uri = nas_uri
        # The resource configuration for a single pod.
        self.pod_resources = pod_resources
        # The quota queue priority of the Dashboard. Valid values: 1 to 9. Default value: 9.
        self.priority = priority
        # The private IP address of the current instance in the user VPC. This may change when the pod is rebuilt.
        self.private_ip = private_ip
        # The ID of the elastic IP address (EIP) in NAT mode.
        self.public_eip_id = public_eip_id
        # The ID of the configured NAT gateway or public NLB.
        self.public_gateway_id = public_gateway_id
        # The public network access method, which can be NAT or NLB. Default value: NLB.
        self.public_gateway_type = public_gateway_type
        # The verified public network forwarding endpoint, which can be the public IP address of the NAT gateway or the NLB domain name. This is used for troubleshooting.
        self.public_ingest_endpoint = public_ingest_endpoint
        # The effective public network access port, including the automatically allocated port.
        self.public_ingest_port = public_ingest_port
        # The supplementary description of the public network write status, which can be used to troubleshoot the cause of the not-ready state.
        self.public_ingest_reason = public_ingest_reason
        # The public network write status. Valid values: Disabled, Pending, Invalid, and Ready.
        self.public_ingest_status = public_ingest_status
        # The full HTTPS URL for public network access. This is returned only when the public network listener, certificate, source restrictions, and routing are all ready.
        self.public_ingest_url = public_ingest_url
        # The requested public port in the configuration. A value of 0 indicates automatic allocation.
        self.public_port = public_port
        # The ID of the quota used by the instance.
        self.quota_id = quota_id
        # The configuration version of the instance. Obtain the latest value from the details before writing.
        self.revision = revision
        # The listening port of the Dashboard SDK container. Default value: 8197.
        self.sdk_port = sdk_port
        # The SDK service name. Default value: Dashboard SDK.
        self.sdk_service_name = sdk_service_name
        # The ID of the security group used by the instance.
        self.security_group_id = security_group_id
        # The current lifecycle status of the instance.
        self.status = status
        # The ID of the vSwitch used by the instance.
        self.v_switch_id = v_switch_id
        # The private DNS write URL for the Dashboard SDK. This is returned when the instance is running and the private DNS is ready, allowing SDKs in the user VPC to write data.
        self.vpc_domain_ingest_url = vpc_domain_ingest_url
        # The ID of the virtual private cloud (VPC) to which the instance belongs.
        self.vpc_id = vpc_id
        # The full HTTPS URL for VPC SDK write access.
        self.vpc_ingest_url = vpc_ingest_url
        # The backend port of the PAI web proxy, which is not exposed to training clients.
        self.web_port = web_port
        # The web URL that requires PAI logon and workspace authorization.
        self.web_url = web_url
        # The ID of the workspace to which the instance belongs.
        self.workspace_id = workspace_id

    def validate(self):
        if self.import_mount_summary:
            self.import_mount_summary.validate()
        if self.import_mounts:
            for v1 in self.import_mounts:
                 if v1:
                    v1.validate()
        if self.pod_resources:
            self.pod_resources.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dashboard_id is not None:
            result['DashboardId'] = self.dashboard_id

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.enable_public_ingest is not None:
            result['EnablePublicIngest'] = self.enable_public_ingest

        if self.failure_reason is not None:
            result['FailureReason'] = self.failure_reason

        if self.import_allowlist is not None:
            result['ImportAllowlist'] = self.import_allowlist

        if self.import_failure_reason is not None:
            result['ImportFailureReason'] = self.import_failure_reason

        if self.import_mount_summary is not None:
            result['ImportMountSummary'] = self.import_mount_summary.to_map()

        result['ImportMounts'] = []
        if self.import_mounts is not None:
            for k1 in self.import_mounts:
                result['ImportMounts'].append(k1.to_map() if k1 else None)

        if self.import_status is not None:
            result['ImportStatus'] = self.import_status

        if self.nas_data_source_id is not None:
            result['NasDataSourceId'] = self.nas_data_source_id

        if self.nas_path is not None:
            result['NasPath'] = self.nas_path

        if self.nas_uri is not None:
            result['NasUri'] = self.nas_uri

        if self.pod_resources is not None:
            result['PodResources'] = self.pod_resources.to_map()

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.private_ip is not None:
            result['PrivateIp'] = self.private_ip

        if self.public_eip_id is not None:
            result['PublicEipId'] = self.public_eip_id

        if self.public_gateway_id is not None:
            result['PublicGatewayId'] = self.public_gateway_id

        if self.public_gateway_type is not None:
            result['PublicGatewayType'] = self.public_gateway_type

        if self.public_ingest_endpoint is not None:
            result['PublicIngestEndpoint'] = self.public_ingest_endpoint

        if self.public_ingest_port is not None:
            result['PublicIngestPort'] = self.public_ingest_port

        if self.public_ingest_reason is not None:
            result['PublicIngestReason'] = self.public_ingest_reason

        if self.public_ingest_status is not None:
            result['PublicIngestStatus'] = self.public_ingest_status

        if self.public_ingest_url is not None:
            result['PublicIngestUrl'] = self.public_ingest_url

        if self.public_port is not None:
            result['PublicPort'] = self.public_port

        if self.quota_id is not None:
            result['QuotaId'] = self.quota_id

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.sdk_port is not None:
            result['SdkPort'] = self.sdk_port

        if self.sdk_service_name is not None:
            result['SdkServiceName'] = self.sdk_service_name

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.status is not None:
            result['Status'] = self.status

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_domain_ingest_url is not None:
            result['VpcDomainIngestUrl'] = self.vpc_domain_ingest_url

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vpc_ingest_url is not None:
            result['VpcIngestUrl'] = self.vpc_ingest_url

        if self.web_port is not None:
            result['WebPort'] = self.web_port

        if self.web_url is not None:
            result['WebUrl'] = self.web_url

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DashboardId') is not None:
            self.dashboard_id = m.get('DashboardId')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('EnablePublicIngest') is not None:
            self.enable_public_ingest = m.get('EnablePublicIngest')

        if m.get('FailureReason') is not None:
            self.failure_reason = m.get('FailureReason')

        if m.get('ImportAllowlist') is not None:
            self.import_allowlist = m.get('ImportAllowlist')

        if m.get('ImportFailureReason') is not None:
            self.import_failure_reason = m.get('ImportFailureReason')

        if m.get('ImportMountSummary') is not None:
            temp_model = main_models.PaiDashboardImportMountSummary()
            self.import_mount_summary = temp_model.from_map(m.get('ImportMountSummary'))

        self.import_mounts = []
        if m.get('ImportMounts') is not None:
            for k1 in m.get('ImportMounts'):
                temp_model = main_models.PaiDashboardImportMount()
                self.import_mounts.append(temp_model.from_map(k1))

        if m.get('ImportStatus') is not None:
            self.import_status = m.get('ImportStatus')

        if m.get('NasDataSourceId') is not None:
            self.nas_data_source_id = m.get('NasDataSourceId')

        if m.get('NasPath') is not None:
            self.nas_path = m.get('NasPath')

        if m.get('NasUri') is not None:
            self.nas_uri = m.get('NasUri')

        if m.get('PodResources') is not None:
            temp_model = main_models.PaiDashboardPodResources()
            self.pod_resources = temp_model.from_map(m.get('PodResources'))

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('PrivateIp') is not None:
            self.private_ip = m.get('PrivateIp')

        if m.get('PublicEipId') is not None:
            self.public_eip_id = m.get('PublicEipId')

        if m.get('PublicGatewayId') is not None:
            self.public_gateway_id = m.get('PublicGatewayId')

        if m.get('PublicGatewayType') is not None:
            self.public_gateway_type = m.get('PublicGatewayType')

        if m.get('PublicIngestEndpoint') is not None:
            self.public_ingest_endpoint = m.get('PublicIngestEndpoint')

        if m.get('PublicIngestPort') is not None:
            self.public_ingest_port = m.get('PublicIngestPort')

        if m.get('PublicIngestReason') is not None:
            self.public_ingest_reason = m.get('PublicIngestReason')

        if m.get('PublicIngestStatus') is not None:
            self.public_ingest_status = m.get('PublicIngestStatus')

        if m.get('PublicIngestUrl') is not None:
            self.public_ingest_url = m.get('PublicIngestUrl')

        if m.get('PublicPort') is not None:
            self.public_port = m.get('PublicPort')

        if m.get('QuotaId') is not None:
            self.quota_id = m.get('QuotaId')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('SdkPort') is not None:
            self.sdk_port = m.get('SdkPort')

        if m.get('SdkServiceName') is not None:
            self.sdk_service_name = m.get('SdkServiceName')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcDomainIngestUrl') is not None:
            self.vpc_domain_ingest_url = m.get('VpcDomainIngestUrl')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VpcIngestUrl') is not None:
            self.vpc_ingest_url = m.get('VpcIngestUrl')

        if m.get('WebPort') is not None:
            self.web_port = m.get('WebPort')

        if m.get('WebUrl') is not None:
            self.web_url = m.get('WebUrl')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

