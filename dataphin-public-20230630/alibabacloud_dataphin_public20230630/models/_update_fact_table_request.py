# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdateFactTableRequest(DaraModel):
    def __init__(
        self,
        command: main_models.UpdateFactTableRequestCommand = None,
        model_id: int = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # 必填，以 JSON 对象传入。至少填写一项要修改的内容，未传的字段保留原值。以下示例会替换全部上游依赖。示例 {"Schedule":{"UpstreamNodes":[{"NodeId":"node_123"}]}}。示例中的 ID、名称和表达式请替换为实际值。
        # 
        # This parameter is required.
        self.command = command
        # 必填，传事实表的 ModelId，可取自 CreateFactTable 或 ListLogicalTables 的 FACT 行。
        # 
        # This parameter is required.
        self.model_id = model_id
        # 必填，操作所在的租户 ID。项目、业务板块及引用的模型必须属于该租户。后续查询和提交使用同一租户。
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # 选填，实际操作用户的 ID 字符串。操作后查询异步结果时，须保持操作用户一致。
        self.op_user_id = op_user_id
        # 必填，传目标项目的正整数 ID。基础模式操作生产环境，标准模式操作开发环境，无需另传 Env。
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        if self.command:
            self.command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command is not None:
            result['Command'] = self.command.to_map()

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            temp_model = main_models.UpdateFactTableRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class UpdateFactTableRequestCommand(DaraModel):
    def __init__(
        self,
        attributes: List[main_models.UpdateFactTableRequestCommandAttributes] = None,
        description: str = None,
        display_name: str = None,
        schedule: main_models.UpdateFactTableRequestCommandSchedule = None,
        sources: List[main_models.UpdateFactTableRequestCommandSources] = None,
    ):
        # 选填。省略保留字段，传入时必须是完整非空列表，遗漏的普通字段会被删除。保留系统分区的 ID、名称和类型。非分区和分区字段分别按数组相对顺序从 1 编号。事实表最多一个主键。
        self.attributes = attributes
        # 选填，填写业务含义。省略时保留当前描述。可传空字符串清空，最多 1000 个字符。
        self.description = description
        # 选填，新的中文名。只修改中文名时也须保留其他必填参数。最多 128 个字符。
        self.display_name = display_name
        # 选填，按需更新已有调度配置，省略的子字段保留原值。
        self.schedule = schedule
        # 选填，省略保留，传入时全量替换。[] 清空全部来源，须同时清理字段中的来源引用。非空时每项填写 Primary 且恰有一个 true。
        self.sources = sources

    def validate(self):
        if self.attributes:
            for v1 in self.attributes:
                 if v1:
                    v1.validate()
        if self.schedule:
            self.schedule.validate()
        if self.sources:
            for v1 in self.sources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Attributes'] = []
        if self.attributes is not None:
            for k1 in self.attributes:
                result['Attributes'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.schedule is not None:
            result['Schedule'] = self.schedule.to_map()

        result['Sources'] = []
        if self.sources is not None:
            for k1 in self.sources:
                result['Sources'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attributes = []
        if m.get('Attributes') is not None:
            for k1 in m.get('Attributes'):
                temp_model = main_models.UpdateFactTableRequestCommandAttributes()
                self.attributes.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Schedule') is not None:
            temp_model = main_models.UpdateFactTableRequestCommandSchedule()
            self.schedule = temp_model.from_map(m.get('Schedule'))

        self.sources = []
        if m.get('Sources') is not None:
            for k1 in m.get('Sources'):
                temp_model = main_models.UpdateFactTableRequestCommandSources()
                self.sources.append(temp_model.from_map(k1))

        return self

class UpdateFactTableRequestCommandSources(DaraModel):
    def __init__(
        self,
        alias_name: str = None,
        custom_sql: str = None,
        filter_clauses: str = None,
        full_table_name: str = None,
        primary: bool = None,
        ref_main_source_field_name: str = None,
        source_table_fields: List[main_models.UpdateFactTableRequestCommandSourcesSourceTableFields] = None,
        source_table_type: str = None,
    ):
        # 每个来源必填，表内别名不区分大小写且必须唯一。例如 src。用于 FieldLogicFragment 和 Dependencies 中的来源引用。
        self.alias_name = alias_name
        # SourceTableType=CUSTOM_SQL 时必填，传可执行的来源查询 SQL，输出列需与字段映射一致。直接引用表时省略。
        self.custom_sql = custom_sql
        # 选填，来源过滤条件。来源为分区表时，按项目提交规则配置必要的分区过滤。仅作用于这一项来源。
        self.filter_clauses = filter_clauses
        # SourceTableType 为 PHYSICAL_TABLE 或 LOGICAL_TABLE 时必填，填写来源表全名，如库名.表名。CUSTOM_SQL 时可省略。
        self.full_table_name = full_table_name
        # 每个来源必填，显式传 true 或 false。非空 Sources 中必须恰有一个主来源，其余为 false。
        self.primary = primary
        # 逻辑表有主键时，每个来源都要填写，包括唯一的主来源（Primary=true）。无主键时省略。填写当前来源中与逻辑表主键关联的字段名，不带别名，字段类型须与主键兼容。物理表和逻辑表填写来源列名，自定义 SQL 填写查询结果列名。例如主来源用 src.id、从来源用 ext.geo_id 关联时，分别填 id 和 geo_id。接口不会从 Attributes 中的 FieldLogicFragment 或 Dependencies 自动推导此值。
        self.ref_main_source_field_name = ref_main_source_field_name
        # 选填，当前来源的字段元数据。指定后按数组顺序保存，分区字段按出现顺序单独从 1 编号。每项都要填写 FieldName 和 DataType。
        self.source_table_fields = source_table_fields
        # 每个来源必填。PHYSICAL_TABLE 为物理表，LOGICAL_TABLE 为逻辑表，CUSTOM_SQL 为自定义 SQL。前两种填 FullTableName，最后一种填 CustomSql。
        self.source_table_type = source_table_type

    def validate(self):
        if self.source_table_fields:
            for v1 in self.source_table_fields:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias_name is not None:
            result['AliasName'] = self.alias_name

        if self.custom_sql is not None:
            result['CustomSql'] = self.custom_sql

        if self.filter_clauses is not None:
            result['FilterClauses'] = self.filter_clauses

        if self.full_table_name is not None:
            result['FullTableName'] = self.full_table_name

        if self.primary is not None:
            result['Primary'] = self.primary

        if self.ref_main_source_field_name is not None:
            result['RefMainSourceFieldName'] = self.ref_main_source_field_name

        result['SourceTableFields'] = []
        if self.source_table_fields is not None:
            for k1 in self.source_table_fields:
                result['SourceTableFields'].append(k1.to_map() if k1 else None)

        if self.source_table_type is not None:
            result['SourceTableType'] = self.source_table_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AliasName') is not None:
            self.alias_name = m.get('AliasName')

        if m.get('CustomSql') is not None:
            self.custom_sql = m.get('CustomSql')

        if m.get('FilterClauses') is not None:
            self.filter_clauses = m.get('FilterClauses')

        if m.get('FullTableName') is not None:
            self.full_table_name = m.get('FullTableName')

        if m.get('Primary') is not None:
            self.primary = m.get('Primary')

        if m.get('RefMainSourceFieldName') is not None:
            self.ref_main_source_field_name = m.get('RefMainSourceFieldName')

        self.source_table_fields = []
        if m.get('SourceTableFields') is not None:
            for k1 in m.get('SourceTableFields'):
                temp_model = main_models.UpdateFactTableRequestCommandSourcesSourceTableFields()
                self.source_table_fields.append(temp_model.from_map(k1))

        if m.get('SourceTableType') is not None:
            self.source_table_type = m.get('SourceTableType')

        return self

class UpdateFactTableRequestCommandSourcesSourceTableFields(DaraModel):
    def __init__(
        self,
        data_type: str = None,
        field_name: str = None,
        is_partition: bool = None,
    ):
        # 传入来源字段时必填，填写实际列类型，例如 BIGINT。它描述来源列，目标字段的类型请填 Attributes[].DataType。
        self.data_type = data_type
        # 传入来源字段时必填，使用表或 SQL 返回的实际列名，不含来源别名。
        self.field_name = field_name
        # 选填，true 表示来源分区字段。省略按普通字段处理。此标记只作用于来源列。
        self.is_partition = is_partition

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.field_name is not None:
            result['FieldName'] = self.field_name

        if self.is_partition is not None:
            result['IsPartition'] = self.is_partition

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('FieldName') is not None:
            self.field_name = m.get('FieldName')

        if m.get('IsPartition') is not None:
            self.is_partition = m.get('IsPartition')

        return self

class UpdateFactTableRequestCommandSchedule(DaraModel):
    def __init__(
        self,
        cron_expression: str = None,
        resource_group_id: str = None,
        upstream_nodes: List[main_models.UpdateFactTableRequestCommandScheduleUpstreamNodes] = None,
    ):
        # 选填。调整运行时间时填写 Cron 表达式，须与逻辑表已有的数据时效和项目调度规则一致。例如日表每天凌晨 2 点运行可传 0 0 2 * * ?。仅调整资源组或上游依赖时省略。
        self.cron_expression = cron_expression
        # 选填，调度资源组 ID 字符串。使用当前项目有权使用的资源组 ID，省略保留现有配置。
        self.resource_group_id = resource_group_id
        # 选填。保存草稿时，省略或传 null 保留现有依赖，传 [] 清空全部依赖，传非空数组全量替换。可使用 ParseLogicalTableDependency 返回的 Data.UpstreamNodes，也可按 NodeId 手动配置或与解析结果合并。提交时至少需要一个有效的本周期上游节点（DependencyPeriod.DependencyPeriodType=CURRENT_PERIOD）。仅配置跨周期依赖可能导致提交失败，错误码为 NONE_DEPENDENCY。若没有本周期业务上游且 Data.RootNode 可用，可将其作为本周期依赖加入数组，并保留所需的跨周期节点。项目根节点只能使用 CURRENT_PERIOD。
        self.upstream_nodes = upstream_nodes

    def validate(self):
        if self.upstream_nodes:
            for v1 in self.upstream_nodes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cron_expression is not None:
            result['CronExpression'] = self.cron_expression

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        result['UpstreamNodes'] = []
        if self.upstream_nodes is not None:
            for k1 in self.upstream_nodes:
                result['UpstreamNodes'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CronExpression') is not None:
            self.cron_expression = m.get('CronExpression')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        self.upstream_nodes = []
        if m.get('UpstreamNodes') is not None:
            for k1 in m.get('UpstreamNodes'):
                temp_model = main_models.UpdateFactTableRequestCommandScheduleUpstreamNodes()
                self.upstream_nodes.append(temp_model.from_map(k1))

        return self

class UpdateFactTableRequestCommandScheduleUpstreamNodes(DaraModel):
    def __init__(
        self,
        add_manually: bool = None,
        auto_parse: bool = None,
        biz_type: str = None,
        depend_fields: List[str] = None,
        dependency_period: main_models.UpdateFactTableRequestCommandScheduleUpstreamNodesDependencyPeriod = None,
        dependency_strategy: str = None,
        edge_dependency_strategy: str = None,
        effect_fields: List[str] = None,
        node_id: str = None,
        node_name: str = None,
        node_output_name: str = None,
        node_output_table_name: str = None,
        node_type: str = None,
        self_depend: bool = None,
        valid: bool = None,
    ):
        # 是否需要手动补充产出任务。为 true 且缺少 NodeId 时，保留来源表名并核实上游。按已知 NodeId 手动关联时可省略。
        self.add_manually = add_manually
        # 是否为自动解析所得的依赖。复用结果时保留原值。手工指定 NodeId 时可直接省略，默认为 false。没有 NodeId 时默认 true。
        self.auto_parse = auto_parse
        # 节点业务类型。SCRIPT 表示脚本节点，LOGICAL_TABLE 表示逻辑表节点。手动指定 NodeId 时可省略，若填写必须与节点实际类型相符。
        self.biz_type = biz_type
        # 依赖的上游字段名数组。只依赖表时可以是空数组。填写时各字段名不可为空白。
        self.depend_fields = depend_fields
        # 依赖哪个调度周期的上游实例。省略时按调度配置补齐。指定时必须填写 DependencyPeriodType，手动自依赖不能指向本周期。
        self.dependency_period = dependency_period
        # 上游实例选择策略。ALL 选全部，FIRST 选第一个，LAST 选最后一个，NEAR 选不早于下游的最近一个，NEAR_LAST 选不晚于下游的最近一个。根节点用 LAST，其他上游可省略以使用默认配置。
        self.dependency_strategy = dependency_strategy
        # 触发条件。逻辑表上游使用 ALL_SUCCESS（全部成功）。对允许修改触发条件的脚本上游，还可用 ALL_FAILED（全部最终失败）或 ALL_COMPLETED（全部到达终态）。省略时使用默认配置。
        self.edge_dependency_strategy = edge_dependency_strategy
        # 受该依赖影响的当前表字段名数组。手动添加依赖时省略表示影响当前表所有非分区字段，数组元素不能是空白字符串。
        self.effect_fields = effect_fields
        # 调度节点的字符串 ID。手动指定上游时填写，可取解析结果或 RootNode.NodeId。解析不到产出任务时可为空，此时须保留 AddManually=true 和非空的 NodeOutputTableName。
        self.node_id = node_id
        # 调度节点名称，用于展示和排查依赖。手工录入可省略，不能用节点名称代替 NodeId。
        self.node_name = node_name
        # 节点的调度输出名称。复用解析结果时保留，手动按 NodeId 关联时可省略。
        self.node_output_name = node_output_name
        # 节点产出的表名。逻辑表节点须能确定单张表，格式为 库名.表名，不要用逗号拼接多张表。未解析出节点 ID 时必填。
        self.node_output_table_name = node_output_table_name
        # 调度系统提供的节点类型标识，随具体任务类型变化。手动关联时只需传 NodeId，无需自行填写类型。
        self.node_type = node_type
        # 是否依赖当前表自身。手动传 true 时 NodeId 必须是本表输出节点，且不可使用 CURRENT_PERIOD。普通外部依赖可省略。
        self.self_depend = self_depend
        # 是否为有效依赖。保存时省略默认为 true。解析结果为 false 时先检查节点，不能仅修改标记来修复缺失的上游。
        self.valid = valid

    def validate(self):
        if self.dependency_period:
            self.dependency_period.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.add_manually is not None:
            result['AddManually'] = self.add_manually

        if self.auto_parse is not None:
            result['AutoParse'] = self.auto_parse

        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.depend_fields is not None:
            result['DependFields'] = self.depend_fields

        if self.dependency_period is not None:
            result['DependencyPeriod'] = self.dependency_period.to_map()

        if self.dependency_strategy is not None:
            result['DependencyStrategy'] = self.dependency_strategy

        if self.edge_dependency_strategy is not None:
            result['EdgeDependencyStrategy'] = self.edge_dependency_strategy

        if self.effect_fields is not None:
            result['EffectFields'] = self.effect_fields

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.node_name is not None:
            result['NodeName'] = self.node_name

        if self.node_output_name is not None:
            result['NodeOutputName'] = self.node_output_name

        if self.node_output_table_name is not None:
            result['NodeOutputTableName'] = self.node_output_table_name

        if self.node_type is not None:
            result['NodeType'] = self.node_type

        if self.self_depend is not None:
            result['SelfDepend'] = self.self_depend

        if self.valid is not None:
            result['Valid'] = self.valid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddManually') is not None:
            self.add_manually = m.get('AddManually')

        if m.get('AutoParse') is not None:
            self.auto_parse = m.get('AutoParse')

        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('DependFields') is not None:
            self.depend_fields = m.get('DependFields')

        if m.get('DependencyPeriod') is not None:
            temp_model = main_models.UpdateFactTableRequestCommandScheduleUpstreamNodesDependencyPeriod()
            self.dependency_period = temp_model.from_map(m.get('DependencyPeriod'))

        if m.get('DependencyStrategy') is not None:
            self.dependency_strategy = m.get('DependencyStrategy')

        if m.get('EdgeDependencyStrategy') is not None:
            self.edge_dependency_strategy = m.get('EdgeDependencyStrategy')

        if m.get('EffectFields') is not None:
            self.effect_fields = m.get('EffectFields')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('NodeName') is not None:
            self.node_name = m.get('NodeName')

        if m.get('NodeOutputName') is not None:
            self.node_output_name = m.get('NodeOutputName')

        if m.get('NodeOutputTableName') is not None:
            self.node_output_table_name = m.get('NodeOutputTableName')

        if m.get('NodeType') is not None:
            self.node_type = m.get('NodeType')

        if m.get('SelfDepend') is not None:
            self.self_depend = m.get('SelfDepend')

        if m.get('Valid') is not None:
            self.valid = m.get('Valid')

        return self

class UpdateFactTableRequestCommandScheduleUpstreamNodesDependencyPeriod(DaraModel):
    def __init__(
        self,
        dependency_period_type: str = None,
        period_offset: int = None,
    ):
        # 提供 DependencyPeriod 时必填。CURRENT_PERIOD 表示当日，LAST_PERIOD 表示前一日，LAST_N_PERIOD 表示前 N 日，LAST_24_HOUR 表示本次定时运行时间之前的 24 小时。自依赖不可选 CURRENT_PERIOD。项目根节点沿用 CURRENT_PERIOD。
        self.dependency_period_type = dependency_period_type
        # DependencyPeriodType=LAST_N_PERIOD 时必填，按天传偏移量，例如 3 表示向前偏移 3 天。与产品界面一致，建议传 1 至 15 的整数。其他类型省略。
        self.period_offset = period_offset

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dependency_period_type is not None:
            result['DependencyPeriodType'] = self.dependency_period_type

        if self.period_offset is not None:
            result['PeriodOffset'] = self.period_offset

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DependencyPeriodType') is not None:
            self.dependency_period_type = m.get('DependencyPeriodType')

        if m.get('PeriodOffset') is not None:
            self.period_offset = m.get('PeriodOffset')

        return self

class UpdateFactTableRequestCommandAttributes(DaraModel):
    def __init__(
        self,
        attribute_type: str = None,
        biz_process_id: int = None,
        data_type: str = None,
        dependencies: List[main_models.UpdateFactTableRequestCommandAttributesDependencies] = None,
        description: str = None,
        display_name: str = None,
        field_logic_fragment: str = None,
        id: int = None,
        name: str = None,
        partition: bool = None,
        primary_key: bool = None,
        relations: List[main_models.UpdateFactTableRequestCommandAttributesRelations] = None,
    ):
        # 普通字段可选 REF（普通属性，新增默认值）、MEASURE（度量）。事件表和流程表另支持 EVENT_TIME（事件时间）。仅流程表支持 BIZ_PROCESS_BEGIN_TIME（开始时间）和 BIZ_PROCESS_END_TIME（结束时间）。仅快照表支持 SNAP_TIME（快照时间）。保留系统分区时省略此项。主键用 PrimaryKey 标识。
        self.attribute_type = attribute_type
        # 仅流程事实表的 EVENT_TIME 字段使用。新增该类字段时必填，已有字段可沿用原值，传已上线的事件业务活动 ID。其他字段不要传。
        self.biz_process_id = biz_process_id
        # 新增字段必填，传计算引擎支持的数据类型，例如 BIGINT 或 STRING。修改已有字段时可省略，不可更改系统分区字段类型。
        self.data_type = data_type
        # 本字段读取的来源字段清单。每项对应一个来源别名。传入时全量替换，[] 清空，省略保留。修改来源别名时同步更新这里的引用。
        self.dependencies = dependencies
        # 选填，字段含义或使用说明，仅作用于当前字段。省略保留原值。
        self.description = description
        # 选填，字段中文名。更新已有字段时省略保留原值。
        self.display_name = display_name
        # 目标字段的计算或取值表达式，如 src.order_id。引用来源字段时，别名须与 Sources 对应，并在 Dependencies 中列出用到的字段。省略保留原表达式。
        self.field_logic_fragment = field_logic_fragment
        # 修改已有字段时必填，传草稿详情中的字段 ID，每个 ID 只能出现一次。新增字段省略 Id。不能用数组下标或字段名称代替 ID。
        self.id = id
        # 新增字段必填，已有字段省略沿用原名。表内字段名不区分大小写且必须唯一，不可重命名系统分区字段。
        self.name = name
        # 是否分区字段。系统分区必须保留原 ID，不可改为普通字段。分区字段不能设为主键或关联维度。
        self.partition = partition
        # 是否主键。分区字段不可设为主键。新增时省略为 false，已有字段省略时保留原值。事实表最多一个主键。
        self.primary_key = primary_key
        # 非分区字段可关联维度。传入时完整替换，省略保留，[] 移除所有关联。分区字段不可传非空关联。
        self.relations = relations

    def validate(self):
        if self.dependencies:
            for v1 in self.dependencies:
                 if v1:
                    v1.validate()
        if self.relations:
            for v1 in self.relations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_type is not None:
            result['AttributeType'] = self.attribute_type

        if self.biz_process_id is not None:
            result['BizProcessId'] = self.biz_process_id

        if self.data_type is not None:
            result['DataType'] = self.data_type

        result['Dependencies'] = []
        if self.dependencies is not None:
            for k1 in self.dependencies:
                result['Dependencies'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.field_logic_fragment is not None:
            result['FieldLogicFragment'] = self.field_logic_fragment

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.partition is not None:
            result['Partition'] = self.partition

        if self.primary_key is not None:
            result['PrimaryKey'] = self.primary_key

        result['Relations'] = []
        if self.relations is not None:
            for k1 in self.relations:
                result['Relations'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeType') is not None:
            self.attribute_type = m.get('AttributeType')

        if m.get('BizProcessId') is not None:
            self.biz_process_id = m.get('BizProcessId')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        self.dependencies = []
        if m.get('Dependencies') is not None:
            for k1 in m.get('Dependencies'):
                temp_model = main_models.UpdateFactTableRequestCommandAttributesDependencies()
                self.dependencies.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('FieldLogicFragment') is not None:
            self.field_logic_fragment = m.get('FieldLogicFragment')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Partition') is not None:
            self.partition = m.get('Partition')

        if m.get('PrimaryKey') is not None:
            self.primary_key = m.get('PrimaryKey')

        self.relations = []
        if m.get('Relations') is not None:
            for k1 in m.get('Relations'):
                temp_model = main_models.UpdateFactTableRequestCommandAttributesRelations()
                self.relations.append(temp_model.from_map(k1))

        return self

class UpdateFactTableRequestCommandAttributesRelations(DaraModel):
    def __init__(
        self,
        default_value: str = None,
        partition_mapping_type: str = None,
        ref_dim_id: int = None,
        relation_type: str = None,
        role: str = None,
        role_display_name: str = None,
    ):
        # RelationType=USE_DEFAULT 时必填且不可为空白，用于未匹配的维度值。KEEP_ORIGINAL 时可省略。
        self.default_value = default_value
        # 选填。TIME_ALIGN 按时间对齐，默认使用此项。MAXPT_ALIGN 使用最新分区。引用小时维度时只允许小时或分钟表按时间对齐，引用分钟维度时只允许分钟表按时间对齐。
        self.partition_mapping_type = partition_mapping_type
        # 每条关联必填，传有查看权限的被引用维度表 ModelId。可从 ListLogicalTables 的 DIM 结果中选取。
        self.ref_dim_id = ref_dim_id
        # 选填，未匹配到维度值时的处理方式。KEEP_ORIGINAL 保留原值，默认使用此项。USE_DEFAULT 使用指定默认值，须同时传 DefaultValue。
        self.relation_type = relation_type
        # 每条关联必填，传非空维度角色标识，如 buyer。引用同一维度的不同业务角色应分别命名。
        self.role = role
        # 选填，角色中文名，如买家。用于展示，不能代替 Role。
        self.role_display_name = role_display_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_value is not None:
            result['DefaultValue'] = self.default_value

        if self.partition_mapping_type is not None:
            result['PartitionMappingType'] = self.partition_mapping_type

        if self.ref_dim_id is not None:
            result['RefDimId'] = self.ref_dim_id

        if self.relation_type is not None:
            result['RelationType'] = self.relation_type

        if self.role is not None:
            result['Role'] = self.role

        if self.role_display_name is not None:
            result['RoleDisplayName'] = self.role_display_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultValue') is not None:
            self.default_value = m.get('DefaultValue')

        if m.get('PartitionMappingType') is not None:
            self.partition_mapping_type = m.get('PartitionMappingType')

        if m.get('RefDimId') is not None:
            self.ref_dim_id = m.get('RefDimId')

        if m.get('RelationType') is not None:
            self.relation_type = m.get('RelationType')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        if m.get('RoleDisplayName') is not None:
            self.role_display_name = m.get('RoleDisplayName')

        return self

class UpdateFactTableRequestCommandAttributesDependencies(DaraModel):
    def __init__(
        self,
        alias_name: str = None,
        field_names: List[str] = None,
    ):
        # 每个 Dependencies 元素必填，填写 Sources 中已定义的 AliasName，如 src。匹配时忽略大小写。
        self.alias_name = alias_name
        # 每个 Dependencies 元素必填，非空的来源字段名数组，如 ["order_id","amount"]。填写源字段名，不含别名前缀，不接受空白项。
        self.field_names = field_names

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias_name is not None:
            result['AliasName'] = self.alias_name

        if self.field_names is not None:
            result['FieldNames'] = self.field_names

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AliasName') is not None:
            self.alias_name = m.get('AliasName')

        if m.get('FieldNames') is not None:
            self.field_names = m.get('FieldNames')

        return self

