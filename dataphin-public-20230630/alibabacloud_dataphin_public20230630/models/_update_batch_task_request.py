# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdateBatchTaskRequest(DaraModel):
    def __init__(
        self,
        op_tenant_id: int = None,
        op_user_id: str = None,
        update_command: main_models.UpdateBatchTaskRequestUpdateCommand = None,
    ):
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # The update request.
        # 
        # This parameter is required.
        self.update_command = update_command

    def validate(self):
        if self.update_command:
            self.update_command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.update_command is not None:
            result['UpdateCommand'] = self.update_command.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('UpdateCommand') is not None:
            temp_model = main_models.UpdateBatchTaskRequestUpdateCommand()
            self.update_command = temp_model.from_map(m.get('UpdateCommand'))

        return self

class UpdateBatchTaskRequestUpdateCommand(DaraModel):
    def __init__(
        self,
        base_schedule_template_id: int = None,
        code: str = None,
        condition_schedule_enable: bool = None,
        condition_schedule_param_list: List[main_models.UpdateBatchTaskRequestUpdateCommandConditionScheduleParamList] = None,
        condition_schedule_template_id: int = None,
        context_param_list: List[main_models.UpdateBatchTaskRequestUpdateCommandContextParamList] = None,
        cpu_resource: str = None,
        cron_expression: str = None,
        custom_cron_expression: bool = None,
        custom_schedule_config: main_models.UpdateBatchTaskRequestUpdateCommandCustomScheduleConfig = None,
        data_source_catalog: str = None,
        data_source_id: str = None,
        data_source_schema: str = None,
        dev_http_path: str = None,
        dev_resource_group_id: str = None,
        develop_owner_id_list: List[str] = None,
        engine: str = None,
        execute_rerun_config: main_models.UpdateBatchTaskRequestUpdateCommandExecuteRerunConfig = None,
        execute_time_out_config: main_models.UpdateBatchTaskRequestUpdateCommandExecuteTimeOutConfig = None,
        file_id: int = None,
        memory_resource: str = None,
        name: str = None,
        node_description: str = None,
        node_output_name_list: List[str] = None,
        node_status: int = None,
        ops_owner_id_list: List[str] = None,
        param_list: List[main_models.UpdateBatchTaskRequestUpdateCommandParamList] = None,
        priority: int = None,
        prod_http_path: str = None,
        project_id: int = None,
        python_module_list: List[str] = None,
        resource_group_id: str = None,
        resource_reference_list: List[str] = None,
        retry_on_timeout_enable: bool = None,
        schedule_period: str = None,
        spark_client_info: main_models.UpdateBatchTaskRequestUpdateCommandSparkClientInfo = None,
        spark_dynamic_resource_switch: bool = None,
        spark_resource_effect_scope: str = None,
        spark_sql_resource_config_map: str = None,
        task_tag_list: List[str] = None,
        task_type: int = None,
        up_stream_list: List[main_models.UpdateBatchTaskRequestUpdateCommandUpStreamList] = None,
        valid_end_date: str = None,
        valid_start_date: str = None,
    ):
        # The ID of the base schedule template. This parameter applies when the configuration method is set to schedule template. If this parameter and all other schedule fields are not specified, the original binding is retained.
        self.base_schedule_template_id = base_schedule_template_id
        # The task code.
        # 
        # This parameter is required.
        self.code = code
        # Specifies whether to enable conditional scheduling.
        self.condition_schedule_enable = condition_schedule_enable
        # The details of the conditional scheduling configurations. This parameter fully overwrites the existing configurations. If you do not specify this parameter, the original configurations remain unchanged. This parameter is supported only for periodic nodes.
        self.condition_schedule_param_list = condition_schedule_param_list
        # The ID of the conditional schedule template.
        self.condition_schedule_template_id = condition_schedule_template_id
        # The list of cross-node parameters. These are output parameters declared by the current node for downstream nodes to reference. This parameter fully overwrites the existing parameters. If you do not specify this parameter, the original parameters remain unchanged.
        self.context_param_list = context_param_list
        # The amount of CPU resources.
        self.cpu_resource = cpu_resource
        # The cron expression for automatic scheduling. You can refer to Linux cron expressions.
        self.cron_expression = cron_expression
        # Specifies whether to use custom time points for hourly scheduling. This feature is enabled only when you explicitly set this parameter to true. Each segment represents a fixed daily time, and multiple times are separated by a vertical bar (|), such as 0 2 3 * * ?|0 6 5 * * ?. Set this parameter to false to disable the feature. Passing a multi-segment expression alone does not automatically enable this feature.
        self.custom_cron_expression = custom_cron_expression
        # The custom scheduling interval configuration.
        self.custom_schedule_config = custom_schedule_config
        # The data source catalog for database SQL nodes. This parameter takes effect only for data source types that require a catalog, such as Presto.
        self.data_source_catalog = data_source_catalog
        # The data source ID for database SQL nodes.
        self.data_source_id = data_source_id
        # The data source schema for database SQL nodes. This parameter takes effect only for data source types that require a schema, such as Oracle.
        self.data_source_schema = data_source_schema
        # The HTTP path in the development environment. This parameter is used for Databricks nodes.
        self.dev_http_path = dev_http_path
        # The ID of the schedule resource group for development nodes.
        self.dev_resource_group_id = dev_resource_group_id
        # The list of development owner IDs.
        self.develop_owner_id_list = develop_owner_id_list
        # The execution engine of the task, such as Python. Valid values:
        # - PYTHON2_7
        # - PYTHON3_7
        # - PYTHON3_11
        self.engine = engine
        # The failure retry configuration. If this parameter is not specified, the current configuration of the node is retained. If this parameter is specified, the entire configuration object is replaced.
        self.execute_rerun_config = execute_rerun_config
        # The execution timeout configuration. If this parameter is not specified, the current configuration of the node is retained. If this parameter is specified, the entire configuration object is replaced.
        self.execute_time_out_config = execute_time_out_config
        # The ID of the task directory tree node.
        # 
        # This parameter is required.
        self.file_id = file_id
        # The amount of memory resources.
        self.memory_resource = memory_resource
        # The name of the offline task.
        # 
        # This parameter is required.
        self.name = name
        # The task description.
        self.node_description = node_description
        # The list of node output names.
        self.node_output_name_list = node_output_name_list
        # The node status. Valid values:
        # - 1: Normal.
        # - 2: Paused.
        # - 3: Dry run.
        self.node_status = node_status
        # The list of O&M owner IDs. If you do not specify this parameter, the O&M owners are not modified.
        self.ops_owner_id_list = ops_owner_id_list
        # The list of custom parameters.
        self.param_list = param_list
        # The task scheduling priority. Valid values: 1 to 9. A larger value indicates a lower priority.
        self.priority = priority
        # The HTTP path in the production environment. This parameter is used for Databricks nodes.
        self.prod_http_path = prod_http_path
        # The ID of the project to which the task belongs.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The Python third-party packages that the node depends on.
        self.python_module_list = python_module_list
        # The ID of the schedule resource group for production nodes.
        self.resource_group_id = resource_group_id
        # The list of referenced resources by resource name.
        self.resource_reference_list = resource_reference_list
        # Specifies whether to retry upon timeout.
        self.retry_on_timeout_enable = retry_on_timeout_enable
        # The scheduling period. Valid values:
        # - YEARLY: Yearly.
        # - MONTHLY: Monthly.
        # - WEEKLY: Weekly.
        # - DAILY: Daily.
        # - HOURLY: Hourly.
        # - MINUTELY: Minutely.
        self.schedule_period = schedule_period
        # The Spark client.
        self.spark_client_info = spark_client_info
        # Specifies whether to enable dynamic resources for Spark.
        self.spark_dynamic_resource_switch = spark_dynamic_resource_switch
        # The effective scope of the Spark resource configuration.
        self.spark_resource_effect_scope = spark_resource_effect_scope
        # The resource configuration for the Spark task. The value is a JSON string, such as {"spark.executor.memory":"2g"}.
        self.spark_sql_resource_config_map = spark_sql_resource_config_map
        # The list of task tag names. This parameter fully overwrites the existing tags. If you do not specify this parameter, the original tags remain unchanged.
        self.task_tag_list = task_tag_list
        # The task type. Valid values:
        # - 1: Hive_SQL.
        # - 5: MaxCompute_SQL.
        # - 10: Shell.
        # - 21: Python.
        # 
        # This parameter is required.
        self.task_type = task_type
        # The upstream dependencies.
        self.up_stream_list = up_stream_list
        # The effective end date. Format: yyyy-MM-dd. This parameter must be specified together with ValidStartDate.
        self.valid_end_date = valid_end_date
        # The effective start date. Format: yyyy-MM-dd. This parameter must be specified together with ValidEndDate.
        self.valid_start_date = valid_start_date

    def validate(self):
        if self.condition_schedule_param_list:
            for v1 in self.condition_schedule_param_list:
                 if v1:
                    v1.validate()
        if self.context_param_list:
            for v1 in self.context_param_list:
                 if v1:
                    v1.validate()
        if self.custom_schedule_config:
            self.custom_schedule_config.validate()
        if self.execute_rerun_config:
            self.execute_rerun_config.validate()
        if self.execute_time_out_config:
            self.execute_time_out_config.validate()
        if self.param_list:
            for v1 in self.param_list:
                 if v1:
                    v1.validate()
        if self.spark_client_info:
            self.spark_client_info.validate()
        if self.up_stream_list:
            for v1 in self.up_stream_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.base_schedule_template_id is not None:
            result['BaseScheduleTemplateId'] = self.base_schedule_template_id

        if self.code is not None:
            result['Code'] = self.code

        if self.condition_schedule_enable is not None:
            result['ConditionScheduleEnable'] = self.condition_schedule_enable

        result['ConditionScheduleParamList'] = []
        if self.condition_schedule_param_list is not None:
            for k1 in self.condition_schedule_param_list:
                result['ConditionScheduleParamList'].append(k1.to_map() if k1 else None)

        if self.condition_schedule_template_id is not None:
            result['ConditionScheduleTemplateId'] = self.condition_schedule_template_id

        result['ContextParamList'] = []
        if self.context_param_list is not None:
            for k1 in self.context_param_list:
                result['ContextParamList'].append(k1.to_map() if k1 else None)

        if self.cpu_resource is not None:
            result['CpuResource'] = self.cpu_resource

        if self.cron_expression is not None:
            result['CronExpression'] = self.cron_expression

        if self.custom_cron_expression is not None:
            result['CustomCronExpression'] = self.custom_cron_expression

        if self.custom_schedule_config is not None:
            result['CustomScheduleConfig'] = self.custom_schedule_config.to_map()

        if self.data_source_catalog is not None:
            result['DataSourceCatalog'] = self.data_source_catalog

        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.data_source_schema is not None:
            result['DataSourceSchema'] = self.data_source_schema

        if self.dev_http_path is not None:
            result['DevHttpPath'] = self.dev_http_path

        if self.dev_resource_group_id is not None:
            result['DevResourceGroupId'] = self.dev_resource_group_id

        if self.develop_owner_id_list is not None:
            result['DevelopOwnerIdList'] = self.develop_owner_id_list

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.execute_rerun_config is not None:
            result['ExecuteRerunConfig'] = self.execute_rerun_config.to_map()

        if self.execute_time_out_config is not None:
            result['ExecuteTimeOutConfig'] = self.execute_time_out_config.to_map()

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.memory_resource is not None:
            result['MemoryResource'] = self.memory_resource

        if self.name is not None:
            result['Name'] = self.name

        if self.node_description is not None:
            result['NodeDescription'] = self.node_description

        if self.node_output_name_list is not None:
            result['NodeOutputNameList'] = self.node_output_name_list

        if self.node_status is not None:
            result['NodeStatus'] = self.node_status

        if self.ops_owner_id_list is not None:
            result['OpsOwnerIdList'] = self.ops_owner_id_list

        result['ParamList'] = []
        if self.param_list is not None:
            for k1 in self.param_list:
                result['ParamList'].append(k1.to_map() if k1 else None)

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.prod_http_path is not None:
            result['ProdHttpPath'] = self.prod_http_path

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.python_module_list is not None:
            result['PythonModuleList'] = self.python_module_list

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.resource_reference_list is not None:
            result['ResourceReferenceList'] = self.resource_reference_list

        if self.retry_on_timeout_enable is not None:
            result['RetryOnTimeoutEnable'] = self.retry_on_timeout_enable

        if self.schedule_period is not None:
            result['SchedulePeriod'] = self.schedule_period

        if self.spark_client_info is not None:
            result['SparkClientInfo'] = self.spark_client_info.to_map()

        if self.spark_dynamic_resource_switch is not None:
            result['SparkDynamicResourceSwitch'] = self.spark_dynamic_resource_switch

        if self.spark_resource_effect_scope is not None:
            result['SparkResourceEffectScope'] = self.spark_resource_effect_scope

        if self.spark_sql_resource_config_map is not None:
            result['SparkSqlResourceConfigMap'] = self.spark_sql_resource_config_map

        if self.task_tag_list is not None:
            result['TaskTagList'] = self.task_tag_list

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        result['UpStreamList'] = []
        if self.up_stream_list is not None:
            for k1 in self.up_stream_list:
                result['UpStreamList'].append(k1.to_map() if k1 else None)

        if self.valid_end_date is not None:
            result['ValidEndDate'] = self.valid_end_date

        if self.valid_start_date is not None:
            result['ValidStartDate'] = self.valid_start_date

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BaseScheduleTemplateId') is not None:
            self.base_schedule_template_id = m.get('BaseScheduleTemplateId')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('ConditionScheduleEnable') is not None:
            self.condition_schedule_enable = m.get('ConditionScheduleEnable')

        self.condition_schedule_param_list = []
        if m.get('ConditionScheduleParamList') is not None:
            for k1 in m.get('ConditionScheduleParamList'):
                temp_model = main_models.UpdateBatchTaskRequestUpdateCommandConditionScheduleParamList()
                self.condition_schedule_param_list.append(temp_model.from_map(k1))

        if m.get('ConditionScheduleTemplateId') is not None:
            self.condition_schedule_template_id = m.get('ConditionScheduleTemplateId')

        self.context_param_list = []
        if m.get('ContextParamList') is not None:
            for k1 in m.get('ContextParamList'):
                temp_model = main_models.UpdateBatchTaskRequestUpdateCommandContextParamList()
                self.context_param_list.append(temp_model.from_map(k1))

        if m.get('CpuResource') is not None:
            self.cpu_resource = m.get('CpuResource')

        if m.get('CronExpression') is not None:
            self.cron_expression = m.get('CronExpression')

        if m.get('CustomCronExpression') is not None:
            self.custom_cron_expression = m.get('CustomCronExpression')

        if m.get('CustomScheduleConfig') is not None:
            temp_model = main_models.UpdateBatchTaskRequestUpdateCommandCustomScheduleConfig()
            self.custom_schedule_config = temp_model.from_map(m.get('CustomScheduleConfig'))

        if m.get('DataSourceCatalog') is not None:
            self.data_source_catalog = m.get('DataSourceCatalog')

        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('DataSourceSchema') is not None:
            self.data_source_schema = m.get('DataSourceSchema')

        if m.get('DevHttpPath') is not None:
            self.dev_http_path = m.get('DevHttpPath')

        if m.get('DevResourceGroupId') is not None:
            self.dev_resource_group_id = m.get('DevResourceGroupId')

        if m.get('DevelopOwnerIdList') is not None:
            self.develop_owner_id_list = m.get('DevelopOwnerIdList')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('ExecuteRerunConfig') is not None:
            temp_model = main_models.UpdateBatchTaskRequestUpdateCommandExecuteRerunConfig()
            self.execute_rerun_config = temp_model.from_map(m.get('ExecuteRerunConfig'))

        if m.get('ExecuteTimeOutConfig') is not None:
            temp_model = main_models.UpdateBatchTaskRequestUpdateCommandExecuteTimeOutConfig()
            self.execute_time_out_config = temp_model.from_map(m.get('ExecuteTimeOutConfig'))

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('MemoryResource') is not None:
            self.memory_resource = m.get('MemoryResource')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NodeDescription') is not None:
            self.node_description = m.get('NodeDescription')

        if m.get('NodeOutputNameList') is not None:
            self.node_output_name_list = m.get('NodeOutputNameList')

        if m.get('NodeStatus') is not None:
            self.node_status = m.get('NodeStatus')

        if m.get('OpsOwnerIdList') is not None:
            self.ops_owner_id_list = m.get('OpsOwnerIdList')

        self.param_list = []
        if m.get('ParamList') is not None:
            for k1 in m.get('ParamList'):
                temp_model = main_models.UpdateBatchTaskRequestUpdateCommandParamList()
                self.param_list.append(temp_model.from_map(k1))

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('ProdHttpPath') is not None:
            self.prod_http_path = m.get('ProdHttpPath')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('PythonModuleList') is not None:
            self.python_module_list = m.get('PythonModuleList')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ResourceReferenceList') is not None:
            self.resource_reference_list = m.get('ResourceReferenceList')

        if m.get('RetryOnTimeoutEnable') is not None:
            self.retry_on_timeout_enable = m.get('RetryOnTimeoutEnable')

        if m.get('SchedulePeriod') is not None:
            self.schedule_period = m.get('SchedulePeriod')

        if m.get('SparkClientInfo') is not None:
            temp_model = main_models.UpdateBatchTaskRequestUpdateCommandSparkClientInfo()
            self.spark_client_info = temp_model.from_map(m.get('SparkClientInfo'))

        if m.get('SparkDynamicResourceSwitch') is not None:
            self.spark_dynamic_resource_switch = m.get('SparkDynamicResourceSwitch')

        if m.get('SparkResourceEffectScope') is not None:
            self.spark_resource_effect_scope = m.get('SparkResourceEffectScope')

        if m.get('SparkSqlResourceConfigMap') is not None:
            self.spark_sql_resource_config_map = m.get('SparkSqlResourceConfigMap')

        if m.get('TaskTagList') is not None:
            self.task_tag_list = m.get('TaskTagList')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        self.up_stream_list = []
        if m.get('UpStreamList') is not None:
            for k1 in m.get('UpStreamList'):
                temp_model = main_models.UpdateBatchTaskRequestUpdateCommandUpStreamList()
                self.up_stream_list.append(temp_model.from_map(k1))

        if m.get('ValidEndDate') is not None:
            self.valid_end_date = m.get('ValidEndDate')

        if m.get('ValidStartDate') is not None:
            self.valid_start_date = m.get('ValidStartDate')

        return self

