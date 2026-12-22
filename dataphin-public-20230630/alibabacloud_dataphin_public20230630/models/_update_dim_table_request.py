# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdateDimTableRequest(DaraModel):
    def __init__(
        self,
        command: main_models.UpdateDimTableRequestCommand = None,
        model_id: int = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. Pass as a JSON object. Specify at least one item to be modified. Unpassed fields retain their original values. Example: {"Description":"Basic customer information"}. Replace the IDs, names, and expressions in the example with actual values.
        # 
        # This parameter is required.
        self.command = command
        # Required. The ModelId of the dimension table. You can obtain it from the DIM row in the response of CreateDimTable or ListLogicalTables.
        # 
        # This parameter is required.
        self.model_id = model_id
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In basic mode, operations are performed in the production environment. In standard mode, operations are performed in the development environment. You do not need to pass Env.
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
            temp_model = main_models.UpdateDimTableRequestCommand()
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

class UpdateDimTableRequestCommand(DaraModel):
    def __init__(
        self,
        attributes: List[main_models.UpdateDimTableRequestCommandAttributes] = None,
        description: str = None,
        display_name: str = None,
        schedule: main_models.UpdateDimTableRequestCommandSchedule = None,
        sources: List[main_models.UpdateDimTableRequestCommandSources] = None,
    ):
        # Optional. If omitted, the fields are retained. If passed, it must be a complete non-empty list, and omitted common fields will be deleted. Retain the ID, name, and type of the system partition. Non-partition and partition fields are numbered starting from 1 according to their relative order in the array. For common dimensions, you must pass the Id of the original primary key field. The system retains the primary key based on the Id, and you cannot change or add primary keys. Cannot be passed for virtual dimensions.
        self.attributes = attributes
        # Optional. The business meaning. If omitted, the current description is retained. You can pass an empty string to clear it. Maximum length: 1,000 characters.
        self.description = description
        # Optional. The new Chinese name. If you only modify the Chinese name, you must still retain other required parameters. Maximum length: 128 characters.
        self.display_name = display_name
        # Optional. Updates the existing schedule configuration as needed. Omitted sub-fields retain their original values. Do not specify this parameter for virtual dimensions.
        self.schedule = schedule
        # Optional. Omit to retain the existing value, or provide an array to replace all sources. An empty array clears all sources, and you must also clear source references in fields. If the array is not empty, specify the Primary property for each item and ensure exactly one is set to true. Do not specify this parameter for virtual dimensions.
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
                temp_model = main_models.UpdateDimTableRequestCommandAttributes()
                self.attributes.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Schedule') is not None:
            temp_model = main_models.UpdateDimTableRequestCommandSchedule()
            self.schedule = temp_model.from_map(m.get('Schedule'))

        self.sources = []
        if m.get('Sources') is not None:
            for k1 in m.get('Sources'):
                temp_model = main_models.UpdateDimTableRequestCommandSources()
                self.sources.append(temp_model.from_map(k1))

        return self

class UpdateDimTableRequestCommandSources(DaraModel):
    def __init__(
        self,
        alias_name: str = None,
        custom_sql: str = None,
        filter_clauses: str = None,
        full_table_name: str = None,
        primary: bool = None,
        ref_main_source_field_name: str = None,
        source_table_fields: List[main_models.UpdateDimTableRequestCommandSourcesSourceTableFields] = None,
        source_table_type: str = None,
    ):
        # Required for each source. The alias is case-insensitive and must be unique within the table, such as src. It is used for source references in FieldLogicFragment and Dependencies.
        self.alias_name = alias_name
        # Required when SourceTableType is CUSTOM_SQL. Provide an executable source query SQL statement. The output columns must match the field mappings. Omit this parameter when directly referencing a table.
        self.custom_sql = custom_sql
        # Optional. The filter conditions for the source. If the source is a partitioned table, configure the necessary partition filters according to the project submission rules. This applies only to the current source.
        self.filter_clauses = filter_clauses
        # Required when SourceTableType is PHYSICAL_TABLE or LOGICAL_TABLE. Specify the full name of the source table, such as database_name.table_name. This parameter can be omitted when SourceTableType is CUSTOM_SQL.
        self.full_table_name = full_table_name
        # Required for each source. Explicitly set to true or false. In a non-empty Sources array, exactly one source must be the primary source, and the rest must be set to false.
        self.primary = primary
        # The name of the referenced primary source field when a secondary source needs to reference a field from the primary source. This can be omitted for the primary source.
        self.ref_main_source_field_name = ref_main_source_field_name
        # Optional. The field metadata for the current source. If specified, the fields are saved in the order of the array. Partition fields are numbered separately starting from 1 based on their order of appearance. You must specify FieldName and DataType for each item.
        self.source_table_fields = source_table_fields
        # Required for each source. Valid values: PHYSICAL_TABLE for physical tables, LOGICAL_TABLE for logical tables, and CUSTOM_SQL for custom SQL statements. For the first two types, specify FullTableName. For the last type, specify CustomSql.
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
                temp_model = main_models.UpdateDimTableRequestCommandSourcesSourceTableFields()
                self.source_table_fields.append(temp_model.from_map(k1))

        if m.get('SourceTableType') is not None:
            self.source_table_type = m.get('SourceTableType')

        return self

class UpdateDimTableRequestCommandSourcesSourceTableFields(DaraModel):
    def __init__(
        self,
        data_type: str = None,
        field_name: str = None,
        is_partition: bool = None,
    ):
        # Required when passing source fields. Specify the actual column type, such as BIGINT. This describes the source column. For the target field type, specify Attributes[].DataType.
        self.data_type = data_type
        # Required when passing source fields. Use the actual column name returned by the table or SQL statement, excluding the source alias.
        self.field_name = field_name
        # Optional. Specifies whether the field is a source partition field. A value of true indicates a partition field. If omitted, the field is treated as a regular field. This flag applies only to source columns.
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

class UpdateDimTableRequestCommandSchedule(DaraModel):
    def __init__(
        self,
        cron_expression: str = None,
        resource_group_id: str = None,
        upstream_nodes: List[main_models.UpdateDimTableRequestCommandScheduleUpstreamNodes] = None,
    ):
        # Optional. The Cron expression used when adjusting the run time. It must be consistent with the existing data timeliness and project scheduling rules of the logical table. For example, to run a daily table at 2:00 AM every day, specify 0 0 2 * * ?. Omit this parameter when only adjusting the resource group or upstream dependencies.
        self.cron_expression = cron_expression
        # Optional. The ID string of the scheduling resource group. Use the ID of a resource group that the current project has permission to use. If omitted, the existing configuration is retained.
        self.resource_group_id = resource_group_id
        # Optional. When saving a draft, omit or pass null to retain existing dependencies, pass an empty array to clear all dependencies, or pass a non-empty array to replace all dependencies. You can use the Data.UpstreamNodes returned by ParseLogicalTableDependency, manually configure by NodeId, or merge with the parsing results. When submitting, at least one valid current-period upstream node is required, where DependencyPeriod.DependencyPeriodType is CURRENT_PERIOD. Configuring only cross-period dependencies may cause submission to fail with the error code NONE_DEPENDENCY. If there is no current-period business upstream and Data.RootNode is available, you can add it to the array as a current-period dependency and retain the required cross-period nodes. The project root node can only use CURRENT_PERIOD.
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
                temp_model = main_models.UpdateDimTableRequestCommandScheduleUpstreamNodes()
                self.upstream_nodes.append(temp_model.from_map(k1))

        return self

class UpdateDimTableRequestCommandScheduleUpstreamNodes(DaraModel):
    def __init__(
        self,
        add_manually: bool = None,
        auto_parse: bool = None,
        biz_type: str = None,
        depend_fields: List[str] = None,
        dependency_period: main_models.UpdateDimTableRequestCommandScheduleUpstreamNodesDependencyPeriod = None,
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
        # Specifies whether to manually supplement the output task. When set to true and NodeId is missing, the source table name is retained and the upstream node must be verified. This can be omitted when manually associating with a known NodeId.
        self.add_manually = add_manually
        # Specifies whether the dependency is obtained through automatic parsing. Retain the original value when reusing results. This can be omitted when manually specifying NodeId, and defaults to false. If NodeId is not provided, it defaults to true.
        self.auto_parse = auto_parse
        # The business type of the node. Valid values: SCRIPT for script nodes and LOGICAL_TABLE for logical table nodes. This can be omitted when manually specifying NodeId. If specified, it must match the actual type of the node.
        self.biz_type = biz_type
        # The array of dependent upstream field names. This can be an empty array if the dependency is only on the table. When specified, field names cannot be blank.
        self.depend_fields = depend_fields
        # The scheduling period of the dependent upstream instance. If omitted, it is populated based on the schedule configuration. When specified, DependencyPeriodType must be provided. Manual self-dependencies cannot point to the current period.
        self.dependency_period = dependency_period
        # The selection policy for upstream instances. Valid values: ALL, FIRST, LAST, NEAR, and NEAR_LAST. ALL selects all instances. FIRST selects the first instance. LAST selects the last instance. NEAR selects the nearest instance not earlier than the downstream node. NEAR_LAST selects the nearest instance not later than the downstream node. Use LAST for the root node. For other upstream nodes, this can be omitted to use the default configurations.
        self.dependency_strategy = dependency_strategy
        # The trigger condition. Use ALL_SUCCESS for logical table upstream nodes, which means all instances are successful. For script upstream nodes that allow modifying the conditional trigger, the available options also include ALL_FAILED, which means all instances ultimately failed, or ALL_COMPLETED, which means all instances reached the desired state. If omitted, the default configuration is used.
        self.edge_dependency_strategy = edge_dependency_strategy
        # The array of current table field names affected by this dependency. When manually adding a dependency, omitting this parameter indicates that all non-partition fields of the current table are affected. Array elements cannot be blank strings.
        self.effect_fields = effect_fields
        # The string ID of the scheduling node. Specify this when manually configuring upstream nodes. You can use the parsing result or RootNode.NodeId. This can be empty if the output task cannot be parsed. In this case, you must retain AddManually as true and provide a non-empty NodeOutputTableName.
        self.node_id = node_id
        # The name of the scheduling node, used for display and dependency troubleshooting. This can be omitted for manual entry. You cannot use the node name to replace NodeId.
        self.node_name = node_name
        # The scheduling output name of the node. Retain this when reusing parsing results. It can be omitted when manually associating by NodeId.
        self.node_output_name = node_output_name
        # The name of the table produced by the node. For logical table nodes, a single table must be identified in the format of database_name.table_name. Do not concatenate multiple tables with commas. This is required when the node ID is not parsed.
        self.node_output_table_name = node_output_table_name
        # The node type identifier provided by the scheduling system, which varies with the specific task type. When manually associating nodes, you only need to pass NodeId and do not need to specify the type.
        self.node_type = node_type
        # Specifies whether to depend on the current table itself. When manually set to true, NodeId must be the output node of the current table, and CURRENT_PERIOD cannot be used. This can be omitted for regular external dependencies.
        self.self_depend = self_depend
        # Specifies whether the dependency is valid. If omitted during saving, it defaults to true. If the parsing result is false, check the node first. You cannot fix missing upstream nodes by merely modifying this flag.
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
            temp_model = main_models.UpdateDimTableRequestCommandScheduleUpstreamNodesDependencyPeriod()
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

class UpdateDimTableRequestCommandScheduleUpstreamNodesDependencyPeriod(DaraModel):
    def __init__(
        self,
        dependency_period_type: str = None,
        period_offset: int = None,
    ):
        # Required when DependencyPeriod is provided. Valid values: CURRENT_PERIOD for the current day, LAST_PERIOD for the previous day, LAST_N_PERIOD for the previous N days, and LAST_24_HOUR for the 24 hours before the current scheduled run time. CURRENT_PERIOD cannot be selected for self-dependencies. The project root node uses CURRENT_PERIOD.
        self.dependency_period_type = dependency_period_type
        # Required when DependencyPeriodType is LAST_N_PERIOD. Specify the offset in days. For example, 3 indicates an offset of 3 days backward. To align with the product console, specify an integer from 1 to 15. Omit this parameter for other types.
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

class UpdateDimTableRequestCommandAttributes(DaraModel):
    def __init__(
        self,
        data_type: str = None,
        dependencies: List[main_models.UpdateDimTableRequestCommandAttributesDependencies] = None,
        description: str = None,
        display_name: str = None,
        field_logic_fragment: str = None,
        id: int = None,
        name: str = None,
        partition: bool = None,
        relations: List[main_models.UpdateDimTableRequestCommandAttributesRelations] = None,
    ):
        # Required for new fields. The data type supported by the computing engine, such as BIGINT or STRING. Can be omitted when modifying an existing field. You cannot change the data type of a system partition field.
        self.data_type = data_type
        # The list of source fields read by this field. Each item corresponds to a source alias. If passed, it fully replaces the existing list. Pass [] to clear it. If omitted, the existing list is retained. When modifying a source alias, synchronously update the references here.
        self.dependencies = dependencies
        # Optional. The meaning or usage instructions of the field, which applies only to the current field. If omitted, the original value is retained.
        self.description = description
        # Optional. The Chinese name of the field. If omitted when updating an existing field, the original value is retained.
        self.display_name = display_name
        # The calculation or value retrieval expression of the target field, such as src.order_id. When referencing source fields, the alias must correspond to Sources, and the used fields must be listed in Dependencies. If omitted, the original expression is retained.
        self.field_logic_fragment = field_logic_fragment
        # Required when modifying an existing field. The field ID in the draft details. Each ID can appear only once. Omit Id for new fields. You cannot use array indexes or field names instead of IDs.
        self.id = id
        # Required for new fields. Omit for existing fields to keep the original name. Field names in the table are case-insensitive and must be unique. You cannot rename system partition fields.
        self.name = name
        # Specifies whether the field is a partition field. The original ID of a system partition must be retained and cannot be changed to a common field. Partition fields cannot be set as primary keys or associated dimensions.
        self.partition = partition
        # Non-partition fields can be associated with dimensions. If passed, it fully replaces the existing associations. If omitted, the existing associations are retained. Pass [] to remove all associations. Non-empty associations cannot be passed for partition fields.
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

        result['Relations'] = []
        if self.relations is not None:
            for k1 in self.relations:
                result['Relations'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        self.dependencies = []
        if m.get('Dependencies') is not None:
            for k1 in m.get('Dependencies'):
                temp_model = main_models.UpdateDimTableRequestCommandAttributesDependencies()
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

        self.relations = []
        if m.get('Relations') is not None:
            for k1 in m.get('Relations'):
                temp_model = main_models.UpdateDimTableRequestCommandAttributesRelations()
                self.relations.append(temp_model.from_map(k1))

        return self

class UpdateDimTableRequestCommandAttributesRelations(DaraModel):
    def __init__(
        self,
        default_value: str = None,
        partition_mapping_type: str = None,
        ref_dim_id: int = None,
        relation_type: str = None,
        role: str = None,
        role_display_name: str = None,
    ):
        # Required and cannot be empty when RelationType is USE_DEFAULT. Used for unmatched dimension values. Can be omitted when RelationType is KEEP_ORIGINAL.
        self.default_value = default_value
        # Optional. TIME_ALIGN aligns by time and is the default. MAXPT_ALIGN uses the latest partition. When referencing an hourly dimension, only hourly or minute tables can be aligned by time. When referencing a minute dimension, only minute tables can be aligned by time.
        self.partition_mapping_type = partition_mapping_type
        # Required for each relation. The ModelId of the referenced dimension table that you have view permissions for. You can select it from the DIM results of ListLogicalTables.
        self.ref_dim_id = ref_dim_id
        # Optional. The processing method when a dimension value is not matched. KEEP_ORIGINAL retains the original value and is the default. USE_DEFAULT uses the specified default value, and DefaultValue must be passed at the same time.
        self.relation_type = relation_type
        # Required for each relation. A non-empty dimension role identifier, such as buyer. Different business roles referencing the same dimension should be named separately.
        self.role = role
        # Optional. The Chinese name of the role, such as buyer. Used for display purposes and cannot replace Role.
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

class UpdateDimTableRequestCommandAttributesDependencies(DaraModel):
    def __init__(
        self,
        alias_name: str = None,
        field_names: List[str] = None,
    ):
        # Required for each Dependencies element. The AliasName defined in Sources, such as src. Case-insensitive when matching.
        self.alias_name = alias_name
        # Required for each Dependencies element. A non-empty array of source field names, such as ["order_id","amount"]. Specify the source field names without the alias prefix. Empty items are not accepted.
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

