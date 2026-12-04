# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListSimilarJobInfosResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListSimilarJobInfosResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        self.data = data
        self.error_code = error_code
        self.error_msg = error_msg
        self.http_code = http_code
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
            temp_model = main_models.ListSimilarJobInfosResponseBodyData()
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

class ListSimilarJobInfosResponseBodyData(DaraModel):
    def __init__(
        self,
        job_info_list: List[main_models.ListSimilarJobInfosResponseBodyDataJobInfoList] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        self.job_info_list = job_info_list
        self.page_number = page_number
        self.page_size = page_size
        self.total_count = total_count

    def validate(self):
        if self.job_info_list:
            for v1 in self.job_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['jobInfoList'] = []
        if self.job_info_list is not None:
            for k1 in self.job_info_list:
                result['jobInfoList'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.job_info_list = []
        if m.get('jobInfoList') is not None:
            for k1 in m.get('jobInfoList'):
                temp_model = main_models.ListSimilarJobInfosResponseBodyDataJobInfoList()
                self.job_info_list.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListSimilarJobInfosResponseBodyDataJobInfoList(DaraModel):
    def __init__(
        self,
        cu: float = None,
        cu_usage: int = None,
        ext_node_id: str = None,
        ext_node_name: str = None,
        input_bytes: float = None,
        instance_id: str = None,
        job_owner: str = None,
        job_type: str = None,
        memory_usage: int = None,
        priority: int = None,
        project: str = None,
        quota_nickname: str = None,
        quota_type: str = None,
        running_time: int = None,
        signature: str = None,
        status: str = None,
        submitted_at_time: int = None,
        task_name: str = None,
        waiting_time: int = None,
    ):
        self.cu = cu
        self.cu_usage = cu_usage
        self.ext_node_id = ext_node_id
        self.ext_node_name = ext_node_name
        self.input_bytes = input_bytes
        self.instance_id = instance_id
        self.job_owner = job_owner
        self.job_type = job_type
        self.memory_usage = memory_usage
        self.priority = priority
        self.project = project
        self.quota_nickname = quota_nickname
        self.quota_type = quota_type
        self.running_time = running_time
        self.signature = signature
        self.status = status
        self.submitted_at_time = submitted_at_time
        self.task_name = task_name
        self.waiting_time = waiting_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cu is not None:
            result['cu'] = self.cu

        if self.cu_usage is not None:
            result['cuUsage'] = self.cu_usage

        if self.ext_node_id is not None:
            result['extNodeId'] = self.ext_node_id

        if self.ext_node_name is not None:
            result['extNodeName'] = self.ext_node_name

        if self.input_bytes is not None:
            result['inputBytes'] = self.input_bytes

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.job_owner is not None:
            result['jobOwner'] = self.job_owner

        if self.job_type is not None:
            result['jobType'] = self.job_type

        if self.memory_usage is not None:
            result['memoryUsage'] = self.memory_usage

        if self.priority is not None:
            result['priority'] = self.priority

        if self.project is not None:
            result['project'] = self.project

        if self.quota_nickname is not None:
            result['quotaNickname'] = self.quota_nickname

        if self.quota_type is not None:
            result['quotaType'] = self.quota_type

        if self.running_time is not None:
            result['runningTime'] = self.running_time

        if self.signature is not None:
            result['signature'] = self.signature

        if self.status is not None:
            result['status'] = self.status

        if self.submitted_at_time is not None:
            result['submittedAtTime'] = self.submitted_at_time

        if self.task_name is not None:
            result['taskName'] = self.task_name

        if self.waiting_time is not None:
            result['waitingTime'] = self.waiting_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cu') is not None:
            self.cu = m.get('cu')

        if m.get('cuUsage') is not None:
            self.cu_usage = m.get('cuUsage')

        if m.get('extNodeId') is not None:
            self.ext_node_id = m.get('extNodeId')

        if m.get('extNodeName') is not None:
            self.ext_node_name = m.get('extNodeName')

        if m.get('inputBytes') is not None:
            self.input_bytes = m.get('inputBytes')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('jobOwner') is not None:
            self.job_owner = m.get('jobOwner')

        if m.get('jobType') is not None:
            self.job_type = m.get('jobType')

        if m.get('memoryUsage') is not None:
            self.memory_usage = m.get('memoryUsage')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('quotaNickname') is not None:
            self.quota_nickname = m.get('quotaNickname')

        if m.get('quotaType') is not None:
            self.quota_type = m.get('quotaType')

        if m.get('runningTime') is not None:
            self.running_time = m.get('runningTime')

        if m.get('signature') is not None:
            self.signature = m.get('signature')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('submittedAtTime') is not None:
            self.submitted_at_time = m.get('submittedAtTime')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        if m.get('waitingTime') is not None:
            self.waiting_time = m.get('waitingTime')

        return self

