# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListAutoClusterJobInfoResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAutoClusterJobInfoResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The query results of the actual benefits of auto-clustering by job signature.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. Provide this identifier when troubleshooting issues.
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
            temp_model = main_models.ListAutoClusterJobInfoResponseBodyData()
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

class ListAutoClusterJobInfoResponseBodyData(DaraModel):
    def __init__(
        self,
        auto_cluster_job_list: List[main_models.ListAutoClusterJobInfoResponseBodyDataAutoClusterJobList] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The list of job benefit records on the current page.
        self.auto_cluster_job_list = auto_cluster_job_list
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 10.
        self.page_size = page_size
        # The total number of records that match the current query conditions.
        self.total_count = total_count

    def validate(self):
        if self.auto_cluster_job_list:
            for v1 in self.auto_cluster_job_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['autoClusterJobList'] = []
        if self.auto_cluster_job_list is not None:
            for k1 in self.auto_cluster_job_list:
                result['autoClusterJobList'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.auto_cluster_job_list = []
        if m.get('autoClusterJobList') is not None:
            for k1 in m.get('autoClusterJobList'):
                temp_model = main_models.ListAutoClusterJobInfoResponseBodyDataAutoClusterJobList()
                self.auto_cluster_job_list.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListAutoClusterJobInfoResponseBodyDataAutoClusterJobList(DaraModel):
    def __init__(
        self,
        ext_node_id: str = None,
        inst_id: str = None,
        priority: int = None,
        project: str = None,
        saved_cu: float = None,
        saved_shuffle: float = None,
        saved_time: float = None,
        signature: str = None,
    ):
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on this field. The example is provided only to illustrate the data type.
        self.ext_node_id = ext_node_id
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on this field. The example is provided only to illustrate the data type.
        self.inst_id = inst_id
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on this field. The example is provided only to illustrate the data type.
        self.priority = priority
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on this field. The example is provided only to illustrate the data type.
        self.project = project
        # The compute resources saved by auto-clustering, in CU hours.
        self.saved_cu = saved_cu
        # The shuffle data volume saved by auto-clustering, in GB.
        self.saved_shuffle = saved_shuffle
        # The job duration saved by auto-clustering, in seconds.
        self.saved_time = saved_time
        # The job signature, which is used to identify similar jobs.
        self.signature = signature

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ext_node_id is not None:
            result['extNodeId'] = self.ext_node_id

        if self.inst_id is not None:
            result['instId'] = self.inst_id

        if self.priority is not None:
            result['priority'] = self.priority

        if self.project is not None:
            result['project'] = self.project

        if self.saved_cu is not None:
            result['savedCu'] = self.saved_cu

        if self.saved_shuffle is not None:
            result['savedShuffle'] = self.saved_shuffle

        if self.saved_time is not None:
            result['savedTime'] = self.saved_time

        if self.signature is not None:
            result['signature'] = self.signature

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('extNodeId') is not None:
            self.ext_node_id = m.get('extNodeId')

        if m.get('instId') is not None:
            self.inst_id = m.get('instId')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('savedCu') is not None:
            self.saved_cu = m.get('savedCu')

        if m.get('savedShuffle') is not None:
            self.saved_shuffle = m.get('savedShuffle')

        if m.get('savedTime') is not None:
            self.saved_time = m.get('savedTime')

        if m.get('signature') is not None:
            self.signature = m.get('signature')

        return self

