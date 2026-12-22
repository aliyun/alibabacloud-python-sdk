# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ParseLogicalTableDependencyResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ParseLogicalTableDependencyResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. If the request fails, use this code together with Message to troubleshoot parameter, permission, or business validation errors.
        self.code = code
        # The parsing result and optional root node of the current working version. This data is not written to the scheduling configuration.
        self.data = data
        # The HTTP status code of the current request. The business success depends on Success and the specific operation result.
        self.http_status_code = http_status_code
        # The description of the request result. If the request fails, use this message together with Code and RequestId to locate the issue.
        self.message = message
        # The trace ID of the current request. Provide this value when troubleshooting API errors. Do not use it as a model ID or an asynchronous query credential.
        self.request_id = request_id
        # Indicates whether the current request is successful. If the value is false, check Code and Message. If the value is true, read Data.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.ParseLogicalTableDependencyResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ParseLogicalTableDependencyResponseBodyData(DaraModel):
    def __init__(
        self,
        root_node: main_models.ParseLogicalTableDependencyResponseBodyDataRootNode = None,
        upstream_nodes: List[main_models.ParseLogicalTableDependencyResponseBodyDataUpstreamNodes] = None,
    ):
        # The root node object of the current project. This parameter can be empty. If you need to add a root node, place this object in an array and pass it to Command.Schedule.UpstreamNodes. Do not pass a single object directly.
        self.root_node = root_node
        # The array of upstream dependencies obtained from parsing. The root node is not automatically added. After confirmation, pass the entire array to Command.Schedule.UpstreamNodes. Passing an empty array directly clears existing dependencies.
        self.upstream_nodes = upstream_nodes

    def validate(self):
        if self.root_node:
            self.root_node.validate()
        if self.upstream_nodes:
            for v1 in self.upstream_nodes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.root_node is not None:
            result['RootNode'] = self.root_node.to_map()

        result['UpstreamNodes'] = []
        if self.upstream_nodes is not None:
            for k1 in self.upstream_nodes:
                result['UpstreamNodes'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RootNode') is not None:
            temp_model = main_models.ParseLogicalTableDependencyResponseBodyDataRootNode()
            self.root_node = temp_model.from_map(m.get('RootNode'))

        self.upstream_nodes = []
        if m.get('UpstreamNodes') is not None:
            for k1 in m.get('UpstreamNodes'):
                temp_model = main_models.ParseLogicalTableDependencyResponseBodyDataUpstreamNodes()
                self.upstream_nodes.append(temp_model.from_map(k1))

        return self

class ParseLogicalTableDependencyResponseBodyDataUpstreamNodes(DaraModel):
    def __init__(
        self,
        add_manually: bool = None,
        auto_parse: bool = None,
        biz_type: str = None,
        depend_fields: List[str] = None,
        dependency_period: main_models.ParseLogicalTableDependencyResponseBodyDataUpstreamNodesDependencyPeriod = None,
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
        # Indicates whether you need to manually add the output task. If this parameter is set to true and NodeId is missing, retain the source table name and verify the upstream node. This parameter can be omitted when manually associating a node by a known NodeId.
        self.add_manually = add_manually
        # Indicates whether the dependency is obtained from automatic parsing. Retain the original value when reusing the result. This parameter can be omitted when manually specifying NodeId, and the default value is false. If NodeId is not specified, the default value is true.
        self.auto_parse = auto_parse
        # The business type of the node. Valid values:
        # - SCRIPT: script node.
        # - LOGICAL_TABLE: logical table node.
        # This parameter can be omitted when you manually specify NodeId. If you specify this parameter, the value must match the actual type of the node.
        self.biz_type = biz_type
        # The array of upstream field names that the current node depends on. This parameter can be an empty array if the dependency is only on the table. When you specify this parameter, the field names cannot be blank.
        self.depend_fields = depend_fields
        # The scheduling period of the upstream instance that the current node depends on. If this parameter is omitted, the value is populated based on the scheduling configuration. If you specify this parameter, you must specify DependencyPeriodType. A manual self-dependency cannot point to the current period.
        self.dependency_period = dependency_period
        # The instance selection strategy for automatic parsing. Valid values:
        # - ALL: all instances.
        # - FIRST: first instance.
        # - LAST: last instance.
        # - NEAR: nearest instance that is not earlier than the downstream instance.
        # - NEAR_LAST: nearest instance that is not later than the downstream instance.
        # Retain the returned value when saving.
        self.dependency_strategy = dependency_strategy
        # The edge dependency strategy. By default, ALL_SUCCESS is returned when automatic parsing matches a node. This parameter can be empty if no scheduling configuration is parsed.
        self.edge_dependency_strategy = edge_dependency_strategy
        # The array of current table field names affected by this dependency. If this parameter is omitted when manually adding a dependency, all non-partition fields of the current table are affected. The array elements cannot be blank strings.
        self.effect_fields = effect_fields
        # The string ID of the scheduling node. Specify this parameter when manually adding an upstream node. You can use the parsing result or RootNode.NodeId. This parameter can be empty if the output node cannot be parsed. In this case, you must set AddManually to true and specify a non-empty NodeOutputTableName.
        self.node_id = node_id
        # The name of the scheduling node, which is used for display and dependency troubleshooting. This parameter can be omitted for manual entry. Do not use the node name instead of NodeId.
        self.node_name = node_name
        # The scheduling output name of the node. Retain this value when reusing the parsing result. This parameter can be omitted when manually associating a node by NodeId.
        self.node_output_name = node_output_name
        # The name of the table generated by the node. For a logical table node, this parameter must specify a single table in the format of Database name.Table name. Do not concatenate multiple tables with commas. This parameter is required if the node ID is not parsed.
        self.node_output_table_name = node_output_table_name
        # The node type identifier provided by the scheduling system, which varies based on the specific task type. When manually associating a node, you only need to pass NodeId. You do not need to specify the type.
        self.node_type = node_type
        # Indicates whether the node depends on the current table itself. If you manually set this parameter to true, NodeId must be the output node of the current table, and CURRENT_PERIOD cannot be used. This parameter can be omitted for common external dependencies.
        self.self_depend = self_depend
        # Indicates whether the dependency is valid. If this parameter is omitted during saving, the default value is true. If the parsing result is false, check the node first. You cannot fix a missing upstream dependency by only modifying this flag.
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
            temp_model = main_models.ParseLogicalTableDependencyResponseBodyDataUpstreamNodesDependencyPeriod()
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

class ParseLogicalTableDependencyResponseBodyDataUpstreamNodesDependencyPeriod(DaraModel):
    def __init__(
        self,
        dependency_period_type: str = None,
        period_offset: int = None,
    ):
        # The time range of the dependency. Valid values:
        # - CURRENT_PERIOD: current day.
        # - LAST_PERIOD: previous day.
        # - LAST_N_PERIOD: previous N days.
        # - LAST_24_HOUR: 24 hours before the scheduled run.
        # Save the configuration based on the returned value.
        self.dependency_period_type = dependency_period_type
        # The number of days to offset backward. This parameter is only used when DependencyPeriodType is set to LAST_N_PERIOD.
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

class ParseLogicalTableDependencyResponseBodyDataRootNode(DaraModel):
    def __init__(
        self,
        add_manually: bool = None,
        auto_parse: bool = None,
        biz_type: str = None,
        depend_fields: List[str] = None,
        dependency_period: main_models.ParseLogicalTableDependencyResponseBodyDataRootNodeDependencyPeriod = None,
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
        # Fixed to false. To add a root dependency, place the entire RootNode into the upstream array.
        self.add_manually = add_manually
        # Fixed to false. The root node is added by the caller as needed.
        self.auto_parse = auto_parse
        # The business type of the root node. The root node is provided by the scheduling system. Retain the returned business type. You do not need to select it.
        self.biz_type = biz_type
        # The dependent fields of the root node. You do not need to specify source fields for the root node. Retain the returned value.
        self.depend_fields = depend_fields
        # The dependency period of the root node. The root node depends on the current period. Use the returned object directly.
        self.dependency_period = dependency_period
        # The dependency strategy of the root node. The value is fixed to LAST, which indicates the last instance.
        self.dependency_strategy = dependency_strategy
        # The edge dependency strategy of the root node. The value is fixed to ALL_SUCCESS.
        self.edge_dependency_strategy = edge_dependency_strategy
        # The affected fields of the root node. When adding a root node, this parameter applies to all non-partition fields of the current table by default.
        self.effect_fields = effect_fields
        # The ID of the root node available for the current project. Retain the original value when adding a root node.
        self.node_id = node_id
        # The display name of the root node.
        self.node_name = node_name
        # The scheduling output name of the root node. Retain the original value when adding a root node.
        self.node_output_name = node_output_name
        # The output table name of the root node. The root node does not correspond to a source table. This parameter is empty.
        self.node_output_table_name = node_output_table_name
        # The scheduling node type identifier of the root node. Retain the returned value.
        self.node_type = node_type
        # Fixed to false. The root node is not the table itself.
        self.self_depend = self_depend
        # True when a root node is returned. The RootNode is empty when no available root node exists.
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
            temp_model = main_models.ParseLogicalTableDependencyResponseBodyDataRootNodeDependencyPeriod()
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

class ParseLogicalTableDependencyResponseBodyDataRootNodeDependencyPeriod(DaraModel):
    def __init__(
        self,
        dependency_period_type: str = None,
        period_offset: int = None,
    ):
        # The dependency period type of the root node. The value is fixed to CURRENT_PERIOD.
        self.dependency_period_type = dependency_period_type
        # The period offset of the root node. The root node does not use an offset. You do not need to specify this parameter.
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