class UpdateBatchTaskRequestUpdateCommandUpStreamList(DaraModel):
    def __init__(
        self,
        depend_period: main_models.UpdateBatchTaskRequestUpdateCommandUpStreamListDependPeriod = None,
        depend_strategy: str = None,
        field_list: List[str] = None,
        node_type: str = None,
        period_diff: int = None,
        source_node_enabled: bool = None,
        source_node_id: str = None,
        source_node_output_name: str = None,
        source_table_name: str = None,
    ):
        # The dependency period.
        self.depend_period = depend_period
        # The dependency strategy. Valid values:
        # - ALL: all
        # - FIRST: first
        # - LAST: last
        # - NEAR: nearest
        self.depend_strategy = depend_strategy
        # The dependent logical table fields.
        self.field_list = field_list
        # The type of the upstream dependency node. Valid values:
        # - PHYSICAL: physical node
        # - LOGICAL: logical table dependency
        self.node_type = node_type
        # The period difference. A value of 0 indicates a dependency on the same period. A positive number indicates a dependency on the previous N periods.
        # 
        # This parameter is required.
        self.period_diff = period_diff
        # Specifies whether the upstream node is enabled.
        self.source_node_enabled = source_node_enabled
        # The ID of the upstream node.
        self.source_node_id = source_node_id
        # The output name of the upstream node.
        # 
        # This parameter is required.
        self.source_node_output_name = source_node_output_name
        # The name of the input table.
        self.source_table_name = source_table_name

    def validate(self):
        if self.depend_period:
            self.depend_period.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.depend_period is not None:
            result['DependPeriod'] = self.depend_period.to_map()

        if self.depend_strategy is not None:
            result['DependStrategy'] = self.depend_strategy

        if self.field_list is not None:
            result['FieldList'] = self.field_list

        if self.node_type is not None:
            result['NodeType'] = self.node_type

        if self.period_diff is not None:
            result['PeriodDiff'] = self.period_diff

        if self.source_node_enabled is not None:
            result['SourceNodeEnabled'] = self.source_node_enabled

        if self.source_node_id is not None:
            result['SourceNodeId'] = self.source_node_id

        if self.source_node_output_name is not None:
            result['SourceNodeOutputName'] = self.source_node_output_name

        if self.source_table_name is not None:
            result['SourceTableName'] = self.source_table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DependPeriod') is not None:
            temp_model = main_models.UpdateBatchTaskRequestUpdateCommandUpStreamListDependPeriod()
            self.depend_period = temp_model.from_map(m.get('DependPeriod'))

        if m.get('DependStrategy') is not None:
            self.depend_strategy = m.get('DependStrategy')

        if m.get('FieldList') is not None:
            self.field_list = m.get('FieldList')

        if m.get('NodeType') is not None:
            self.node_type = m.get('NodeType')

        if m.get('PeriodDiff') is not None:
            self.period_diff = m.get('PeriodDiff')

        if m.get('SourceNodeEnabled') is not None:
            self.source_node_enabled = m.get('SourceNodeEnabled')

        if m.get('SourceNodeId') is not None:
            self.source_node_id = m.get('SourceNodeId')

        if m.get('SourceNodeOutputName') is not None:
            self.source_node_output_name = m.get('SourceNodeOutputName')

        if m.get('SourceTableName') is not None:
            self.source_table_name = m.get('SourceTableName')

        return self

