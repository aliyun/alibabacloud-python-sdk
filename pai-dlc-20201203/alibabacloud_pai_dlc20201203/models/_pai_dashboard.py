# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class PaiDashboard(DaraModel):
    def __init__(
        self,
        creation_time: str = None,
        creator_id: str = None,
        dashboard_id: str = None,
        display_name: str = None,
        enable_public_ingest: bool = None,
        failure_reason: str = None,
        import_allowlist: List[str] = None,
        import_failure_reason: str = None,
        import_mount_summary: main_models.PaiDashboardImportMountSummary = None,
        import_mounts: List[main_models.PaiDashboardImportMount] = None,
        import_status: str = None,
        modified_time: str = None,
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
        # 实例创建时间，采用 RFC 3339 格式
        self.creation_time = creation_time
        # 实例创建人的用户 ID
        self.creator_id = creator_id
        # 托管 Dashboard 实例 ID
        self.dashboard_id = dashboard_id
        # 用户指定的实例名称
        self.display_name = display_name
        # 是否申请开启公网写入；不等同于公网入口已就绪
        self.enable_public_ingest = enable_public_ingest
        # 实例操作或资源准备失败的原因，有失败时返回
        self.failure_reason = failure_reason
        # 仅 GetPaiDashboard 返回白名单明细。空数组关闭路径导入。
        self.import_allowlist = import_allowlist
        self.import_failure_reason = import_failure_reason
        # 包含数量、存储类型和发布状态。
        self.import_mount_summary = import_mount_summary
        # 仅 GetPaiDashboard 返回挂载明细。
        self.import_mounts = import_mounts
        # Published 表示配置已向工作负载发布。
        self.import_status = import_status
        # 列表中的实例记录更新时间，采用 RFC 3339 格式
        self.modified_time = modified_time
        # 工作空间内用于持久化的 NAS 数据源 ID
        self.nas_data_source_id = nas_data_source_id
        # NAS 内专供该实例使用的绝对子目录
        self.nas_path = nas_path
        # 主目录使用 URI 直挂时，由 GetPaiDashboard 返回。
        self.nas_uri = nas_uri
        # 单个 Pod 的资源配置
        self.pod_resources = pod_resources
        # Dashboard 的 Quota 队列优先级，取值 1–9。未设置的实例使用 9。
        self.priority = priority
        # 当前实例用户 VPC 网卡 IP，可随 Pod 重建变化
        self.private_ip = private_ip
        # NAT 模式下的弹性公网 IP ID
        self.public_eip_id = public_eip_id
        # 配置的 NAT 网关或公网 NLB ID
        self.public_gateway_id = public_gateway_id
        # 公网接入方式 NAT 或 NLB，未配置时默认为 NLB
        self.public_gateway_type = public_gateway_type
        # 已验证的公网转发地址：NAT 公网 IP 或 NLB 域名，供排查使用
        self.public_ingest_endpoint = public_ingest_endpoint
        # 已生效的实际公网访问端口，包含自动分配结果
        self.public_ingest_port = public_ingest_port
        # 公网写入状态的补充说明，可用于定位未就绪原因
        self.public_ingest_reason = public_ingest_reason
        # 公网写入状态：Disabled、Pending、Invalid 或 Ready
        self.public_ingest_status = public_ingest_status
        # 仅当公网监听、证书、来源限制和路由均就绪时返回完整 HTTPS 地址
        self.public_ingest_url = public_ingest_url
        # 配置中要求的公网端口，0 表示自动分配
        self.public_port = public_port
        # 实例使用的 quota ID
        self.quota_id = quota_id
        # 实例配置版本，写入前从详情获取最新值
        self.revision = revision
        # Dashboard SDK 容器监听端口，默认 8197
        self.sdk_port = sdk_port
        # SDK 服务名称，默认 Dashboard SDK
        self.sdk_service_name = sdk_service_name
        # 实例使用的安全组 ID
        self.security_group_id = security_group_id
        # 实例当前的生命周期状态
        self.status = status
        # 实例使用的交换机 ID
        self.v_switch_id = v_switch_id
        # 实例运行且私网 DNS 就绪时返回，供用户 VPC 内的 SDK 写入数据。
        self.vpc_domain_ingest_url = vpc_domain_ingest_url
        # 实例所属专有网络 ID
        self.vpc_id = vpc_id
        # VPC SDK 写入的完整 HTTPS 地址
        self.vpc_ingest_url = vpc_ingest_url
        # PAI 网页代理的后端端口，不对训练客户端暴露
        self.web_port = web_port
        # 需要 PAI 登录和工作空间授权的网页地址
        self.web_url = web_url
        # 实例所属工作空间 ID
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
        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.creator_id is not None:
            result['CreatorId'] = self.creator_id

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

        if self.modified_time is not None:
            result['ModifiedTime'] = self.modified_time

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
        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('CreatorId') is not None:
            self.creator_id = m.get('CreatorId')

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

        if m.get('ModifiedTime') is not None:
            self.modified_time = m.get('ModifiedTime')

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

