# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListAutoMvByProjectResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAutoMvByProjectResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The list of automatic materialized view benefits and the pagination information.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. Provide this identifier when troubleshooting call issues.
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
            temp_model = main_models.ListAutoMvByProjectResponseBodyData()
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

class ListAutoMvByProjectResponseBodyData(DaraModel):
    def __init__(
        self,
        auto_mv_info_list: List[main_models.ListAutoMvByProjectResponseBodyDataAutoMvInfoList] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The benefit records of automatic materialized views that meet the query conditions.
        self.auto_mv_info_list = auto_mv_info_list
        # The page number of the current query.
        self.page_number = page_number
        # The number of entries per page in the current query.
        self.page_size = page_size
        # The total number of records that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.auto_mv_info_list:
            for v1 in self.auto_mv_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['autoMvInfoList'] = []
        if self.auto_mv_info_list is not None:
            for k1 in self.auto_mv_info_list:
                result['autoMvInfoList'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.auto_mv_info_list = []
        if m.get('autoMvInfoList') is not None:
            for k1 in m.get('autoMvInfoList'):
                temp_model = main_models.ListAutoMvByProjectResponseBodyDataAutoMvInfoList()
                self.auto_mv_info_list.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListAutoMvByProjectResponseBodyDataAutoMvInfoList(DaraModel):
    def __init__(
        self,
        cost_storage: float = None,
        cost_storage_unit: str = None,
        count: int = None,
        create_time: int = None,
        mv: str = None,
        project: str = None,
        saved_calculation: float = None,
        saved_calculation_unit: str = None,
        saved_cu: float = None,
        saved_time: float = None,
        schema: str = None,
    ):
        # The amount of storage occupied by the view. The unit is specified by costStorageUnit.
        self.cost_storage = cost_storage
        # The unit of the storage occupied by the view.
        self.cost_storage_unit = cost_storage_unit
        # The number of times the automatic materialized view is used to accelerate jobs.
        self.count = count
        # The time when the view was created. The value is a UNIX timestamp in seconds.
        self.create_time = create_time
        # The name of the automatic materialized view.
        self.mv = mv
        # The name of the MaxCompute project.
        self.project = project
        # The amount of computation data saved. The unit is specified by savedCalculationUnit.
        self.saved_calculation = saved_calculation
        # The unit of the saved computation data.
        self.saved_calculation_unit = saved_calculation_unit
        # The amount of compute resources saved by using the automatic materialized view. Unit: CU hours.
        self.saved_cu = saved_cu
        # The job computation time saved. Unit: seconds.
        self.saved_time = saved_time
        # The name of the schema to which the view belongs.
        self.schema = schema

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cost_storage is not None:
            result['costStorage'] = self.cost_storage

        if self.cost_storage_unit is not None:
            result['costStorageUnit'] = self.cost_storage_unit

        if self.count is not None:
            result['count'] = self.count

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.mv is not None:
            result['mv'] = self.mv

        if self.project is not None:
            result['project'] = self.project

        if self.saved_calculation is not None:
            result['savedCalculation'] = self.saved_calculation

        if self.saved_calculation_unit is not None:
            result['savedCalculationUnit'] = self.saved_calculation_unit

        if self.saved_cu is not None:
            result['savedCu'] = self.saved_cu

        if self.saved_time is not None:
            result['savedTime'] = self.saved_time

        if self.schema is not None:
            result['schema'] = self.schema

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('costStorage') is not None:
            self.cost_storage = m.get('costStorage')

        if m.get('costStorageUnit') is not None:
            self.cost_storage_unit = m.get('costStorageUnit')

        if m.get('count') is not None:
            self.count = m.get('count')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('mv') is not None:
            self.mv = m.get('mv')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('savedCalculation') is not None:
            self.saved_calculation = m.get('savedCalculation')

        if m.get('savedCalculationUnit') is not None:
            self.saved_calculation_unit = m.get('savedCalculationUnit')

        if m.get('savedCu') is not None:
            self.saved_cu = m.get('savedCu')

        if m.get('savedTime') is not None:
            self.saved_time = m.get('savedTime')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        return self

