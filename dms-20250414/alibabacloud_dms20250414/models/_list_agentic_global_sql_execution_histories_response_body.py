# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_dms20250414 import models as main_models
from darabonba.model import DaraModel

class ListAgenticGlobalSqlExecutionHistoriesResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListAgenticGlobalSqlExecutionHistoriesResponseBodyData] = None,
        error_code: str = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The list of SQL execution history.
        self.data = data
        # The error code. This parameter is empty when the request is successful.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_message = error_message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # - true: The request is successful.
        # - false: The request fails.
        self.success = success
        # The total number of entries that meet the conditions.
        self.total_count = total_count

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListAgenticGlobalSqlExecutionHistoriesResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListAgenticGlobalSqlExecutionHistoriesResponseBodyData(DaraModel):
    def __init__(
        self,
        actor_id: str = None,
        actor_name: str = None,
        actor_type: str = None,
        affected_rows: int = None,
        agent_owner_id: str = None,
        api_id: str = None,
        api_name: str = None,
        catalog_uuid: str = None,
        client_ip: str = None,
        cost: int = None,
        database_search_name: str = None,
        database_uuid: str = None,
        error: str = None,
        executed_sql: str = None,
        execution_status: str = None,
        network_type: str = None,
        original_sql: str = None,
        protected_object_involved: bool = None,
        protected_objects: main_models.ListAgenticGlobalSqlExecutionHistoriesResponseBodyDataProtectedObjects = None,
        query_id: str = None,
        returned_rows: int = None,
        scenario: str = None,
        sql_type: str = None,
        start_time: str = None,
        workflow_id: str = None,
    ):
        # The ID of the actor. A user ID starts with usr_, and an agent ID starts with agt_.
        self.actor_id = actor_id
        # The name of the actor.
        self.actor_name = actor_name
        # The type of the actor. Valid values:
        # - HUMAN: User.
        # - AGENT: Agent.
        self.actor_type = actor_type
        # The number of affected rows.
        self.affected_rows = affected_rows
        # The ID of the user to which the agent belongs. The ID starts with usr_.
        self.agent_owner_id = agent_owner_id
        # The API ID of the data service.
        self.api_id = api_id
        # The name of the data service API.
        self.api_name = api_name
        # The catalog UUID to which the current execution belongs.
        self.catalog_uuid = catalog_uuid
        # The IP address of the client that initiates the execution, excluding the port. This parameter is empty in workflow scenarios or when it is not recorded.
        self.client_ip = client_ip
        # The execution duration of the SQL statement.
        self.cost = cost
        # The search name of the database.
        self.database_search_name = database_search_name
        # The database UUID to which the current execution belongs.
        self.database_uuid = database_uuid
        # The error message returned when the execution fails.
        self.error = error
        # The actually executed SQL statement.
        self.executed_sql = executed_sql
        # The execution status. Valid values:
        # - SUCCESS: The execution succeeded.
        # - FAILED: The execution failed.
        # - BLOCKED: The execution was blocked or not actually executed.
        self.execution_status = execution_status
        # The network type of the client for the current execution. Valid values: public, private, and internal. This parameter is empty when it is not recorded or cannot be identified. It is not inferred based on the client IP address.
        self.network_type = network_type
        # The original SQL statement.
        self.original_sql = original_sql
        # Indicates whether the current SQL statement involves protected objects. Valid values:
        # - true: The statement involves sensitive data.
        # - false: The statement explicitly does not involve sensitive data.
        # If this parameter is empty, it indicates that no authentication snapshot was available at the time or this field was not recorded in the history. An empty value cannot be considered as not involving sensitive data. Regular row-level authorization is not considered as involving sensitive data.
        self.protected_object_involved = protected_object_involved
        # The snapshot of protected objects at the time of the current execution, including sensitive columns and protected rows. This parameter is empty when no disposal list is available for auditing. If a list is available but no protected objects exist, Columns and Rows are empty arrays.
        self.protected_objects = protected_objects
        # The query ID of the current execution.
        self.query_id = query_id
        # The number of returned rows.
        self.returned_rows = returned_rows
        # The execution scenario. Valid values:
        # - AGENT_QUERY: The agent directly executes the SQL statement.
        # - WORKFLOW_QUERY: The SQL statement is asynchronously executed through a workflow.
        self.scenario = scenario
        # The SQL type.
        self.sql_type = sql_type
        # The start time of the execution. Format: yyyy-MM-dd HH:mm:ss.
        self.start_time = start_time
        # The workflow ID. This parameter may be empty in non-workflow scenarios.
        self.workflow_id = workflow_id

    def validate(self):
        if self.protected_objects:
            self.protected_objects.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actor_id is not None:
            result['ActorId'] = self.actor_id

        if self.actor_name is not None:
            result['ActorName'] = self.actor_name

        if self.actor_type is not None:
            result['ActorType'] = self.actor_type

        if self.affected_rows is not None:
            result['AffectedRows'] = self.affected_rows

        if self.agent_owner_id is not None:
            result['AgentOwnerId'] = self.agent_owner_id

        if self.api_id is not None:
            result['ApiId'] = self.api_id

        if self.api_name is not None:
            result['ApiName'] = self.api_name

        if self.catalog_uuid is not None:
            result['CatalogUuid'] = self.catalog_uuid

        if self.client_ip is not None:
            result['ClientIp'] = self.client_ip

        if self.cost is not None:
            result['Cost'] = self.cost

        if self.database_search_name is not None:
            result['DatabaseSearchName'] = self.database_search_name

        if self.database_uuid is not None:
            result['DatabaseUuid'] = self.database_uuid

        if self.error is not None:
            result['Error'] = self.error

        if self.executed_sql is not None:
            result['ExecutedSql'] = self.executed_sql

        if self.execution_status is not None:
            result['ExecutionStatus'] = self.execution_status

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.original_sql is not None:
            result['OriginalSql'] = self.original_sql

        if self.protected_object_involved is not None:
            result['ProtectedObjectInvolved'] = self.protected_object_involved

        if self.protected_objects is not None:
            result['ProtectedObjects'] = self.protected_objects.to_map()

        if self.query_id is not None:
            result['QueryId'] = self.query_id

        if self.returned_rows is not None:
            result['ReturnedRows'] = self.returned_rows

        if self.scenario is not None:
            result['Scenario'] = self.scenario

        if self.sql_type is not None:
            result['SqlType'] = self.sql_type

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.workflow_id is not None:
            result['WorkflowId'] = self.workflow_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActorId') is not None:
            self.actor_id = m.get('ActorId')

        if m.get('ActorName') is not None:
            self.actor_name = m.get('ActorName')

        if m.get('ActorType') is not None:
            self.actor_type = m.get('ActorType')

        if m.get('AffectedRows') is not None:
            self.affected_rows = m.get('AffectedRows')

        if m.get('AgentOwnerId') is not None:
            self.agent_owner_id = m.get('AgentOwnerId')

        if m.get('ApiId') is not None:
            self.api_id = m.get('ApiId')

        if m.get('ApiName') is not None:
            self.api_name = m.get('ApiName')

        if m.get('CatalogUuid') is not None:
            self.catalog_uuid = m.get('CatalogUuid')

        if m.get('ClientIp') is not None:
            self.client_ip = m.get('ClientIp')

        if m.get('Cost') is not None:
            self.cost = m.get('Cost')

        if m.get('DatabaseSearchName') is not None:
            self.database_search_name = m.get('DatabaseSearchName')

        if m.get('DatabaseUuid') is not None:
            self.database_uuid = m.get('DatabaseUuid')

        if m.get('Error') is not None:
            self.error = m.get('Error')

        if m.get('ExecutedSql') is not None:
            self.executed_sql = m.get('ExecutedSql')

        if m.get('ExecutionStatus') is not None:
            self.execution_status = m.get('ExecutionStatus')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('OriginalSql') is not None:
            self.original_sql = m.get('OriginalSql')

        if m.get('ProtectedObjectInvolved') is not None:
            self.protected_object_involved = m.get('ProtectedObjectInvolved')

        if m.get('ProtectedObjects') is not None:
            temp_model = main_models.ListAgenticGlobalSqlExecutionHistoriesResponseBodyDataProtectedObjects()
            self.protected_objects = temp_model.from_map(m.get('ProtectedObjects'))

        if m.get('QueryId') is not None:
            self.query_id = m.get('QueryId')

        if m.get('ReturnedRows') is not None:
            self.returned_rows = m.get('ReturnedRows')

        if m.get('Scenario') is not None:
            self.scenario = m.get('Scenario')

        if m.get('SqlType') is not None:
            self.sql_type = m.get('SqlType')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('WorkflowId') is not None:
            self.workflow_id = m.get('WorkflowId')

        return self

