# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSQLExecAuditLogRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        exec_state: str = None,
        op_user_name: str = None,
        page_number: int = None,
        page_size: int = None,
        search_name: str = None,
        sql_type: str = None,
        start_time: str = None,
        tid: int = None,
    ):
        # The end time of the operation.
        # > You can enter a fuzzy end time. The time format is YYYY-MM-DD hh:mm:ss. Keep the interval between the start time and the end time within one day to facilitate paginated retrieval and improve efficiency.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The execution status. Valid values:
        # - **-1**: Execution failed.
        # - **0**: Not executed.
        # - **2**: Executing.
        # - **-2**: Canceled.
        # - **1**: Execution succeeded.
        self.exec_state = exec_state
        # The nickname of the operator.
        self.op_user_name = op_user_name
        # The starting page number. Enter a valid page number. If the page number exceeds the total number of pages, the total number of records may not be 0, but the operation audit log list may be empty.
        self.page_number = page_number
        # The number of entries per page. Maximum value: 100.
        self.page_size = page_size
        # The search name.
        # > You can enter a database name as the search name. For instance-level SQL operations, you can enter an instance name.
        self.search_name = search_name
        # The SQL type. Valid values for common SQL types:
        # - **SELECT**: Query.
        # - **INSERT**: Insert.
        # - **DELETE**: Delete.
        # - **CREATE_TABLE**: Create a table.
        # 
        # > You can view more SQL type values in **Operation Audit** > **SQL Type** at the top of the console page.
        self.sql_type = sql_type
        # The start time of the operation.
        # 
        # > You can enter a fuzzy start time. The time format is YYYY-MM-DD hh:mm:ss.
        # 
        # This parameter is required.
        self.start_time = start_time
        # The tenant ID. You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) operation to obtain the value of this parameter.
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.exec_state is not None:
            result['ExecState'] = self.exec_state

        if self.op_user_name is not None:
            result['OpUserName'] = self.op_user_name

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.search_name is not None:
            result['SearchName'] = self.search_name

        if self.sql_type is not None:
            result['SqlType'] = self.sql_type

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ExecState') is not None:
            self.exec_state = m.get('ExecState')

        if m.get('OpUserName') is not None:
            self.op_user_name = m.get('OpUserName')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SearchName') is not None:
            self.search_name = m.get('SearchName')

        if m.get('SqlType') is not None:
            self.sql_type = m.get('SqlType')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

