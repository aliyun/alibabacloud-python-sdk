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
        # Required. The command passed as a JSON object. Specify at least one item to be modified. Unspecified fields retain their original values. The following example replaces all upstream dependencies. Example: {"Schedule":{"UpstreamNodes":[{"NodeId":"node_123"}]}}. Replace the IDs, names, and expressions in the example with actual values.
        # 
        # This parameter is required.
        self.command = command
        # Required. The model ID of the fact table. You can obtain this value from the CreateFactTable operation or the FACT row in the response of the ListLogicalTables operation.
        # 
        # This parameter is required.
        self.model_id = model_id
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In Basic mode, operations are performed in the production environment. In Standard mode, operations are performed in the development environment. You do not need to specify the Env parameter.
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
        # Optional. If omitted, the fields are retained. If specified, it must be a complete and non-empty list. Omitted common fields will be deleted. Retain the ID, name, and type of system partitions. Non-partition and partition fields are numbered starting from 1 based on their relative order in the array. A fact table can have at most one primary key.
        self.attributes = attributes
        # Optional. The business meaning. If omitted, the current description is retained. You can pass an empty string to clear it. Maximum length: 1,000 characters.
        self.description = description
        # Optional. The new Chinese name. If you only modify the Chinese name, you must still retain other required parameters. Maximum length: 128 characters.
        self.display_name = display_name
        # Optional. Updates the existing scheduling configuration as needed. Omitted sub-fields retain their original values.
        self.schedule = schedule
        # Optional. If omitted, the existing value is retained. If provided, it fully replaces the existing value. An empty array clears all sources, and you must also clear source references in fields. If the array is not empty, each item must specify Primary, and exactly one item must be set to true.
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
        # Required for each source. The alias is case-insensitive and must be unique within the table, such as src. It is used for source references in FieldLogicFragment and Dependencies.
        self.alias_name = alias_name
        # Required when SourceTableType is CUSTOM_SQL. Pass an executable source query SQL statement. The output columns must match the field mapping. This parameter can be omitted when a table is directly referenced.
        self.custom_sql = custom_sql
        # Optional. The filter conditions for the source. If the source is a partitioned table, configure the necessary partition filters according to the project submission rules. This applies only to this specific source.
        self.filter_clauses = filter_clauses
        # Required when SourceTableType is PHYSICAL_TABLE or LOGICAL_TABLE. Specify the full name of the source table, such as database_name.table_name. This parameter can be omitted when SourceTableType is CUSTOM_SQL.
        self.full_table_name = full_table_name
        # Required for each source. Explicitly pass true or false. In a non-empty Sources array, exactly one primary source must exist, and the rest must be set to false.
        self.primary = primary
        # When a secondary source needs to reference a field from the primary source, specify the name of the referenced primary source field. This parameter can be omitted for the primary source.
        self.ref_main_source_field_name = ref_main_source_field_name
        # Optional. The field metadata of the current source. If specified, the fields are saved in the array order. Partition fields are numbered separately starting from 1 based on their order of appearance. Each item must include FieldName and DataType.
        self.source_table_fields = source_table_fields
        # Required for each source. PHYSICAL_TABLE indicates a physical table, LOGICAL_TABLE indicates a logical table, and CUSTOM_SQL indicates custom SQL. For the first two types, specify FullTableName. For the last type, specify CustomSql.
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
        # Required when passing source fields. Specify the actual column type, such as BIGINT. This describes the source column. For the target field type, specify Attributes[].DataType.
        self.data_type = data_type
        # Required when passing source fields. Use the actual column name returned by the table or SQL statement, excluding the source alias.
        self.field_name = field_name
        # Optional. Specifies whether the field is a source partition field. A value of true indicates a partition field. If omitted, the field is processed as a regular field. This flag applies only to source columns.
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
        # Optional. The cron expression used to adjust the run time. It must be consistent with the existing data timeliness and project scheduling rules of the logical table. For example, to run a daily table at 02:00 every day, pass 0 0 2 * * ?. This parameter can be omitted when only adjusting the resource group or upstream dependencies.
        self.cron_expression = cron_expression
        # Optional. The character string ID of the scheduling resource group. Use the ID of a resource group that the current project has permissions to use. If omitted, the existing configuration is retained.
        self.resource_group_id = resource_group_id
        # Optional. When saving a draft, omitting this parameter or passing null retains the existing dependencies. Passing an empty array clears all dependencies. Passing a non-empty array fully replaces the dependencies. You can use the Data.UpstreamNodes returned by ParseLogicalTableDependency, manually configure dependencies by NodeId, or merge manual configurations with parsed results. When submitting, at least one valid upstream node for the current period (DependencyPeriod.DependencyPeriodType=CURRENT_PERIOD) is required. Configuring only cross-period dependencies may cause submission to fail with the error code NONE_DEPENDENCY. If there is no business upstream node for the current period and Data.RootNode is available, you can add it to the array as a current-period dependency while retaining the required cross-period nodes. The project root node can only use CURRENT_PERIOD.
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
        # Specifies whether to manually supplement the output task. When this parameter is set to true and NodeId is missing, the source table name is retained and the upstream node must be verified. This parameter can be omitted when manually associating a node by a known NodeId.
        self.add_manually = add_manually
        # Specifies whether the dependency is obtained through automatic parsing. Retain the original value when reusing results. This parameter can be omitted when manually specifying NodeId, and the default value is false. If NodeId is not provided, the default value is true.
        self.auto_parse = auto_parse
        # The business type of the node. SCRIPT indicates a script node, and LOGICAL_TABLE indicates a logical table node. This parameter can be omitted when manually specifying NodeId. If specified, it must match the actual type of the node.
        self.biz_type = biz_type
        # The array of upstream field names that the node depends on. This can be an empty array if the dependency is only on the table. When specified, field names cannot be blank.
        self.depend_fields = depend_fields
        # The scheduling period of the upstream instance that the node depends on. If omitted, it is populated based on the scheduling configuration. If specified, DependencyPeriodType must be provided. A manual self-dependency cannot point to the current period.
        self.dependency_period = dependency_period
        # The selection policy for upstream instances. ALL selects all instances. FIRST selects the first instance. LAST selects the last instance. NEAR selects the nearest instance that is not earlier than the downstream instance. NEAR_LAST selects the nearest instance that is not later than the downstream instance. Use LAST for the root node. This parameter can be omitted for other upstream nodes to use the default configurations.
        self.dependency_strategy = dependency_strategy
        # The trigger condition. Use ALL_SUCCESS (all successful) for logical table upstream nodes. For script upstream nodes that allow modifying the trigger condition, ALL_FAILED (all ultimately failed) or ALL_COMPLETED (all reached the desired state) are also available. If omitted, the default configurations are used.
        self.edge_dependency_strategy = edge_dependency_strategy
        # The array of current table field names affected by this dependency. When manually adding a dependency, omitting this parameter indicates that all non-partition fields of the current table are affected. Array elements cannot be blank strings.
        self.effect_fields = effect_fields
        # The string ID of the scheduling node. Specify this parameter when manually configuring an upstream node. You can use the parsed result or RootNode.NodeId. This parameter can be empty if the output task cannot be parsed. In this case, you must retain AddManually=true and a non-empty NodeOutputTableName.
        self.node_id = node_id
        # The name of the scheduling node, used for display and dependency troubleshooting. This parameter can be omitted for manual entry. You cannot use the node name to replace NodeId.
        self.node_name = node_name
        # The scheduling output name of the node. Retain this parameter when reusing parsed results. It can be omitted when manually associating a node by NodeId.
        self.node_output_name = node_output_name
        # The name of the table generated by the node. For a logical table node, a single table must be identified in the format of database_name.table_name. Do not concatenate multiple tables with commas. This parameter is required when the node ID is not parsed.
        self.node_output_table_name = node_output_table_name
        # The node type identifier provided by the scheduling system, which varies with the specific task type. When manually associating a node, you only need to pass NodeId. You do not need to specify the type.
        self.node_type = node_type
        # Specifies whether the node depends on the current table itself. When manually passing true, NodeId must be the output node of the current table, and CURRENT_PERIOD cannot be used. This parameter can be omitted for regular external dependencies.
        self.self_depend = self_depend
        # Specifies whether the dependency is valid. If omitted during saving, the default value is true. If the parsing result is false, check the node first. You cannot fix a missing upstream node by simply modifying this flag.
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
        # Required when DependencyPeriod is provided. CURRENT_PERIOD indicates the current day. LAST_PERIOD indicates the previous day. LAST_N_PERIOD indicates the previous N days. LAST_24_HOUR indicates the 24 hours before the current scheduled run time. CURRENT_PERIOD cannot be selected for self-dependencies. The project root node uses CURRENT_PERIOD.
        self.dependency_period_type = dependency_period_type
        # Required when DependencyPeriodType is LAST_N_PERIOD. Pass the offset in days. For example, 3 indicates an offset of 3 days backward. To align with the product console, we recommend passing an integer from 1 to 15. This parameter can be omitted for other types.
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
        # The attribute type for common fields. Valid values:
        # - REF: Common attribute. This is the default value for new fields.
        # - MEASURE: Measure.
        # - EVENT_TIME: Event time. Supported by event and process tables.
        # - BIZ_PROCESS_BEGIN_TIME: Start time. Supported only by process tables.
        # - BIZ_PROCESS_END_TIME: End time. Supported only by process tables.
        # - SNAP_TIME: Snapshot time. Supported only by snapshot tables.
        # Omit this parameter when retaining system partitions. Primary keys are identified by the PrimaryKey parameter.
        self.attribute_type = attribute_type
        # Used only for the EVENT_TIME field of process fact tables. Required when adding such a field. For existing fields, you can retain the original value. Pass the ID of an online event business process. Do not pass this parameter for other fields.
        self.biz_process_id = biz_process_id
        # Required for new fields. The data type supported by the computing engine, such as BIGINT or STRING. Can be omitted when modifying existing fields. You cannot change the data type of system partition fields.
        self.data_type = data_type
        # The list of source fields read by this field. Each item corresponds to a source alias. If specified, the list is fully replaced. Pass [] to clear it. If omitted, the original list is retained. When modifying a source alias, update the references here accordingly.
        self.dependencies = dependencies
        # Optional. The meaning or usage instructions of the field, applicable only to the current field. If omitted, the original value is retained.
        self.description = description
        # Optional. The Chinese name of the field. If omitted when updating an existing field, the original value is retained.
        self.display_name = display_name
        # The calculation or value retrieval expression for the target field, such as src.order_id. When referencing source fields, the alias must correspond to Sources, and the referenced fields must be listed in Dependencies. If omitted, the original expression is retained.
        self.field_logic_fragment = field_logic_fragment
        # Required when modifying an existing field. The field ID from the draft details. Each ID can appear only once. Omit Id for new fields. You cannot use array subscripts or field names instead of IDs.
        self.id = id
        # Required for new fields. Omit for existing fields to retain the original name. Field names in the table are case-insensitive and must be unique. You cannot rename system partition fields.
        self.name = name
        # Specifies whether the field is a partition field. System partitions must retain their original IDs and cannot be changed to common fields. Partition fields cannot be set as primary keys or associated with dimensions.
        self.partition = partition
        # Specifies whether the field is a primary key. Partition fields cannot be set as primary keys. If omitted for new fields, the default value is false. If omitted for existing fields, the original value is retained. A fact table can have at most one primary key.
        self.primary_key = primary_key
        # Non-partition fields can be associated with dimensions. If specified, the list is fully replaced. If omitted, the original list is retained. Pass [] to remove all associations. Partition fields cannot have non-empty associations.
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
        # Required and cannot be empty when RelationType is set to USE_DEFAULT. Used for unmatched dimension values. Can be omitted when RelationType is set to KEEP_ORIGINAL.
        self.default_value = default_value
        # Optional. The partition mapping type. Valid values:
        # - TIME_ALIGN: Aligns by time. This is the default value.
        # - MAXPT_ALIGN: Uses the latest partition.
        # When referencing an hourly dimension, only hourly or minute tables can be aligned by time. When referencing a minute dimension, only minute tables can be aligned by time.
        self.partition_mapping_type = partition_mapping_type
        # Required for each relation. The model ID of the referenced dimension table that you have view permissions for. You can select it from the DIM results of the ListLogicalTables operation.
        self.ref_dim_id = ref_dim_id
        # Optional. The processing method when a dimension value is not matched. Valid values:
        # - KEEP_ORIGINAL: Retains the original value. This is the default value.
        # - USE_DEFAULT: Uses the specified default value. You must also specify DefaultValue.
        self.relation_type = relation_type
        # Required for each relation. A non-empty dimension role identifier, such as buyer. Different business roles referencing the same dimension should be named separately.
        self.role = role
        # Optional. The Chinese name of the role, such as 买家. Used for display purposes only and cannot replace Role.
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
        # Required for each Dependencies element. The AliasName defined in Sources, such as src. Matching is case-insensitive.
        self.alias_name = alias_name
        # Required for each Dependencies element. A non-empty array of source field names, such as ["order_id","amount"]. Specify the source field names without alias prefixes. Empty items are not accepted.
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

