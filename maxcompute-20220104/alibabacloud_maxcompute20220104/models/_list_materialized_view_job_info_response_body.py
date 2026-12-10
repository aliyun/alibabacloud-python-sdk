# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListMaterializedViewJobInfoResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListMaterializedViewJobInfoResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The details and pagination information of materialized view jobs.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. Provide this identifier when troubleshooting API call issues.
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
            temp_model = main_models.ListMaterializedViewJobInfoResponseBodyData()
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

class ListMaterializedViewJobInfoResponseBodyData(DaraModel):
    def __init__(
        self,
        materialized_view_job_info_list: List[main_models.ListMaterializedViewJobInfoResponseBodyDataMaterializedViewJobInfoList] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The jobs that use the materialized view and the associated benefits.
        self.materialized_view_job_info_list = materialized_view_job_info_list
        # The current page number.
        self.page_number = page_number
        # The current number of entries per page.
        self.page_size = page_size
        # The total number of records that meet the specified conditions.
        self.total_count = total_count

    def validate(self):
        if self.materialized_view_job_info_list:
            for v1 in self.materialized_view_job_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['materializedViewJobInfoList'] = []
        if self.materialized_view_job_info_list is not None:
            for k1 in self.materialized_view_job_info_list:
                result['materializedViewJobInfoList'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.materialized_view_job_info_list = []
        if m.get('materializedViewJobInfoList') is not None:
            for k1 in m.get('materializedViewJobInfoList'):
                temp_model = main_models.ListMaterializedViewJobInfoResponseBodyDataMaterializedViewJobInfoList()
                self.materialized_view_job_info_list.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListMaterializedViewJobInfoResponseBodyDataMaterializedViewJobInfoList(DaraModel):
    def __init__(
        self,
        cost_calculation: int = None,
        cost_cu: float = None,
        cost_time: int = None,
        ext_node_id: str = None,
        ext_project_id: str = None,
        ext_task_id: str = None,
        inst_id: str = None,
        mv_name: str = None,
        mv_project: str = None,
        mv_schema: str = None,
        project: str = None,
        saved_calculation: int = None,
        saved_cu: float = None,
        saved_time: int = None,
        tenant_id: str = None,
    ):
        # The computation volume consumed by the job, which is calculated by multiplying the scanned data volume by the complexity.
        self.cost_calculation = cost_calculation
        # The amount of compute resources consumed by the job, in CU hours.
        self.cost_cu = cost_cu
        # The running duration of the job, in seconds.
        self.cost_time = cost_time
        # The node ID in the external scheduling system. This field can be omitted if no scheduling node is associated.
        self.ext_node_id = ext_node_id
        # The project ID in the external scheduling system. This field can be omitted if no scheduling project is associated.
        self.ext_project_id = ext_project_id
        # The task ID in the external scheduling system. This field can be omitted if no scheduling task is associated.
        self.ext_task_id = ext_task_id
        # The ID of the job instance that uses the materialized view.
        self.inst_id = inst_id
        # The name of the materialized view.
        self.mv_name = mv_name
        # The name of the MaxCompute project.
        self.mv_project = mv_project
        # The name of the schema to which the materialized view belongs.
        self.mv_schema = mv_schema
        # The project to which the job instance belongs.
        self.project = project
        # The computation volume saved by using the materialized view, which is calculated by multiplying the scanned data volume by the complexity.
        self.saved_calculation = saved_calculation
        # The amount of compute resources saved by using the view, in CU hours.
        self.saved_cu = saved_cu
        # The job running duration saved by using the materialized view, in seconds.
        self.saved_time = saved_time
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cost_calculation is not None:
            result['costCalculation'] = self.cost_calculation

        if self.cost_cu is not None:
            result['costCu'] = self.cost_cu

        if self.cost_time is not None:
            result['costTime'] = self.cost_time

        if self.ext_node_id is not None:
            result['extNodeId'] = self.ext_node_id

        if self.ext_project_id is not None:
            result['extProjectId'] = self.ext_project_id

        if self.ext_task_id is not None:
            result['extTaskId'] = self.ext_task_id

        if self.inst_id is not None:
            result['instId'] = self.inst_id

        if self.mv_name is not None:
            result['mvName'] = self.mv_name

        if self.mv_project is not None:
            result['mvProject'] = self.mv_project

        if self.mv_schema is not None:
            result['mvSchema'] = self.mv_schema

        if self.project is not None:
            result['project'] = self.project

        if self.saved_calculation is not None:
            result['savedCalculation'] = self.saved_calculation

        if self.saved_cu is not None:
            result['savedCu'] = self.saved_cu

        if self.saved_time is not None:
            result['savedTime'] = self.saved_time

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('costCalculation') is not None:
            self.cost_calculation = m.get('costCalculation')

        if m.get('costCu') is not None:
            self.cost_cu = m.get('costCu')

        if m.get('costTime') is not None:
            self.cost_time = m.get('costTime')

        if m.get('extNodeId') is not None:
            self.ext_node_id = m.get('extNodeId')

        if m.get('extProjectId') is not None:
            self.ext_project_id = m.get('extProjectId')

        if m.get('extTaskId') is not None:
            self.ext_task_id = m.get('extTaskId')

        if m.get('instId') is not None:
            self.inst_id = m.get('instId')

        if m.get('mvName') is not None:
            self.mv_name = m.get('mvName')

        if m.get('mvProject') is not None:
            self.mv_project = m.get('mvProject')

        if m.get('mvSchema') is not None:
            self.mv_schema = m.get('mvSchema')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('savedCalculation') is not None:
            self.saved_calculation = m.get('savedCalculation')

        if m.get('savedCu') is not None:
            self.saved_cu = m.get('savedCu')

        if m.get('savedTime') is not None:
            self.saved_time = m.get('savedTime')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

