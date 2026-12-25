# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List, Any

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetDigitalEmployeeResponseBody(DaraModel):
    def __init__(
        self,
        attributes: Dict[str, str] = None,
        channel: str = None,
        create_time: str = None,
        default_rule: str = None,
        description: str = None,
        display_name: str = None,
        employee_type: str = None,
        knowledges: main_models.GetDigitalEmployeeResponseBodyKnowledges = None,
        name: str = None,
        region_id: str = None,
        request_id: str = None,
        resource_group_id: str = None,
        role_arn: str = None,
        sandbox_network_policy: main_models.GetDigitalEmployeeResponseBodySandboxNetworkPolicy = None,
        status: int = None,
        tags: List[main_models.Tag] = None,
        tool_policy: main_models.GetDigitalEmployeeResponseBodyToolPolicy = None,
        update_time: str = None,
    ):
        self.attributes = attributes
        # 数字员工渠道类型。
        self.channel = channel
        # The creation time.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.create_time = create_time
        # The default rule.
        self.default_rule = default_rule
        # The description of the digital employee.
        self.description = description
        # The display name of the digital employee.
        self.display_name = display_name
        # The type of the digital employee.
        self.employee_type = employee_type
        # The list of knowledge bases.
        self.knowledges = knowledges
        # The name of the digital employee.
        self.name = name
        # The region ID.
        self.region_id = region_id
        # The request ID.
        self.request_id = request_id
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The ARN of the role.
        self.role_arn = role_arn
        # 数字员工沙箱网络 ACL 策略配置。
        self.sandbox_network_policy = sandbox_network_policy
        # 数字员工状态：0 表示正常，1 表示禁用。
        self.status = status
        # The tags.
        self.tags = tags
        # 数字员工工具调用安全策略配置。
        self.tool_policy = tool_policy
        # The update time.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.update_time = update_time

    def validate(self):
        if self.knowledges:
            self.knowledges.validate()
        if self.sandbox_network_policy:
            self.sandbox_network_policy.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.tool_policy:
            self.tool_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attributes is not None:
            result['attributes'] = self.attributes

        if self.channel is not None:
            result['channel'] = self.channel

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.default_rule is not None:
            result['defaultRule'] = self.default_rule

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.employee_type is not None:
            result['employeeType'] = self.employee_type

        if self.knowledges is not None:
            result['knowledges'] = self.knowledges.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.role_arn is not None:
            result['roleArn'] = self.role_arn

        if self.sandbox_network_policy is not None:
            result['sandboxNetworkPolicy'] = self.sandbox_network_policy.to_map()

        if self.status is not None:
            result['status'] = self.status

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.tool_policy is not None:
            result['toolPolicy'] = self.tool_policy.to_map()

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')

        if m.get('channel') is not None:
            self.channel = m.get('channel')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('defaultRule') is not None:
            self.default_rule = m.get('defaultRule')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('employeeType') is not None:
            self.employee_type = m.get('employeeType')

        if m.get('knowledges') is not None:
            temp_model = main_models.GetDigitalEmployeeResponseBodyKnowledges()
            self.knowledges = temp_model.from_map(m.get('knowledges'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        if m.get('sandboxNetworkPolicy') is not None:
            temp_model = main_models.GetDigitalEmployeeResponseBodySandboxNetworkPolicy()
            self.sandbox_network_policy = temp_model.from_map(m.get('sandboxNetworkPolicy'))

        if m.get('status') is not None:
            self.status = m.get('status')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.Tag()
                self.tags.append(temp_model.from_map(k1))

        if m.get('toolPolicy') is not None:
            temp_model = main_models.GetDigitalEmployeeResponseBodyToolPolicy()
            self.tool_policy = temp_model.from_map(m.get('toolPolicy'))

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

class GetDigitalEmployeeResponseBodyToolPolicy(DaraModel):
    def __init__(
        self,
        aliyun: main_models.GetDigitalEmployeeResponseBodyToolPolicyAliyun = None,
        global_: main_models.GetDigitalEmployeeResponseBodyToolPolicyGlobal = None,
        hooks: List[main_models.Hook] = None,
    ):
        # Aliyun MCP 工具调用安全策略配置。
        self.aliyun = aliyun
        # 数字员工全局工具自动放行策略配置。
        self.global_ = global_
        # 完整的 Hook 配置列表，按数组顺序加载和执行；每个 Hook 配置一个处理器和一个事件，仅启用且匹配 scope、event 和工具名称时执行。同名 Hook 独立执行。空数组表示不加载数字员工 Hook。
        self.hooks = hooks

    def validate(self):
        if self.aliyun:
            self.aliyun.validate()
        if self.global_:
            self.global_.validate()
        if self.hooks:
            for v1 in self.hooks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aliyun is not None:
            result['aliyun'] = self.aliyun.to_map()

        if self.global_ is not None:
            result['global'] = self.global_.to_map()

        result['hooks'] = []
        if self.hooks is not None:
            for k1 in self.hooks:
                result['hooks'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aliyun') is not None:
            temp_model = main_models.GetDigitalEmployeeResponseBodyToolPolicyAliyun()
            self.aliyun = temp_model.from_map(m.get('aliyun'))

        if m.get('global') is not None:
            temp_model = main_models.GetDigitalEmployeeResponseBodyToolPolicyGlobal()
            self.global_ = temp_model.from_map(m.get('global'))

        self.hooks = []
        if m.get('hooks') is not None:
            for k1 in m.get('hooks'):
                temp_model = main_models.Hook()
                self.hooks.append(temp_model.from_map(k1))

        return self

class GetDigitalEmployeeResponseBodyToolPolicyGlobal(DaraModel):
    def __init__(
        self,
        auto_pass_policy: List[main_models.AutoPassPolicy] = None,
    ):
        # 自动放行规则列表。每项对应 SessionApprovalOptions 的一个选择：version 必填，fullCommand 与 commandPrefix 必须且只能选择一个；commandPrefix 仅包含一个选中的命令前缀。
        self.auto_pass_policy = auto_pass_policy

    def validate(self):
        if self.auto_pass_policy:
            for v1 in self.auto_pass_policy:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['autoPassPolicy'] = []
        if self.auto_pass_policy is not None:
            for k1 in self.auto_pass_policy:
                result['autoPassPolicy'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.auto_pass_policy = []
        if m.get('autoPassPolicy') is not None:
            for k1 in m.get('autoPassPolicy'):
                temp_model = main_models.AutoPassPolicy()
                self.auto_pass_policy.append(temp_model.from_map(k1))

        return self

class GetDigitalEmployeeResponseBodyToolPolicyAliyun(DaraModel):
    def __init__(
        self,
        auto_pass_policy: List[str] = None,
        deny_policy: List[str] = None,
        enable: bool = None,
        statements: List[main_models.GetDigitalEmployeeResponseBodyToolPolicyAliyunStatements] = None,
    ):
        # 自动放行策略。条目为 RAM Action 字符串，格式为 product:ApiName、product:Prefix* 或 product:*。命中则自动放行，不走人工确认。为空或不配置时内置只读（Get*、List*、Describe*）自动放行；未命中一律走人工确认（HIL）。
        self.auto_pass_policy = auto_pass_policy
        # 显式拒绝策略，优先级最高。条目为 RAM Action 字符串，格式为 product:ApiName、product:Prefix* 或 product:*。为空或不配置时不主动拒绝任何操作。STAROps 命中直接拒绝；Pop 侧再做二次兜底。
        self.deny_policy = deny_policy
        # 是否启用 Aliyun MCP 工具策略。缺省为启用，仅显式设置为 false 时关闭。
        self.enable = enable
        # 已废弃，请改用 denyPolicy 与 autoPassPolicy。过渡期仍会回读。 原说明：Aliyun OpenAPI 工具策略语句列表。
        self.statements = statements

    def validate(self):
        if self.statements:
            for v1 in self.statements:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_pass_policy is not None:
            result['autoPassPolicy'] = self.auto_pass_policy

        if self.deny_policy is not None:
            result['denyPolicy'] = self.deny_policy

        if self.enable is not None:
            result['enable'] = self.enable

        result['statements'] = []
        if self.statements is not None:
            for k1 in self.statements:
                result['statements'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('autoPassPolicy') is not None:
            self.auto_pass_policy = m.get('autoPassPolicy')

        if m.get('denyPolicy') is not None:
            self.deny_policy = m.get('denyPolicy')

        if m.get('enable') is not None:
            self.enable = m.get('enable')

        self.statements = []
        if m.get('statements') is not None:
            for k1 in m.get('statements'):
                temp_model = main_models.GetDigitalEmployeeResponseBodyToolPolicyAliyunStatements()
                self.statements.append(temp_model.from_map(k1))

        return self

class GetDigitalEmployeeResponseBodyToolPolicyAliyunStatements(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        api_version: str = None,
        decision: str = None,
        product: str = None,
    ):
        # Aliyun OpenAPI Action 列表，格式为 product:ApiName、product:Prefix* 或 product:*。
        self.actions = actions
        # 本条语句对应的 Aliyun OpenAPI API 版本。
        self.api_version = api_version
        # 命中该 API 后的执行策略。
        self.decision = decision
        # 本条语句对应的 Aliyun OpenAPI 产品名。
        self.product = product

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['actions'] = self.actions

        if self.api_version is not None:
            result['apiVersion'] = self.api_version

        if self.decision is not None:
            result['decision'] = self.decision

        if self.product is not None:
            result['product'] = self.product

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actions') is not None:
            self.actions = m.get('actions')

        if m.get('apiVersion') is not None:
            self.api_version = m.get('apiVersion')

        if m.get('decision') is not None:
            self.decision = m.get('decision')

        if m.get('product') is not None:
            self.product = m.get('product')

        return self

class GetDigitalEmployeeResponseBodySandboxNetworkPolicy(DaraModel):
    def __init__(
        self,
        allow_cidrs: List[str] = None,
        allow_fqdns: List[str] = None,
        enable_acl: bool = None,
    ):
        # 允许访问的 CIDR 或 IP 列表，最多 50 个。
        self.allow_cidrs = allow_cidrs
        # 允许访问的 FQDN 列表，最多 50 个。
        self.allow_fqdns = allow_fqdns
        # 是否启用沙箱网络 ACL。
        self.enable_acl = enable_acl

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_cidrs is not None:
            result['allowCidrs'] = self.allow_cidrs

        if self.allow_fqdns is not None:
            result['allowFqdns'] = self.allow_fqdns

        if self.enable_acl is not None:
            result['enableAcl'] = self.enable_acl

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allowCidrs') is not None:
            self.allow_cidrs = m.get('allowCidrs')

        if m.get('allowFqdns') is not None:
            self.allow_fqdns = m.get('allowFqdns')

        if m.get('enableAcl') is not None:
            self.enable_acl = m.get('enableAcl')

        return self

class GetDigitalEmployeeResponseBodyKnowledges(DaraModel):
    def __init__(
        self,
        bailian: List[main_models.GetDigitalEmployeeResponseBodyKnowledgesBailian] = None,
        sop: List[Dict[str, Any]] = None,
    ):
        # The list of Model Studio knowledge bases.
        self.bailian = bailian
        # The list of SOP knowledge bases.
        self.sop = sop

    def validate(self):
        if self.bailian:
            for v1 in self.bailian:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['bailian'] = []
        if self.bailian is not None:
            for k1 in self.bailian:
                result['bailian'].append(k1.to_map() if k1 else None)

        if self.sop is not None:
            result['sop'] = self.sop

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.bailian = []
        if m.get('bailian') is not None:
            for k1 in m.get('bailian'):
                temp_model = main_models.GetDigitalEmployeeResponseBodyKnowledgesBailian()
                self.bailian.append(temp_model.from_map(k1))

        if m.get('sop') is not None:
            self.sop = m.get('sop')

        return self

class GetDigitalEmployeeResponseBodyKnowledgesBailian(DaraModel):
    def __init__(
        self,
        attributes: str = None,
        index_id: str = None,
        region: str = None,
        workspace_id: str = None,
    ):
        # The attributes of the knowledge base.
        self.attributes = attributes
        # The Model Studio index ID.
        self.index_id = index_id
        # The region of the Model Studio knowledge base.
        self.region = region
        # The Model Studio workspace ID.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attributes is not None:
            result['attributes'] = self.attributes

        if self.index_id is not None:
            result['indexId'] = self.index_id

        if self.region is not None:
            result['region'] = self.region

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')

        if m.get('indexId') is not None:
            self.index_id = m.get('indexId')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