class UpdateBatchTaskRequestUpdateCommandUpStreamListDependPeriod(DaraModel):
    def __init__(
        self,
        period_offset: int = None,
        period_type: str = None,
    ):
        # The period offset. This parameter is required when dependencyPeriodType is set to LAST_N_PERIOD.
        self.period_offset = period_offset
        # The dependency period type. Valid values:
        # - CURRENT_PERIOD: current period
        # - LAST_PERIOD: previous period
        # - LAST_N_PERIOD: last N days
        # - LAST_24_HOUR: last 24 hours
        # 
        # This parameter is required.
        self.period_type = period_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.period_offset is not None:
            result['PeriodOffset'] = self.period_offset

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PeriodOffset') is not None:
            self.period_offset = m.get('PeriodOffset')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        return self

class UpdateBatchTaskRequestUpdateCommandSparkClientInfo(DaraModel):
    def __init__(
        self,
        spark_client_version: str = None,
    ):
        # The version name of the Spark client.
        # 
        # This parameter is required.
        self.spark_client_version = spark_client_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.spark_client_version is not None:
            result['SparkClientVersion'] = self.spark_client_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SparkClientVersion') is not None:
            self.spark_client_version = m.get('SparkClientVersion')

        return self

class UpdateBatchTaskRequestUpdateCommandParamList(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The parameter name.
        # 
        # This parameter is required.
        self.key = key
        # The parameter value.
        # 
        # This parameter is required.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateBatchTaskRequestUpdateCommandExecuteTimeOutConfig(DaraModel):
    def __init__(
        self,
        custom_values: str = None,
        follow_system: bool = None,
    ):
        # The custom timeout period.
        self.custom_values = custom_values
        # Specifies whether to follow the system timeout configuration.
        self.follow_system = follow_system

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_values is not None:
            result['CustomValues'] = self.custom_values

        if self.follow_system is not None:
            result['FollowSystem'] = self.follow_system

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomValues') is not None:
            self.custom_values = m.get('CustomValues')

        if m.get('FollowSystem') is not None:
            self.follow_system = m.get('FollowSystem')

        return self

class UpdateBatchTaskRequestUpdateCommandExecuteRerunConfig(DaraModel):
    def __init__(
        self,
        custom_rerun_interval: str = None,
        custom_rerun_times: str = None,
        follow_system: bool = None,
    ):
        # The custom retry interval.
        self.custom_rerun_interval = custom_rerun_interval
        # The custom number of retries.
        self.custom_rerun_times = custom_rerun_times
        # Specifies whether to follow the system retry configuration.
        self.follow_system = follow_system

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_rerun_interval is not None:
            result['CustomRerunInterval'] = self.custom_rerun_interval

        if self.custom_rerun_times is not None:
            result['CustomRerunTimes'] = self.custom_rerun_times

        if self.follow_system is not None:
            result['FollowSystem'] = self.follow_system

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomRerunInterval') is not None:
            self.custom_rerun_interval = m.get('CustomRerunInterval')

        if m.get('CustomRerunTimes') is not None:
            self.custom_rerun_times = m.get('CustomRerunTimes')

        if m.get('FollowSystem') is not None:
            self.follow_system = m.get('FollowSystem')

        return self

class UpdateBatchTaskRequestUpdateCommandCustomScheduleConfig(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        interval: int = None,
        interval_unit: str = None,
        schedule_period: str = None,
        start_time: str = None,
    ):
        # The end time in the HH:mm format.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The custom interval.
        # 
        # This parameter is required.
        self.interval = interval
        # The interval unit. Valid values:
        # - MINUTE: Minute.
        # - HOUR: Hour.
        # 
        # This parameter is required.
        self.interval_unit = interval_unit
        # The scheduling period. Valid values:
        # - YEARLY: Yearly.
        # - MONTHLY: Monthly.
        # - WEEKLY: Weekly.
        # - DAILY: Daily.
        # - HOURLY: Hourly.
        # - MINUTELY: Minutely.
        # 
        # This parameter is required.
        self.schedule_period = schedule_period
        # The start time in the HH:mm format.
        # 
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.interval is not None:
            result['Interval'] = self.interval

        if self.interval_unit is not None:
            result['IntervalUnit'] = self.interval_unit

        if self.schedule_period is not None:
            result['SchedulePeriod'] = self.schedule_period

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Interval') is not None:
            self.interval = m.get('Interval')

        if m.get('IntervalUnit') is not None:
            self.interval_unit = m.get('IntervalUnit')

        if m.get('SchedulePeriod') is not None:
            self.schedule_period = m.get('SchedulePeriod')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

class UpdateBatchTaskRequestUpdateCommandContextParamList(DaraModel):
    def __init__(
        self,
        default_value: str = None,
        desc: str = None,
        param_key: str = None,
    ):
        # The default value.
        self.default_value = default_value
        # The parameter description.
        self.desc = desc
        # The parameter name.
        self.param_key = param_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_value is not None:
            result['DefaultValue'] = self.default_value

        if self.desc is not None:
            result['Desc'] = self.desc

        if self.param_key is not None:
            result['ParamKey'] = self.param_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultValue') is not None:
            self.default_value = m.get('DefaultValue')

        if m.get('Desc') is not None:
            self.desc = m.get('Desc')

        if m.get('ParamKey') is not None:
            self.param_key = m.get('ParamKey')

        return self

class UpdateBatchTaskRequestUpdateCommandConditionScheduleParamList(DaraModel):
    def __init__(
        self,
        condition_name: str = None,
        cron_expression: str = None,
        enable: bool = None,
        follow_schedule_param: bool = None,
        node_status: int = None,
        schedule_condition_json: str = None,
        schedule_time: str = None,
    ):
        # The name of the condition.
        self.condition_name = condition_name
        # The cron expression used after the condition is met.
        self.cron_expression = cron_expression
        # Specifies whether to enable the condition.
        self.enable = enable
        # Specifies whether to follow the primary scheduling parameters.
        self.follow_schedule_param = follow_schedule_param
        # The scheduling status of the node after the condition is met. Valid values:
        # - 1: Normal.
        # - 2: Paused.
        # - 3: Dry run.
        self.node_status = node_status
        # The JSON string of the conditional expression tree. The key names use lower camel case characters and must be parsed by the invoker.
        self.schedule_condition_json = schedule_condition_json
        # The scheduling time used after the condition is met.
        self.schedule_time = schedule_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition_name is not None:
            result['ConditionName'] = self.condition_name

        if self.cron_expression is not None:
            result['CronExpression'] = self.cron_expression

        if self.enable is not None:
            result['Enable'] = self.enable

        if self.follow_schedule_param is not None:
            result['FollowScheduleParam'] = self.follow_schedule_param

        if self.node_status is not None:
            result['NodeStatus'] = self.node_status

        if self.schedule_condition_json is not None:
            result['ScheduleConditionJson'] = self.schedule_condition_json

        if self.schedule_time is not None:
            result['ScheduleTime'] = self.schedule_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConditionName') is not None:
            self.condition_name = m.get('ConditionName')

        if m.get('CronExpression') is not None:
            self.cron_expression = m.get('CronExpression')

        if m.get('Enable') is not None:
            self.enable = m.get('Enable')

        if m.get('FollowScheduleParam') is not None:
            self.follow_schedule_param = m.get('FollowScheduleParam')

        if m.get('NodeStatus') is not None:
            self.node_status = m.get('NodeStatus')

        if m.get('ScheduleConditionJson') is not None:
            self.schedule_condition_json = m.get('ScheduleConditionJson')

        if m.get('ScheduleTime') is not None:
            self.schedule_time = m.get('ScheduleTime')

        return self

