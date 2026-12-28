# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_rocketmq20220801 import models as main_models
from darabonba.model import DaraModel

class ListMigrationOperationsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListMigrationOperationsResponseBodyData = None,
        dynamic_code: str = None,
        dynamic_message: str = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code.
        self.code = code
        # The response data.
        self.data = data
        # The dynamic error code.
        self.dynamic_code = dynamic_code
        # The dynamic error message.
        self.dynamic_message = dynamic_message
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The error message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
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
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.dynamic_code is not None:
            result['dynamicCode'] = self.dynamic_code

        if self.dynamic_message is not None:
            result['dynamicMessage'] = self.dynamic_message

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.ListMigrationOperationsResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('dynamicCode') is not None:
            self.dynamic_code = m.get('dynamicCode')

        if m.get('dynamicMessage') is not None:
            self.dynamic_message = m.get('dynamicMessage')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class ListMigrationOperationsResponseBodyData(DaraModel):
    def __init__(
        self,
        list: List[main_models.ListMigrationOperationsResponseBodyDataList] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The paginated data.
        self.list = list
        # The current page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The total number of records.
        self.total_count = total_count

    def validate(self):
        if self.list:
            for v1 in self.list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['list'] = []
        if self.list is not None:
            for k1 in self.list:
                result['list'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.list = []
        if m.get('list') is not None:
            for k1 in m.get('list'):
                temp_model = main_models.ListMigrationOperationsResponseBodyDataList()
                self.list.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListMigrationOperationsResponseBodyDataList(DaraModel):
    def __init__(
        self,
        business_status: str = None,
        create_time: str = None,
        create_timestamp: int = None,
        migration_id: int = None,
        operation_id: int = None,
        operation_key: str = None,
        operation_param: main_models.ListMigrationOperationsResponseBodyDataListOperationParam = None,
        operation_result: main_models.ListMigrationOperationsResponseBodyDataListOperationResult = None,
        operation_status: str = None,
        operation_type: str = None,
        stage_type: str = None,
        update_time: str = None,
        update_timestamp: int = None,
    ):
        # The business status of the operation.
        self.business_status = business_status
        # The creation time. The format is YYYY-MM-DD HH:mm:ss.
        self.create_time = create_time
        # The creation time.
        self.create_timestamp = create_timestamp
        # The ID of the migration.
        self.migration_id = migration_id
        # The ID of the migration operation.
        self.operation_id = operation_id
        # The primary key of the operation object.
        # 
        # 
        # > 
        # > - In the message migration stage, the operation object is the topic name.
        self.operation_key = operation_key
        # The operation parameters.
        self.operation_param = operation_param
        # The operation result.
        self.operation_result = operation_result
        # The operation status.
        self.operation_status = operation_status
        # The operation type.
        self.operation_type = operation_type
        # The type of the migration stage.
        self.stage_type = stage_type
        # The update time. The format is YYYY-MM-DD HH:mm:ss.
        self.update_time = update_time
        # The creation time.
        self.update_timestamp = update_timestamp

    def validate(self):
        if self.operation_param:
            self.operation_param.validate()
        if self.operation_result:
            self.operation_result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_status is not None:
            result['businessStatus'] = self.business_status

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.create_timestamp is not None:
            result['createTimestamp'] = self.create_timestamp

        if self.migration_id is not None:
            result['migrationId'] = self.migration_id

        if self.operation_id is not None:
            result['operationId'] = self.operation_id

        if self.operation_key is not None:
            result['operationKey'] = self.operation_key

        if self.operation_param is not None:
            result['operationParam'] = self.operation_param.to_map()

        if self.operation_result is not None:
            result['operationResult'] = self.operation_result.to_map()

        if self.operation_status is not None:
            result['operationStatus'] = self.operation_status

        if self.operation_type is not None:
            result['operationType'] = self.operation_type

        if self.stage_type is not None:
            result['stageType'] = self.stage_type

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        if self.update_timestamp is not None:
            result['updateTimestamp'] = self.update_timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('businessStatus') is not None:
            self.business_status = m.get('businessStatus')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('createTimestamp') is not None:
            self.create_timestamp = m.get('createTimestamp')

        if m.get('migrationId') is not None:
            self.migration_id = m.get('migrationId')

        if m.get('operationId') is not None:
            self.operation_id = m.get('operationId')

        if m.get('operationKey') is not None:
            self.operation_key = m.get('operationKey')

        if m.get('operationParam') is not None:
            temp_model = main_models.ListMigrationOperationsResponseBodyDataListOperationParam()
            self.operation_param = temp_model.from_map(m.get('operationParam'))

        if m.get('operationResult') is not None:
            temp_model = main_models.ListMigrationOperationsResponseBodyDataListOperationResult()
            self.operation_result = temp_model.from_map(m.get('operationResult'))

        if m.get('operationStatus') is not None:
            self.operation_status = m.get('operationStatus')

        if m.get('operationType') is not None:
            self.operation_type = m.get('operationType')

        if m.get('stageType') is not None:
            self.stage_type = m.get('stageType')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        if m.get('updateTimestamp') is not None:
            self.update_timestamp = m.get('updateTimestamp')

        return self

class ListMigrationOperationsResponseBodyDataListOperationResult(DaraModel):
    def __init__(
        self,
        result_data: Any = None,
    ):
        # The operation result.
        self.result_data = result_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.result_data is not None:
            result['resultData'] = self.result_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('resultData') is not None:
            self.result_data = m.get('resultData')

        return self

class ListMigrationOperationsResponseBodyDataListOperationParam(DaraModel):
    def __init__(
        self,
        param_data: Any = None,
    ):
        # The parameter information.
        self.param_data = param_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.param_data is not None:
            result['paramData'] = self.param_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('paramData') is not None:
            self.param_data = m.get('paramData')

        return self

