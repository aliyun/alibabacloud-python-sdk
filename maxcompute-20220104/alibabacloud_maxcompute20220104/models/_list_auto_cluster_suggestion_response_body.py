# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListAutoClusterSuggestionResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAutoClusterSuggestionResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The automatic clustering suggestions for the tenant.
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
            temp_model = main_models.ListAutoClusterSuggestionResponseBodyData()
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

class ListAutoClusterSuggestionResponseBodyData(DaraModel):
    def __init__(
        self,
        auto_cluster_list: List[main_models.ListAutoClusterSuggestionResponseBodyDataAutoClusterList] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The list of automatic clustering records on the current page.
        self.auto_cluster_list = auto_cluster_list
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 10.
        self.page_size = page_size
        # The total number of records that match the current query conditions.
        self.total_count = total_count

    def validate(self):
        if self.auto_cluster_list:
            for v1 in self.auto_cluster_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['autoClusterList'] = []
        if self.auto_cluster_list is not None:
            for k1 in self.auto_cluster_list:
                result['autoClusterList'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.auto_cluster_list = []
        if m.get('autoClusterList') is not None:
            for k1 in m.get('autoClusterList'):
                temp_model = main_models.ListAutoClusterSuggestionResponseBodyDataAutoClusterList()
                self.auto_cluster_list.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListAutoClusterSuggestionResponseBodyDataAutoClusterList(DaraModel):
    def __init__(
        self,
        benefit_job_count: int = None,
        bucket_num: int = None,
        cluster_key: List[str] = None,
        cluster_type: str = None,
        date: str = None,
        project: str = None,
        saved_cu: float = None,
        saved_shuffle: float = None,
        saved_time: float = None,
        schema: str = None,
        score: int = None,
        sort_key: List[str] = None,
        table: str = None,
    ):
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on it. The example is provided only to illustrate the data type.
        self.benefit_job_count = benefit_job_count
        # The number of buckets for the cluster.
        self.bucket_num = bucket_num
        # The list of cluster key column names.
        self.cluster_key = cluster_key
        # The recommended clustering type. A value of hash indicates hash clustering.
        self.cluster_type = cluster_type
        # The observation interval used to generate the suggestion. The returned value starts with the number of observation days.
        self.date = date
        # The name of the MaxCompute project.
        self.project = project
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on it. The example is provided only to illustrate the data type.
        self.saved_cu = saved_cu
        # The estimated net shuffle data volume saved, in GB. This value is calculated by subtracting the increased data volume on the write side from the saved data volume on the read side.
        self.saved_shuffle = saved_shuffle
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on it. The example is provided only to illustrate the data type.
        self.saved_time = saved_time
        # The name of the schema to which the table belongs.
        self.schema = schema
        # The recommendation score. The baseline score is 5, and points are deducted based on related jobs and observation data. A higher score indicates that the suggestion should be reviewed with higher priority.
        self.score = score
        # The list of sort key column names within the cluster.
        self.sort_key = sort_key
        # The name of the MaxCompute table.
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.benefit_job_count is not None:
            result['benefitJobCount'] = self.benefit_job_count

        if self.bucket_num is not None:
            result['bucketNum'] = self.bucket_num

        if self.cluster_key is not None:
            result['clusterKey'] = self.cluster_key

        if self.cluster_type is not None:
            result['clusterType'] = self.cluster_type

        if self.date is not None:
            result['date'] = self.date

        if self.project is not None:
            result['project'] = self.project

        if self.saved_cu is not None:
            result['savedCu'] = self.saved_cu

        if self.saved_shuffle is not None:
            result['savedShuffle'] = self.saved_shuffle

        if self.saved_time is not None:
            result['savedTime'] = self.saved_time

        if self.schema is not None:
            result['schema'] = self.schema

        if self.score is not None:
            result['score'] = self.score

        if self.sort_key is not None:
            result['sortKey'] = self.sort_key

        if self.table is not None:
            result['table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('benefitJobCount') is not None:
            self.benefit_job_count = m.get('benefitJobCount')

        if m.get('bucketNum') is not None:
            self.bucket_num = m.get('bucketNum')

        if m.get('clusterKey') is not None:
            self.cluster_key = m.get('clusterKey')

        if m.get('clusterType') is not None:
            self.cluster_type = m.get('clusterType')

        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('savedCu') is not None:
            self.saved_cu = m.get('savedCu')

        if m.get('savedShuffle') is not None:
            self.saved_shuffle = m.get('savedShuffle')

        if m.get('savedTime') is not None:
            self.saved_time = m.get('savedTime')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('score') is not None:
            self.score = m.get('score')

        if m.get('sortKey') is not None:
            self.sort_key = m.get('sortKey')

        if m.get('table') is not None:
            self.table = m.get('table')

        return self

