# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class SetTableStorageTierResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.SetTableStorageTierResponseBodyData] = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The list of tables or partitions for which the storage tier configuration failed. An empty list is returned if all operations succeed.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. You can use this ID to troubleshoot issues.
        self.request_id = request_id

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
        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.SetTableStorageTierResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class SetTableStorageTierResponseBodyData(DaraModel):
    def __init__(
        self,
        error_message: str = None,
        partition_spec: str = None,
        schema_name: str = None,
        storage_tier: str = None,
        table_name: str = None,
    ):
        # The cause of the failure.
        self.error_message = error_message
        # The partition expression.
        self.partition_spec = partition_spec
        # The name of the schema.
        self.schema_name = schema_name
        # The target storage tier.
        self.storage_tier = storage_tier
        # The name of the table.
        self.table_name = table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.partition_spec is not None:
            result['partitionSpec'] = self.partition_spec

        if self.schema_name is not None:
            result['schemaName'] = self.schema_name

        if self.storage_tier is not None:
            result['storageTier'] = self.storage_tier

        if self.table_name is not None:
            result['tableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('partitionSpec') is not None:
            self.partition_spec = m.get('partitionSpec')

        if m.get('schemaName') is not None:
            self.schema_name = m.get('schemaName')

        if m.get('storageTier') is not None:
            self.storage_tier = m.get('storageTier')

        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')

        return self

