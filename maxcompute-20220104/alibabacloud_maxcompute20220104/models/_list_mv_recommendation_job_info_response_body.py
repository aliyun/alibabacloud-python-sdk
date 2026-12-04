# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListMvRecommendationJobInfoResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListMvRecommendationJobInfoResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The jobs that may benefit from the recommendation and the pagination information.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique ID of the API request. You can use this ID to troubleshoot API call issues.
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
            temp_model = main_models.ListMvRecommendationJobInfoResponseBodyData()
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

class ListMvRecommendationJobInfoResponseBodyData(DaraModel):
    def __init__(
        self,
        mv_recommendation_job_info_list: List[main_models.ListMvRecommendationJobInfoResponseBodyDataMvRecommendationJobInfoList] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The details of the jobs associated with the materialized view recommendation.
        self.mv_recommendation_job_info_list = mv_recommendation_job_info_list
        # The current page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The total number of records that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.mv_recommendation_job_info_list:
            for v1 in self.mv_recommendation_job_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['mvRecommendationJobInfoList'] = []
        if self.mv_recommendation_job_info_list is not None:
            for k1 in self.mv_recommendation_job_info_list:
                result['mvRecommendationJobInfoList'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.mv_recommendation_job_info_list = []
        if m.get('mvRecommendationJobInfoList') is not None:
            for k1 in m.get('mvRecommendationJobInfoList'):
                temp_model = main_models.ListMvRecommendationJobInfoResponseBodyDataMvRecommendationJobInfoList()
                self.mv_recommendation_job_info_list.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListMvRecommendationJobInfoResponseBodyDataMvRecommendationJobInfoList(DaraModel):
    def __init__(
        self,
        execute_seconds: int = None,
        ext_node_id: str = None,
        ext_task_id: str = None,
        id: str = None,
        inst_id: str = None,
        owner: str = None,
        project: str = None,
        query: str = None,
        start_time: str = None,
    ):
        # The execution duration of the job, in seconds.
        self.execute_seconds = execute_seconds
        # The node ID in the external scheduling system.
        self.ext_node_id = ext_node_id
        # The task ID in the external scheduling system.
        self.ext_task_id = ext_task_id
        # The ID of the materialized view recommendation. You can obtain the ID from the recommendation list.
        self.id = id
        # The ID of the job instance associated with the recommendation.
        self.inst_id = inst_id
        # The name of the user to whom the job belongs.
        self.owner = owner
        # The name of the MaxCompute project.
        self.project = project
        # The SQL statement executed by the job.
        self.query = query
        # The start time of the job. The time is returned in the yyyy-MM-dd HH:mm:ss format and can include fractional seconds.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.execute_seconds is not None:
            result['executeSeconds'] = self.execute_seconds

        if self.ext_node_id is not None:
            result['extNodeId'] = self.ext_node_id

        if self.ext_task_id is not None:
            result['extTaskId'] = self.ext_task_id

        if self.id is not None:
            result['id'] = self.id

        if self.inst_id is not None:
            result['instId'] = self.inst_id

        if self.owner is not None:
            result['owner'] = self.owner

        if self.project is not None:
            result['project'] = self.project

        if self.query is not None:
            result['query'] = self.query

        if self.start_time is not None:
            result['startTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('executeSeconds') is not None:
            self.execute_seconds = m.get('executeSeconds')

        if m.get('extNodeId') is not None:
            self.ext_node_id = m.get('extNodeId')

        if m.get('extTaskId') is not None:
            self.ext_task_id = m.get('extTaskId')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('instId') is not None:
            self.inst_id = m.get('instId')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('query') is not None:
            self.query = m.get('query')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        return self

