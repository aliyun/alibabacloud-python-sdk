# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExecuteSparkWarehouseBatchSQLRequest(DaraModel):
    def __init__(
        self,
        agency: str = None,
        dbcluster_id: str = None,
        execute_result_limit: int = None,
        execute_time_limit_in_seconds: int = None,
        query: str = None,
        resource_group_name: str = None,
        runtime_config: str = None,
        schema: str = None,
    ):
        # The client type specified by the customer for the submission. It can be any valid English string, such as Aliyun Dataworks.
        self.agency = agency
        # The cluster ID.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The maximum amount of sampled data to be written to OSS. Unit: MB. Default value: 4096. Because the size of compressed files is difficult to estimate accurately, the actual amount of data written to OSS will be less than the configured value.
        self.execute_result_limit = execute_result_limit
        # The maximum allowed execution duration. Unit: seconds. If a batch of SQL statements fails to be executed successfully for a long time after submission, it is marked as a timeout failure. Default value: 360000, which is equivalent to 100 hours.
        self.execute_time_limit_in_seconds = execute_time_limit_in_seconds
        # The SQL statements to be executed in batches. Separate multiple SQL statements with semicolons (;). The execution engine executes these SQL statements sequentially in the same session.
        # 
        # This parameter is required.
        self.query = query
        # The resource group name.
        # 
        # This parameter is required.
        self.resource_group_name = resource_group_name
        # The additional runtime parameters for SQL execution. The input must be a JSON string.
        # 
        # You can specify all runtime SQL configurations documented in the official Apache Spark documentation.
        # 
        # This parameter also includes control parameters for the current API to control the behavior of writing data to OSS. The descriptions are as follows:
        # 
        # ‒ `spark.adb.sqlOutputFormat`: the file format of the data written to OSS. Default value: `CSV`. Valid values: `CSV` and `JSON`.
        # 
        # ‒ `spark.adb.sqlOutputPartitions`: the number of partitions for the SQL results written to OSS. Default value: 1.
        # 
        # ‒ `spark.adb.sqlOutputLocation`: the OSS path to which the data is written. The sampled SQL execution results are written to this path. If this parameter is left empty, the sampled SQL execution results are not written to OSS.
        # 
        # ‒ `spark.adb.sqlIgnorePersistError`: specifies whether to ignore errors that occur when writing sampled results. Default value: `false`. If this parameter is set to `true`, the execution process is not interrupted when the SQL statement is executed successfully but the sampled results fail to be written to OSS.
        self.runtime_config = runtime_config
        # The database name.
        self.schema = schema

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agency is not None:
            result['Agency'] = self.agency

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.execute_result_limit is not None:
            result['ExecuteResultLimit'] = self.execute_result_limit

        if self.execute_time_limit_in_seconds is not None:
            result['ExecuteTimeLimitInSeconds'] = self.execute_time_limit_in_seconds

        if self.query is not None:
            result['Query'] = self.query

        if self.resource_group_name is not None:
            result['ResourceGroupName'] = self.resource_group_name

        if self.runtime_config is not None:
            result['RuntimeConfig'] = self.runtime_config

        if self.schema is not None:
            result['Schema'] = self.schema

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Agency') is not None:
            self.agency = m.get('Agency')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('ExecuteResultLimit') is not None:
            self.execute_result_limit = m.get('ExecuteResultLimit')

        if m.get('ExecuteTimeLimitInSeconds') is not None:
            self.execute_time_limit_in_seconds = m.get('ExecuteTimeLimitInSeconds')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('ResourceGroupName') is not None:
            self.resource_group_name = m.get('ResourceGroupName')

        if m.get('RuntimeConfig') is not None:
            self.runtime_config = m.get('RuntimeConfig')

        if m.get('Schema') is not None:
            self.schema = m.get('Schema')

        return self