class ListAgenticGlobalSqlExecutionHistoriesResponseBodyDataProtectedObjects(DaraModel):
    def __init__(
        self,
        columns: List[main_models.ListAgenticGlobalSqlExecutionHistoriesResponseBodyDataProtectedObjectsColumns] = None,
        rows: List[main_models.ListAgenticGlobalSqlExecutionHistoriesResponseBodyDataProtectedObjectsRows] = None,
    ):
        # The snapshot of sensitive columns referenced by the current SQL statement. If AppliedMaskAlgoId is sys_none, it indicates that the statement involves sensitive data but was returned in plaintext based on the authorization at the time.
        self.columns = columns
        # The snapshot of protected rows hit by the current SQL statement. This list includes only protected rows with rule IDs. Regular row-level authorization is not included in this list.
        self.rows = rows

    def validate(self):
        if self.columns:
            for v1 in self.columns:
                 if v1:
                    v1.validate()
        if self.rows:
            for v1 in self.rows:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Columns'] = []
        if self.columns is not None:
            for k1 in self.columns:
                result['Columns'].append(k1.to_map() if k1 else None)

        result['Rows'] = []
        if self.rows is not None:
            for k1 in self.rows:
                result['Rows'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.columns = []
        if m.get('Columns') is not None:
            for k1 in m.get('Columns'):
                temp_model = main_models.ListAgenticGlobalSqlExecutionHistoriesResponseBodyDataProtectedObjectsColumns()
                self.columns.append(temp_model.from_map(k1))

        self.rows = []
        if m.get('Rows') is not None:
            for k1 in m.get('Rows'):
                temp_model = main_models.ListAgenticGlobalSqlExecutionHistoriesResponseBodyDataProtectedObjectsRows()
                self.rows.append(temp_model.from_map(k1))

        return self

class ListAgenticGlobalSqlExecutionHistoriesResponseBodyDataProtectedObjectsRows(DaraModel):
    def __init__(
        self,
        catalog_uuid: str = None,
        database: str = None,
        database_uuid: str = None,
        filter_applied: bool = None,
        injected_predicate: str = None,
        match_type: str = None,
        permission_status: str = None,
        row_rule_id: str = None,
        rule_name: str = None,
        table_name: str = None,
        un_authorized_predicate: str = None,
    ):
        # The catalog UUID to which the protected row belongs.
        self.catalog_uuid = catalog_uuid
        # The name of the database to which the protected row belongs.
        self.database = database
        # The database UUID to which the protected row belongs.
        self.database_uuid = database_uuid
        # Indicates whether the filter condition of the rule was injected for the current execution. A value of false indicates that the row was under control but the visitor was fully granted access.
        self.filter_applied = filter_applied
        # The filter predicate injected by the rule at the time. This parameter is empty when access is fully granted, denied, or obligations are not executed. It does not include regular row-level authorization predicates and does not use the final predicate after table-level merging.
        self.injected_predicate = injected_predicate
        # The rule match type, such as CONDITION or DIMENSION.
        self.match_type = match_type
        # The row permission evaluation result for the current execution. For CONDITION, the value is FULL or NONE. For DIMENSION, the value is FULL, PARTIAL, or NONE. An empty value indicates that the permission was not evaluated.
        self.permission_status = permission_status
        # The ID of the protected row rule.
        self.row_rule_id = row_rule_id
        # The name of the protected row rule.
        self.rule_name = rule_name
        # The name of the table to which the protected row belongs.
        self.table_name = table_name
        # The original rule configuration at the time of authentication. For CONDITION, it is the protection condition. For DIMENSION, it is an array of dimension columns. This is independent of whether the filter was injected. Regular row-level authorization does not have this configuration.
        self.un_authorized_predicate = un_authorized_predicate

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_uuid is not None:
            result['CatalogUuid'] = self.catalog_uuid

        if self.database is not None:
            result['Database'] = self.database

        if self.database_uuid is not None:
            result['DatabaseUuid'] = self.database_uuid

        if self.filter_applied is not None:
            result['FilterApplied'] = self.filter_applied

        if self.injected_predicate is not None:
            result['InjectedPredicate'] = self.injected_predicate

        if self.match_type is not None:
            result['MatchType'] = self.match_type

        if self.permission_status is not None:
            result['PermissionStatus'] = self.permission_status

        if self.row_rule_id is not None:
            result['RowRuleId'] = self.row_rule_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.un_authorized_predicate is not None:
            result['UnAuthorizedPredicate'] = self.un_authorized_predicate

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CatalogUuid') is not None:
            self.catalog_uuid = m.get('CatalogUuid')

        if m.get('Database') is not None:
            self.database = m.get('Database')

        if m.get('DatabaseUuid') is not None:
            self.database_uuid = m.get('DatabaseUuid')

        if m.get('FilterApplied') is not None:
            self.filter_applied = m.get('FilterApplied')

        if m.get('InjectedPredicate') is not None:
            self.injected_predicate = m.get('InjectedPredicate')

        if m.get('MatchType') is not None:
            self.match_type = m.get('MatchType')

        if m.get('PermissionStatus') is not None:
            self.permission_status = m.get('PermissionStatus')

        if m.get('RowRuleId') is not None:
            self.row_rule_id = m.get('RowRuleId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('UnAuthorizedPredicate') is not None:
            self.un_authorized_predicate = m.get('UnAuthorizedPredicate')

        return self

class ListAgenticGlobalSqlExecutionHistoriesResponseBodyDataProtectedObjectsColumns(DaraModel):
    def __init__(
        self,
        applied_mask_algo_id: str = None,
        applied_mask_algo_name: str = None,
        applied_mask_func_params: Dict[str, Any] = None,
        applied_mode: str = None,
        applied_reason: str = None,
        catalog_uuid: str = None,
        column_name: str = None,
        database_uuid: str = None,
        has_write_permission: bool = None,
        table_name: str = None,
        unauthorized_mask_algo_id: str = None,
        unauthorized_mask_algo_name: str = None,
    ):
        # The ID of the masking algorithm that took effect at the time. A value of sys_none indicates that plaintext was returned.
        self.applied_mask_algo_id = applied_mask_algo_id
        # The name of the masking algorithm that took effect at the time.
        self.applied_mask_algo_name = applied_mask_algo_name
        # The parameters of the masking algorithm that took effect at the time. The algorithm name and parameters use the values at the time of execution. Subsequent changes to the dictionary do not affect the historical display.
        self.applied_mask_func_params = applied_mask_func_params
        # The masking timing that took effect at the time. Valid values:
        # - PRE_QUERY: The source did not return plaintext.
        # - POST_QUERY: Masking was performed after the data was loaded into memory.
        # - PLAINTEXT: Plaintext was returned.
        self.applied_mode = applied_mode
        # The reason why the current masking algorithm took effect, such as UNAUTHORIZED_BASELINE or READ_GRANT_OVERRIDE. An empty value indicates that read permissions were not evaluated for the current execution, which does not mean that no permissions were granted.
        self.applied_reason = applied_reason
        # The catalog UUID to which the sensitive column belongs.
        self.catalog_uuid = catalog_uuid
        # The name of the sensitive column.
        self.column_name = column_name
        # The database UUID to which the sensitive column belongs.
        self.database_uuid = database_uuid
        # Indicates whether the current principal has write permissions on the protected column. A value of true or false indicates that the permission was evaluated for the current execution. An empty value indicates that the permission was not evaluated, such as SELECT statements that do not check write permissions.
        self.has_write_permission = has_write_permission
        # The name of the table to which the sensitive column belongs.
        self.table_name = table_name
        # The ID of the default masking algorithm when column read authorization is not granted. The configuration at the time is retained even if the authorization is overridden to plaintext.
        self.unauthorized_mask_algo_id = unauthorized_mask_algo_id
        # The name of the default masking algorithm when column read authorization is not granted.
        self.unauthorized_mask_algo_name = unauthorized_mask_algo_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.applied_mask_algo_id is not None:
            result['AppliedMaskAlgoId'] = self.applied_mask_algo_id

        if self.applied_mask_algo_name is not None:
            result['AppliedMaskAlgoName'] = self.applied_mask_algo_name

        if self.applied_mask_func_params is not None:
            result['AppliedMaskFuncParams'] = self.applied_mask_func_params

        if self.applied_mode is not None:
            result['AppliedMode'] = self.applied_mode

        if self.applied_reason is not None:
            result['AppliedReason'] = self.applied_reason

        if self.catalog_uuid is not None:
            result['CatalogUuid'] = self.catalog_uuid

        if self.column_name is not None:
            result['ColumnName'] = self.column_name

        if self.database_uuid is not None:
            result['DatabaseUuid'] = self.database_uuid

        if self.has_write_permission is not None:
            result['HasWritePermission'] = self.has_write_permission

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.unauthorized_mask_algo_id is not None:
            result['UnauthorizedMaskAlgoId'] = self.unauthorized_mask_algo_id

        if self.unauthorized_mask_algo_name is not None:
            result['UnauthorizedMaskAlgoName'] = self.unauthorized_mask_algo_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppliedMaskAlgoId') is not None:
            self.applied_mask_algo_id = m.get('AppliedMaskAlgoId')

        if m.get('AppliedMaskAlgoName') is not None:
            self.applied_mask_algo_name = m.get('AppliedMaskAlgoName')

        if m.get('AppliedMaskFuncParams') is not None:
            self.applied_mask_func_params = m.get('AppliedMaskFuncParams')

        if m.get('AppliedMode') is not None:
            self.applied_mode = m.get('AppliedMode')

        if m.get('AppliedReason') is not None:
            self.applied_reason = m.get('AppliedReason')

        if m.get('CatalogUuid') is not None:
            self.catalog_uuid = m.get('CatalogUuid')

        if m.get('ColumnName') is not None:
            self.column_name = m.get('ColumnName')

        if m.get('DatabaseUuid') is not None:
            self.database_uuid = m.get('DatabaseUuid')

        if m.get('HasWritePermission') is not None:
            self.has_write_permission = m.get('HasWritePermission')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('UnauthorizedMaskAlgoId') is not None:
            self.unauthorized_mask_algo_id = m.get('UnauthorizedMaskAlgoId')

        if m.get('UnauthorizedMaskAlgoName') is not None:
            self.unauthorized_mask_algo_name = m.get('UnauthorizedMaskAlgoName')

        return self

