# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_nas20170626 import models as main_models
from darabonba.model import DaraModel

class DescribeDataFlowTasksRequest(DaraModel):
    def __init__(
        self,
        file_system_id: str = None,
        filters: List[main_models.DescribeDataFlowTasksRequestFilters] = None,
        max_results: int = None,
        next_token: str = None,
        with_reports: bool = None,
    ):
        # The ID of the file system.
        # 
        # - General-purpose CPFS: must start with `cpfs-`, for example, cpfs-099394bd928c****.
        # 
        # - CPFS for Lingjun: must start with `bmcpfs-`, for example, bmcpfs-290w65p03ok64ya****.
        # 
        # This parameter is required.
        self.file_system_id = file_system_id
        # The collection of filter keys.
        self.filters = filters
        # The maximum number of results to return per query.
        # 
        # Valid values: 10 to 100.
        # 
        # Default value: 20.
        self.max_results = max_results
        # The token used to retrieve the next page of results when the returned results are truncated.
        self.next_token = next_token
        # Specifies whether to query report information.
        # 
        # - True: Queries reports. This is the default value.
        # - False: Does not query reports.
        # 
        # > - Setting this parameter to false can speed up the query.
        # > - This parameter is supported only by CPFS for Lingjun.
        self.with_reports = with_reports

    def validate(self):
        if self.filters:
            for v1 in self.filters:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        result['Filters'] = []
        if self.filters is not None:
            for k1 in self.filters:
                result['Filters'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.with_reports is not None:
            result['WithReports'] = self.with_reports

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        self.filters = []
        if m.get('Filters') is not None:
            for k1 in m.get('Filters'):
                temp_model = main_models.DescribeDataFlowTasksRequestFilters()
                self.filters.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('WithReports') is not None:
            self.with_reports = m.get('WithReports')

        return self

class DescribeDataFlowTasksRequestFilters(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The name of the filter key.
        # 
        # Valid values:
        # 
        # - DataFlowIds: Filters by data flow ID.
        # - TaskIds: Filters by data flow task ID.
        # - Originator: Filters by the originator of the data flow task.
        # - TaskActions: Filters by the type of the data flow task.
        # - DataTypes: Filters by the data type of the data flow task.
        # - Status: Filters by the data flow status.
        # - CreateTimeBegin: Filters data flow tasks created after a specified time.
        # - CreateTimeEnd: Filters data flow tasks created before a specified time.
        # - StartTimeBegin: Filters data flow tasks started after a specified time.
        # - StartTimeEnd: Filters data flow tasks started before a specified time.
        # - EndTimeBegin: Filters data flow tasks ended after a specified time.
        # - EndTimeEnd: Filters data flow tasks ended before a specified time.
        self.key = key
        # The value of the filter key. This parameter does not support wildcards.
        # 
        # - When Key is set to DataFlowIds, Value is set to a data flow ID or a part of a data flow ID. You can specify one or more data flow IDs. A maximum of 10 data flow IDs can be specified. Example: `df-194433a5be31****` or `df-194433a512a2****,df-234533a5be31****`.
        # - When Key is set to TaskId, Value is set to a data flow task ID or a part of a data flow task ID. You can specify one or more data flow task IDs. A maximum of 10 data flow task IDs can be specified. Example: `task-38aa8e890f45****` or `task-38aa8e890f45****,task-29ae8e890f45****`.
        # - When Key is set to TaskActions, Value is set to the type of the data flow task. Valid values: **Import**, **Export**, **Evict**, **Inventory**, **StreamImport**, and **StreamExport**. Combined queries are supported. Currently, CPFS for Lingjun supports only Import, Export, StreamImport, and StreamExport. StreamImport and StreamExport are supported only in CPFS for Lingjun 2.6.0 and later.
        # - When Key is set to DataTypes, Value is set to the data type of the data flow task. Valid values: MetaAndData, Metadata, and Data. Combined queries are supported.
        # - When Key is set to Originator, Value is set to the originator of the data flow task. Valid values: User and System.
        # - When Key is set to Status, Value is set to the status of the data flow task. Valid values: Pending, Executing, Failed, Completed, Canceling, and Canceled. Combined queries are supported.
        # - When Key is set to CreateTimeBegin, Value is set to the minimum creation time of the data flow task. Format: `yyyy-MM-ddThh:mmZ`.
        # - When Key is set to CreateTimeEnd, Value is set to the maximum creation time of the data flow task. Format: `yyyy-MM-ddThh:mmZ`.
        # - When Key is set to StartTimeBegin, Value is set to the minimum start time of the data flow task. Format: `yyyy-MM-ddThh:mmZ`.
        # - When Key is set to StartTimeEnd, Value is set to the maximum start time of the data flow task. Format: `yyyy-MM-ddThh:mmZ`.
        # - When Key is set to EndTimeBegin, Value is set to the minimum end time of the data flow task. Format: `yyyy-MM-ddThh:mmZ`.
        # - When Key is set to EndTimeEnd, Value is set to the maximum end time of the data flow task. Format: `yyyy-MM-ddThh:mmZ`.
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

