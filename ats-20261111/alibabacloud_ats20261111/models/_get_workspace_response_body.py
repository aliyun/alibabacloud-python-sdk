# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetWorkspaceResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetWorkspaceResponseBodyData = None,
        request_id: str = None,
    ):
        # 本次操作返回的业务数据，字段含义见下级参数。
        # 
        # This parameter is required.
        self.data = data
        # 请求的唯一标识，可用于定位本次调用。
        # 
        # This parameter is required.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetWorkspaceResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetWorkspaceResponseBodyData(DaraModel):
    def __init__(
        self,
        capabilities: main_models.GetWorkspaceResponseBodyDataCapabilities = None,
        customer_vpc_id: str = None,
        customer_vpc_region: str = None,
        description: str = None,
        limits: main_models.GetWorkspaceResponseBodyDataLimits = None,
        name: str = None,
        private_network_setup: main_models.GetWorkspaceResponseBodyDataPrivateNetworkSetup = None,
        region_id: str = None,
        revision: str = None,
        test_network: main_models.GetWorkspaceResponseBodyDataTestNetwork = None,
        workspace_id: str = None,
    ):
        # 当前对象或工作空间支持的操作能力。
        # 
        # This parameter is required.
        self.capabilities = capabilities
        # 客户VPC ID。
        self.customer_vpc_id = customer_vpc_id
        # 客户VPC地域。
        self.customer_vpc_region = customer_vpc_region
        # 对该条目内容或用途的说明。
        self.description = description
        # 限制。
        # 
        # This parameter is required.
        self.limits = limits
        # 名称。
        # 
        # This parameter is required.
        self.name = name
        # 工作空间私网接入准备状态。
        self.private_network_setup = private_network_setup
        # 地域 ID。
        # 
        # This parameter is required.
        self.region_id = region_id
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 测试网络。
        self.test_network = test_network
        # 工作空间 ID。使用目标工作空间的标识，可从 ListWorkspaces 的返回结果获取。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        if self.capabilities:
            self.capabilities.validate()
        if self.limits:
            self.limits.validate()
        if self.private_network_setup:
            self.private_network_setup.validate()
        if self.test_network:
            self.test_network.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.capabilities is not None:
            result['Capabilities'] = self.capabilities.to_map()

        if self.customer_vpc_id is not None:
            result['CustomerVpcId'] = self.customer_vpc_id

        if self.customer_vpc_region is not None:
            result['CustomerVpcRegion'] = self.customer_vpc_region

        if self.description is not None:
            result['Description'] = self.description

        if self.limits is not None:
            result['Limits'] = self.limits.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.private_network_setup is not None:
            result['PrivateNetworkSetup'] = self.private_network_setup.to_map()

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.test_network is not None:
            result['TestNetwork'] = self.test_network.to_map()

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Capabilities') is not None:
            temp_model = main_models.GetWorkspaceResponseBodyDataCapabilities()
            self.capabilities = temp_model.from_map(m.get('Capabilities'))

        if m.get('CustomerVpcId') is not None:
            self.customer_vpc_id = m.get('CustomerVpcId')

        if m.get('CustomerVpcRegion') is not None:
            self.customer_vpc_region = m.get('CustomerVpcRegion')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Limits') is not None:
            temp_model = main_models.GetWorkspaceResponseBodyDataLimits()
            self.limits = temp_model.from_map(m.get('Limits'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PrivateNetworkSetup') is not None:
            temp_model = main_models.GetWorkspaceResponseBodyDataPrivateNetworkSetup()
            self.private_network_setup = temp_model.from_map(m.get('PrivateNetworkSetup'))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('TestNetwork') is not None:
            temp_model = main_models.GetWorkspaceResponseBodyDataTestNetwork()
            self.test_network = temp_model.from_map(m.get('TestNetwork'))

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class GetWorkspaceResponseBodyDataTestNetwork(DaraModel):
    def __init__(
        self,
        affected_tasks: List[main_models.GetWorkspaceResponseBodyDataTestNetworkAffectedTasks] = None,
        mode: str = None,
        probe_targets: List[main_models.GetWorkspaceResponseBodyDataTestNetworkProbeTargets] = None,
        ready_switch_ids: List[str] = None,
        revision: int = None,
        route_error: str = None,
        route_revision: int = None,
        route_state: str = None,
        security_group_ids: List[str] = None,
        switches: List[main_models.GetWorkspaceResponseBodyDataTestNetworkSwitches] = None,
        verified_route_revision: int = None,
    ):
        # 受影响的任务列表。
        self.affected_tasks = affected_tasks
        # 模式。
        # 
        # This parameter is required.
        self.mode = mode
        # 探测目标列表。
        self.probe_targets = probe_targets
        # 就绪交换机 ID 列表。
        # 
        # This parameter is required.
        self.ready_switch_ids = ready_switch_ids
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 路由错误。
        self.route_error = route_error
        # 路由修订版本。
        # 
        # This parameter is required.
        self.route_revision = route_revision
        # 路由状态。
        # 
        # This parameter is required.
        self.route_state = route_state
        # 安全分组 ID 列表。
        # 
        # This parameter is required.
        self.security_group_ids = security_group_ids
        # 交换机列表。
        # 
        # This parameter is required.
        self.switches = switches
        # 已验证路由修订版本。
        # 
        # This parameter is required.
        self.verified_route_revision = verified_route_revision

    def validate(self):
        if self.affected_tasks:
            for v1 in self.affected_tasks:
                 if v1:
                    v1.validate()
        if self.probe_targets:
            for v1 in self.probe_targets:
                 if v1:
                    v1.validate()
        if self.switches:
            for v1 in self.switches:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AffectedTasks'] = []
        if self.affected_tasks is not None:
            for k1 in self.affected_tasks:
                result['AffectedTasks'].append(k1.to_map() if k1 else None)

        if self.mode is not None:
            result['Mode'] = self.mode

        result['ProbeTargets'] = []
        if self.probe_targets is not None:
            for k1 in self.probe_targets:
                result['ProbeTargets'].append(k1.to_map() if k1 else None)

        if self.ready_switch_ids is not None:
            result['ReadySwitchIds'] = self.ready_switch_ids

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.route_error is not None:
            result['RouteError'] = self.route_error

        if self.route_revision is not None:
            result['RouteRevision'] = self.route_revision

        if self.route_state is not None:
            result['RouteState'] = self.route_state

        if self.security_group_ids is not None:
            result['SecurityGroupIds'] = self.security_group_ids

        result['Switches'] = []
        if self.switches is not None:
            for k1 in self.switches:
                result['Switches'].append(k1.to_map() if k1 else None)

        if self.verified_route_revision is not None:
            result['VerifiedRouteRevision'] = self.verified_route_revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.affected_tasks = []
        if m.get('AffectedTasks') is not None:
            for k1 in m.get('AffectedTasks'):
                temp_model = main_models.GetWorkspaceResponseBodyDataTestNetworkAffectedTasks()
                self.affected_tasks.append(temp_model.from_map(k1))

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        self.probe_targets = []
        if m.get('ProbeTargets') is not None:
            for k1 in m.get('ProbeTargets'):
                temp_model = main_models.GetWorkspaceResponseBodyDataTestNetworkProbeTargets()
                self.probe_targets.append(temp_model.from_map(k1))

        if m.get('ReadySwitchIds') is not None:
            self.ready_switch_ids = m.get('ReadySwitchIds')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('RouteError') is not None:
            self.route_error = m.get('RouteError')

        if m.get('RouteRevision') is not None:
            self.route_revision = m.get('RouteRevision')

        if m.get('RouteState') is not None:
            self.route_state = m.get('RouteState')

        if m.get('SecurityGroupIds') is not None:
            self.security_group_ids = m.get('SecurityGroupIds')

        self.switches = []
        if m.get('Switches') is not None:
            for k1 in m.get('Switches'):
                temp_model = main_models.GetWorkspaceResponseBodyDataTestNetworkSwitches()
                self.switches.append(temp_model.from_map(k1))

        if m.get('VerifiedRouteRevision') is not None:
            self.verified_route_revision = m.get('VerifiedRouteRevision')

        return self

class GetWorkspaceResponseBodyDataTestNetworkSwitches(DaraModel):
    def __init__(
        self,
        cidr: str = None,
        id: str = None,
    ):
        # 网段。
        # 
        # This parameter is required.
        self.cidr = cidr
        # 所引用资源的标识，须与引用类型匹配。
        # 
        # This parameter is required.
        self.id = id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cidr is not None:
            result['Cidr'] = self.cidr

        if self.id is not None:
            result['Id'] = self.id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cidr') is not None:
            self.cidr = m.get('Cidr')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        return self

class GetWorkspaceResponseBodyDataTestNetworkProbeTargets(DaraModel):
    def __init__(
        self,
        address: str = None,
        latest_attempt: main_models.GetWorkspaceResponseBodyDataTestNetworkProbeTargetsLatestAttempt = None,
        port: int = None,
        target_id: str = None,
    ):
        # 地址。
        # 
        # This parameter is required.
        self.address = address
        # 最新尝试。
        self.latest_attempt = latest_attempt
        # TCP 探测的目标端口。
        # 
        # This parameter is required.
        self.port = port
        # 目标 ID。
        # 
        # This parameter is required.
        self.target_id = target_id

    def validate(self):
        if self.latest_attempt:
            self.latest_attempt.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['Address'] = self.address

        if self.latest_attempt is not None:
            result['LatestAttempt'] = self.latest_attempt.to_map()

        if self.port is not None:
            result['Port'] = self.port

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Address') is not None:
            self.address = m.get('Address')

        if m.get('LatestAttempt') is not None:
            temp_model = main_models.GetWorkspaceResponseBodyDataTestNetworkProbeTargetsLatestAttempt()
            self.latest_attempt = temp_model.from_map(m.get('LatestAttempt'))

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        return self

class GetWorkspaceResponseBodyDataTestNetworkProbeTargetsLatestAttempt(DaraModel):
    def __init__(
        self,
        code: str = None,
        finished_at: str = None,
        historical: bool = None,
        operation_id: str = None,
        started_at: str = None,
        status: str = None,
    ):
        # 代码。
        self.code = code
        # 结束时刻，示例使用 ISO 8601 格式。
        self.finished_at = finished_at
        # 是否历史。
        # 
        # This parameter is required.
        self.historical = historical
        # 操作 ID。
        # 
        # This parameter is required.
        self.operation_id = operation_id
        # 开始时刻，示例使用 ISO 8601 格式。
        # 
        # This parameter is required.
        self.started_at = started_at
        # 当前资源或操作的处理状态。
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.finished_at is not None:
            result['FinishedAt'] = self.finished_at

        if self.historical is not None:
            result['Historical'] = self.historical

        if self.operation_id is not None:
            result['OperationId'] = self.operation_id

        if self.started_at is not None:
            result['StartedAt'] = self.started_at

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('FinishedAt') is not None:
            self.finished_at = m.get('FinishedAt')

        if m.get('Historical') is not None:
            self.historical = m.get('Historical')

        if m.get('OperationId') is not None:
            self.operation_id = m.get('OperationId')

        if m.get('StartedAt') is not None:
            self.started_at = m.get('StartedAt')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class GetWorkspaceResponseBodyDataTestNetworkAffectedTasks(DaraModel):
    def __init__(
        self,
        name: str = None,
        task_id: str = None,
    ):
        # 名称。
        # 
        # This parameter is required.
        self.name = name
        # 任务 ID。
        # 
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

class GetWorkspaceResponseBodyDataPrivateNetworkSetup(DaraModel):
    def __init__(
        self,
        source_cidrs: List[str] = None,
        state: str = None,
    ):
        # 探测或业务流量使用的源地址网段，采用 CIDR 表示。
        self.source_cidrs = source_cidrs
        # 状态。
        # 
        # This parameter is required.
        self.state = state

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.source_cidrs is not None:
            result['SourceCidrs'] = self.source_cidrs

        if self.state is not None:
            result['State'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SourceCidrs') is not None:
            self.source_cidrs = m.get('SourceCidrs')

        if m.get('State') is not None:
            self.state = m.get('State')

        return self

class GetWorkspaceResponseBodyDataLimits(DaraModel):
    def __init__(
        self,
        max_input_characters: int = None,
        max_response_bytes: int = None,
        max_results: int = None,
        stream_max_seconds: int = None,
    ):
        # 最大输入字符数。
        # 
        # This parameter is required.
        self.max_input_characters = max_input_characters
        # 最大响应字节数，单位为字节。
        # 
        # This parameter is required.
        self.max_response_bytes = max_response_bytes
        # 单页最多返回的记录数。
        self.max_results = max_results
        # 流最大秒数，单位为秒。
        # 
        # This parameter is required.
        self.stream_max_seconds = stream_max_seconds

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_input_characters is not None:
            result['MaxInputCharacters'] = self.max_input_characters

        if self.max_response_bytes is not None:
            result['MaxResponseBytes'] = self.max_response_bytes

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.stream_max_seconds is not None:
            result['StreamMaxSeconds'] = self.stream_max_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxInputCharacters') is not None:
            self.max_input_characters = m.get('MaxInputCharacters')

        if m.get('MaxResponseBytes') is not None:
            self.max_response_bytes = m.get('MaxResponseBytes')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('StreamMaxSeconds') is not None:
            self.stream_max_seconds = m.get('StreamMaxSeconds')

        return self

class GetWorkspaceResponseBodyDataCapabilities(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        object_types: List[main_models.GetWorkspaceResponseBodyDataCapabilitiesObjectTypes] = None,
        protocol_version: str = None,
        runtime_input_version: int = None,
        supports_event_resume: bool = None,
        upload_purposes: List[str] = None,
    ):
        # 操作列表。
        # 
        # This parameter is required.
        self.actions = actions
        # 对象类型列表。
        self.object_types = object_types
        # 协议版本。
        self.protocol_version = protocol_version
        # 运行时输入版本。
        # 
        # This parameter is required.
        self.runtime_input_version = runtime_input_version
        # 是否支持事件恢复。
        # 
        # This parameter is required.
        self.supports_event_resume = supports_event_resume
        # 上传用途列表。
        self.upload_purposes = upload_purposes

    def validate(self):
        if self.object_types:
            for v1 in self.object_types:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['Actions'] = self.actions

        result['ObjectTypes'] = []
        if self.object_types is not None:
            for k1 in self.object_types:
                result['ObjectTypes'].append(k1.to_map() if k1 else None)

        if self.protocol_version is not None:
            result['ProtocolVersion'] = self.protocol_version

        if self.runtime_input_version is not None:
            result['RuntimeInputVersion'] = self.runtime_input_version

        if self.supports_event_resume is not None:
            result['SupportsEventResume'] = self.supports_event_resume

        if self.upload_purposes is not None:
            result['UploadPurposes'] = self.upload_purposes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Actions') is not None:
            self.actions = m.get('Actions')

        self.object_types = []
        if m.get('ObjectTypes') is not None:
            for k1 in m.get('ObjectTypes'):
                temp_model = main_models.GetWorkspaceResponseBodyDataCapabilitiesObjectTypes()
                self.object_types.append(temp_model.from_map(k1))

        if m.get('ProtocolVersion') is not None:
            self.protocol_version = m.get('ProtocolVersion')

        if m.get('RuntimeInputVersion') is not None:
            self.runtime_input_version = m.get('RuntimeInputVersion')

        if m.get('SupportsEventResume') is not None:
            self.supports_event_resume = m.get('SupportsEventResume')

        if m.get('UploadPurposes') is not None:
            self.upload_purposes = m.get('UploadPurposes')

        return self

class GetWorkspaceResponseBodyDataCapabilitiesObjectTypes(DaraModel):
    def __init__(
        self,
        object_type: str = None,
        supports_case_generation: bool = None,
        supports_conversation_testing: bool = None,
        supports_structured_testing: bool = None,
    ):
        # 测试对象所属类型，用于区分 Web 应用、服务、智能体或技能。
        # 
        # This parameter is required.
        self.object_type = object_type
        # 是否支持基于该对象生成测试用例。
        # 
        # This parameter is required.
        self.supports_case_generation = supports_case_generation
        # 是否支持通过对话发起测试。
        # 
        # This parameter is required.
        self.supports_conversation_testing = supports_conversation_testing
        # 是否支持使用结构化测试任务。
        # 
        # This parameter is required.
        self.supports_structured_testing = supports_structured_testing

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        if self.supports_case_generation is not None:
            result['SupportsCaseGeneration'] = self.supports_case_generation

        if self.supports_conversation_testing is not None:
            result['SupportsConversationTesting'] = self.supports_conversation_testing

        if self.supports_structured_testing is not None:
            result['SupportsStructuredTesting'] = self.supports_structured_testing

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        if m.get('SupportsCaseGeneration') is not None:
            self.supports_case_generation = m.get('SupportsCaseGeneration')

        if m.get('SupportsConversationTesting') is not None:
            self.supports_conversation_testing = m.get('SupportsConversationTesting')

        if m.get('SupportsStructuredTesting') is not None:
            self.supports_structured_testing = m.get('SupportsStructuredTesting')

        return self

