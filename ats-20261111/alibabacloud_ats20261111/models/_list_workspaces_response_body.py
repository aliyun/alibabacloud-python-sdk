# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class ListWorkspacesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListWorkspacesResponseBodyData = None,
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
            temp_model = main_models.ListWorkspacesResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListWorkspacesResponseBodyData(DaraModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[main_models.ListWorkspacesResponseBodyDataItems] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # 是否还有下一页。为 true 时使用返回的 NextToken 继续查询。
        # 
        # This parameter is required.
        self.has_more = has_more
        # 本页查询返回的记录列表。
        # 
        # This parameter is required.
        self.items = items
        # 单页最多返回的记录数。
        # 
        # This parameter is required.
        self.max_results = max_results
        # 分页令牌。继续查询时沿用上一页返回的值，并保持筛选条件一致。
        self.next_token = next_token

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
        if self.has_more is not None:
            result['HasMore'] = self.has_more

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListWorkspacesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

class ListWorkspacesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        customer_vpc_id: str = None,
        customer_vpc_region: str = None,
        description: str = None,
        name: str = None,
        region_id: str = None,
        runtime_status: str = None,
        test_network: main_models.ListWorkspacesResponseBodyDataItemsTestNetwork = None,
        workspace_id: str = None,
    ):
        # 客户VPC ID。
        self.customer_vpc_id = customer_vpc_id
        # 客户VPC地域。
        self.customer_vpc_region = customer_vpc_region
        # 对该条目内容或用途的说明。
        self.description = description
        # 名称。
        # 
        # This parameter is required.
        self.name = name
        # 地域 ID。
        # 
        # This parameter is required.
        self.region_id = region_id
        # 工作空间运行环境的汇总状态。
        self.runtime_status = runtime_status
        # 测试网络。
        self.test_network = test_network
        # 工作空间的唯一标识，可用于查询该空间下的测试资源。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        if self.test_network:
            self.test_network.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.customer_vpc_id is not None:
            result['CustomerVpcId'] = self.customer_vpc_id

        if self.customer_vpc_region is not None:
            result['CustomerVpcRegion'] = self.customer_vpc_region

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.runtime_status is not None:
            result['RuntimeStatus'] = self.runtime_status

        if self.test_network is not None:
            result['TestNetwork'] = self.test_network.to_map()

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerVpcId') is not None:
            self.customer_vpc_id = m.get('CustomerVpcId')

        if m.get('CustomerVpcRegion') is not None:
            self.customer_vpc_region = m.get('CustomerVpcRegion')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RuntimeStatus') is not None:
            self.runtime_status = m.get('RuntimeStatus')

        if m.get('TestNetwork') is not None:
            temp_model = main_models.ListWorkspacesResponseBodyDataItemsTestNetwork()
            self.test_network = temp_model.from_map(m.get('TestNetwork'))

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class ListWorkspacesResponseBodyDataItemsTestNetwork(DaraModel):
    def __init__(
        self,
        affected_tasks: List[main_models.ListWorkspacesResponseBodyDataItemsTestNetworkAffectedTasks] = None,
        mode: str = None,
        probe_targets: List[main_models.ListWorkspacesResponseBodyDataItemsTestNetworkProbeTargets] = None,
        ready_switch_ids: List[str] = None,
        revision: int = None,
        route_error: str = None,
        route_revision: int = None,
        route_state: str = None,
        security_group_ids: List[str] = None,
        switches: List[main_models.ListWorkspacesResponseBodyDataItemsTestNetworkSwitches] = None,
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
        self.ready_switch_ids = ready_switch_ids
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 路由错误。
        self.route_error = route_error
        # 路由修订版本。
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
                temp_model = main_models.ListWorkspacesResponseBodyDataItemsTestNetworkAffectedTasks()
                self.affected_tasks.append(temp_model.from_map(k1))

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        self.probe_targets = []
        if m.get('ProbeTargets') is not None:
            for k1 in m.get('ProbeTargets'):
                temp_model = main_models.ListWorkspacesResponseBodyDataItemsTestNetworkProbeTargets()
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
                temp_model = main_models.ListWorkspacesResponseBodyDataItemsTestNetworkSwitches()
                self.switches.append(temp_model.from_map(k1))

        if m.get('VerifiedRouteRevision') is not None:
            self.verified_route_revision = m.get('VerifiedRouteRevision')

        return self

class ListWorkspacesResponseBodyDataItemsTestNetworkSwitches(DaraModel):
    def __init__(
        self,
        cidr: str = None,
        id: str = None,
    ):
        # 网段。
        # 
        # This parameter is required.
        self.cidr = cidr
        # 交换机 ID。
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

class ListWorkspacesResponseBodyDataItemsTestNetworkProbeTargets(DaraModel):
    def __init__(
        self,
        address: str = None,
        latest_attempt: main_models.ListWorkspacesResponseBodyDataItemsTestNetworkProbeTargetsLatestAttempt = None,
        port: int = None,
        target_id: str = None,
    ):
        # 探测目标的地址。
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
            temp_model = main_models.ListWorkspacesResponseBodyDataItemsTestNetworkProbeTargetsLatestAttempt()
            self.latest_attempt = temp_model.from_map(m.get('LatestAttempt'))

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        return self

class ListWorkspacesResponseBodyDataItemsTestNetworkProbeTargetsLatestAttempt(DaraModel):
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

class ListWorkspacesResponseBodyDataItemsTestNetworkAffectedTasks(DaraModel):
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

