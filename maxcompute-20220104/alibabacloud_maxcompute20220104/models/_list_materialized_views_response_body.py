# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListMaterializedViewsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListMaterializedViewsResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The list of materialized views and pagination information.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique ID of the API request. You can provide this ID to troubleshoot API call issues.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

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
        if m.get('data') is not None:
            temp_model = main_models.ListMaterializedViewsResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListMaterializedViewsResponseBodyData(DaraModel):
    def __init__(
        self,
        materialized_view_list: List[main_models.ListMaterializedViewsResponseBodyDataMaterializedViewList] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The materialized views that meet the query conditions and their benefits.
        self.materialized_view_list = materialized_view_list
        # The current page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The total number of records that meet the conditions.
        self.total_count = total_count

    def validate(self):
        if self.materialized_view_list:
            for v1 in self.materialized_view_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['materializedViewList'] = []
        if self.materialized_view_list is not None:
            for k1 in self.materialized_view_list:
                result['materializedViewList'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.materialized_view_list = []
        if m.get('materializedViewList') is not None:
            for k1 in m.get('materializedViewList'):
                temp_model = main_models.ListMaterializedViewsResponseBodyDataMaterializedViewList()
                self.materialized_view_list.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListMaterializedViewsResponseBodyDataMaterializedViewList(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        enable_auto_refresh: bool = None,
        id: str = None,
        last_refresh_begin_time: int = None,
        last_refresh_end_time: int = None,
        life_cycle: str = None,
        name: str = None,
        owner: str = None,
        project: str = None,
        query: str = None,
        refresh_cron: str = None,
        refresh_history: List[main_models.ListMaterializedViewsResponseBodyDataMaterializedViewListRefreshHistory] = None,
        refresh_interval_minutes: int = None,
        saved_calculation: int = None,
        saved_calculation_last_day: int = None,
        saved_cu: float = None,
        saved_cu_last_day: float = None,
        saved_time: int = None,
        saved_time_last_day: int = None,
        schema: str = None,
        size: int = None,
        status: str = None,
        used_count: int = None,
        used_count_last_day: int = None,
    ):
        # The creation time of the materialized view. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.enable_auto_refresh = enable_auto_refresh
        # The recommendation ID corresponding to the materialized view.
        self.id = id
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.last_refresh_begin_time = last_refresh_begin_time
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.last_refresh_end_time = last_refresh_end_time
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.life_cycle = life_cycle
        # The name of the materialized view.
        self.name = name
        # The owner of the materialized view.
        self.owner = owner
        # The name of the MaxCompute project.
        self.project = project
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.query = query
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.refresh_cron = refresh_cron
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.refresh_history = refresh_history
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.refresh_interval_minutes = refresh_interval_minutes
        # The cumulative saved computing volume, calculated by multiplying the scan volume by the complexity.
        self.saved_calculation = saved_calculation
        # The saved computing volume on the previous statistical day, calculated by multiplying the scan volume by the complexity.
        self.saved_calculation_last_day = saved_calculation_last_day
        # The cumulative saved compute resource usage. Unit: CU hours.
        self.saved_cu = saved_cu
        # The saved compute resource usage on the previous statistical day. Unit: CU hours.
        self.saved_cu_last_day = saved_cu_last_day
        # The cumulative saved job computing duration. Unit: seconds.
        self.saved_time = saved_time
        # The saved job computing duration on the previous statistical day. Unit: seconds.
        self.saved_time_last_day = saved_time_last_day
        # The name of the schema to which the materialized view belongs.
        self.schema = schema
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.size = size
        # The creation status. Valid values: CREATED (the view is created), CREATING (the view is being created), NOT_CREATE (the view is not created), and UNKNOWN (the status is unknown).
        self.status = status
        # The cumulative number of times the materialized view is used by jobs.
        self.used_count = used_count
        # The number of times the materialized view was used by jobs on the previous statistical day.
        self.used_count_last_day = used_count_last_day

    def validate(self):
        if self.refresh_history:
            for v1 in self.refresh_history:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.enable_auto_refresh is not None:
            result['enableAutoRefresh'] = self.enable_auto_refresh

        if self.id is not None:
            result['id'] = self.id

        if self.last_refresh_begin_time is not None:
            result['lastRefreshBeginTime'] = self.last_refresh_begin_time

        if self.last_refresh_end_time is not None:
            result['lastRefreshEndTime'] = self.last_refresh_end_time

        if self.life_cycle is not None:
            result['lifeCycle'] = self.life_cycle

        if self.name is not None:
            result['name'] = self.name

        if self.owner is not None:
            result['owner'] = self.owner

        if self.project is not None:
            result['project'] = self.project

        if self.query is not None:
            result['query'] = self.query

        if self.refresh_cron is not None:
            result['refreshCron'] = self.refresh_cron

        result['refreshHistory'] = []
        if self.refresh_history is not None:
            for k1 in self.refresh_history:
                result['refreshHistory'].append(k1.to_map() if k1 else None)

        if self.refresh_interval_minutes is not None:
            result['refreshIntervalMinutes'] = self.refresh_interval_minutes

        if self.saved_calculation is not None:
            result['savedCalculation'] = self.saved_calculation

        if self.saved_calculation_last_day is not None:
            result['savedCalculationLastDay'] = self.saved_calculation_last_day

        if self.saved_cu is not None:
            result['savedCu'] = self.saved_cu

        if self.saved_cu_last_day is not None:
            result['savedCuLastDay'] = self.saved_cu_last_day

        if self.saved_time is not None:
            result['savedTime'] = self.saved_time

        if self.saved_time_last_day is not None:
            result['savedTimeLastDay'] = self.saved_time_last_day

        if self.schema is not None:
            result['schema'] = self.schema

        if self.size is not None:
            result['size'] = self.size

        if self.status is not None:
            result['status'] = self.status

        if self.used_count is not None:
            result['usedCount'] = self.used_count

        if self.used_count_last_day is not None:
            result['usedCountLastDay'] = self.used_count_last_day

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('enableAutoRefresh') is not None:
            self.enable_auto_refresh = m.get('enableAutoRefresh')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('lastRefreshBeginTime') is not None:
            self.last_refresh_begin_time = m.get('lastRefreshBeginTime')

        if m.get('lastRefreshEndTime') is not None:
            self.last_refresh_end_time = m.get('lastRefreshEndTime')

        if m.get('lifeCycle') is not None:
            self.life_cycle = m.get('lifeCycle')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('query') is not None:
            self.query = m.get('query')

        if m.get('refreshCron') is not None:
            self.refresh_cron = m.get('refreshCron')

        self.refresh_history = []
        if m.get('refreshHistory') is not None:
            for k1 in m.get('refreshHistory'):
                temp_model = main_models.ListMaterializedViewsResponseBodyDataMaterializedViewListRefreshHistory()
                self.refresh_history.append(temp_model.from_map(k1))

        if m.get('refreshIntervalMinutes') is not None:
            self.refresh_interval_minutes = m.get('refreshIntervalMinutes')

        if m.get('savedCalculation') is not None:
            self.saved_calculation = m.get('savedCalculation')

        if m.get('savedCalculationLastDay') is not None:
            self.saved_calculation_last_day = m.get('savedCalculationLastDay')

        if m.get('savedCu') is not None:
            self.saved_cu = m.get('savedCu')

        if m.get('savedCuLastDay') is not None:
            self.saved_cu_last_day = m.get('savedCuLastDay')

        if m.get('savedTime') is not None:
            self.saved_time = m.get('savedTime')

        if m.get('savedTimeLastDay') is not None:
            self.saved_time_last_day = m.get('savedTimeLastDay')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('usedCount') is not None:
            self.used_count = m.get('usedCount')

        if m.get('usedCountLastDay') is not None:
            self.used_count_last_day = m.get('usedCountLastDay')

        return self

class ListMaterializedViewsResponseBodyDataMaterializedViewListRefreshHistory(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        inst_id: str = None,
        start_time: int = None,
        status: str = None,
    ):
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.end_time = end_time
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.inst_id = inst_id
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.start_time = start_time
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.inst_id is not None:
            result['instId'] = self.inst_id

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('instId') is not None:
            self.inst_id = m.get('instId')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

