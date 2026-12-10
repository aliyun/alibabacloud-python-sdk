# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_das20200116 import models as main_models
from darabonba.model import DaraModel

class DescribeTopKeysResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.DescribeTopKeysResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: str = None,
    ):
        # The response code.
        self.code = code
        # The TopKey detail query result, which includes the total number of entries, pagination information, and the detail list.
        self.data = data
        # The response message.
        self.message = message
        # The request ID, which is used to troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the request is successful. The value is true if the request is successful.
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
            temp_model = main_models.DescribeTopKeysResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeTopKeysResponseBodyData(DaraModel):
    def __init__(
        self,
        list: List[main_models.DescribeTopKeysResponseBodyDataList] = None,
        page_no: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The detail list, sorted in descending order of the time when the events occurred.
        self.list = list
        # The current page number.
        self.page_no = page_no
        # The number of entries returned on each page.
        self.page_size = page_size
        # The total number of details that meet the filter conditions.
        self.total = total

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
        result['List'] = []
        if self.list is not None:
            for k1 in self.list:
                result['List'].append(k1.to_map() if k1 else None)

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.list = []
        if m.get('List') is not None:
            for k1 in m.get('List'):
                temp_model = main_models.DescribeTopKeysResponseBodyDataList()
                self.list.append(temp_model.from_map(k1))

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class DescribeTopKeysResponseBodyDataList(DaraModel):
    def __init__(
        self,
        blocks_read: int = None,
        client_address: str = None,
        client_version: str = None,
        execute_time: str = None,
        method: str = None,
        operation: str = None,
        origin_time: int = None,
        primary_keys: str = None,
        qps: float = None,
        request: str = None,
        row_key: str = None,
        rt: float = None,
        table_name: str = None,
        throughput: float = None,
    ):
        # The number of data blocks read by the big call detail.
        self.blocks_read = blocks_read
        # The client address of the big call detail.
        self.client_address = client_address
        # The client version of the big call detail.
        self.client_version = client_version
        # The UTC time string of the time when the event occurred. The format follows RFC 3339, such as 2026-12-06T10:13:20Z.
        self.execute_time = execute_time
        # The request method of the big call detail.
        self.method = method
        # The operation type of the hotkey detail.
        self.operation = operation
        # The time when the event occurred. It is a UNIX timestamp in milliseconds.
        self.origin_time = origin_time
        # The primary key-value information of the hotkey detail.
        self.primary_keys = primary_keys
        # The number of accesses per second for the hotkey detail.
        self.qps = qps
        # The request content of the big call detail.
        self.request = request
        # The row primary key value of the hotkey detail. This field is not returned for big call details.
        self.row_key = row_key
        # The response time of the hotkey detail, in milliseconds.
        self.rt = rt
        # The name of the data table, in the format of namespace.table.
        self.table_name = table_name
        # The throughput of the hotkey detail, in KB/s.
        self.throughput = throughput

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.blocks_read is not None:
            result['BlocksRead'] = self.blocks_read

        if self.client_address is not None:
            result['ClientAddress'] = self.client_address

        if self.client_version is not None:
            result['ClientVersion'] = self.client_version

        if self.execute_time is not None:
            result['ExecuteTime'] = self.execute_time

        if self.method is not None:
            result['Method'] = self.method

        if self.operation is not None:
            result['Operation'] = self.operation

        if self.origin_time is not None:
            result['OriginTime'] = self.origin_time

        if self.primary_keys is not None:
            result['PrimaryKeys'] = self.primary_keys

        if self.qps is not None:
            result['Qps'] = self.qps

        if self.request is not None:
            result['Request'] = self.request

        if self.row_key is not None:
            result['RowKey'] = self.row_key

        if self.rt is not None:
            result['Rt'] = self.rt

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.throughput is not None:
            result['Throughput'] = self.throughput

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BlocksRead') is not None:
            self.blocks_read = m.get('BlocksRead')

        if m.get('ClientAddress') is not None:
            self.client_address = m.get('ClientAddress')

        if m.get('ClientVersion') is not None:
            self.client_version = m.get('ClientVersion')

        if m.get('ExecuteTime') is not None:
            self.execute_time = m.get('ExecuteTime')

        if m.get('Method') is not None:
            self.method = m.get('Method')

        if m.get('Operation') is not None:
            self.operation = m.get('Operation')

        if m.get('OriginTime') is not None:
            self.origin_time = m.get('OriginTime')

        if m.get('PrimaryKeys') is not None:
            self.primary_keys = m.get('PrimaryKeys')

        if m.get('Qps') is not None:
            self.qps = m.get('Qps')

        if m.get('Request') is not None:
            self.request = m.get('Request')

        if m.get('RowKey') is not None:
            self.row_key = m.get('RowKey')

        if m.get('Rt') is not None:
            self.rt = m.get('Rt')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('Throughput') is not None:
            self.throughput = m.get('Throughput')

        return self

