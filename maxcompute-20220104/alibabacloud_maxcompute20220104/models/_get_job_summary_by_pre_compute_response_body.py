# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetJobSummaryByPreComputeResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetJobSummaryByPreComputeResponseBodyData = None,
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
            temp_model = main_models.GetJobSummaryByPreComputeResponseBodyData()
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

class GetJobSummaryByPreComputeResponseBodyData(DaraModel):
    def __init__(
        self,
        job_summary_info_list: List[main_models.GetJobSummaryByPreComputeResponseBodyDataJobSummaryInfoList] = None,
    ):
        self.job_summary_info_list = job_summary_info_list

    def validate(self):
        if self.job_summary_info_list:
            for v1 in self.job_summary_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['jobSummaryInfoList'] = []
        if self.job_summary_info_list is not None:
            for k1 in self.job_summary_info_list:
                result['jobSummaryInfoList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.job_summary_info_list = []
        if m.get('jobSummaryInfoList') is not None:
            for k1 in m.get('jobSummaryInfoList'):
                temp_model = main_models.GetJobSummaryByPreComputeResponseBodyDataJobSummaryInfoList()
                self.job_summary_info_list.append(temp_model.from_map(k1))

        return self

class GetJobSummaryByPreComputeResponseBodyDataJobSummaryInfoList(DaraModel):
    def __init__(
        self,
        end_num: int = None,
        run_num: int = None,
        submitted_num: int = None,
        time: int = None,
        total: int = None,
    ):
        self.end_num = end_num
        self.run_num = run_num
        self.submitted_num = submitted_num
        self.time = time
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_num is not None:
            result['endNum'] = self.end_num

        if self.run_num is not None:
            result['runNum'] = self.run_num

        if self.submitted_num is not None:
            result['submittedNum'] = self.submitted_num

        if self.time is not None:
            result['time'] = self.time

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endNum') is not None:
            self.end_num = m.get('endNum')

        if m.get('runNum') is not None:
            self.run_num = m.get('runNum')

        if m.get('submittedNum') is not None:
            self.submitted_num = m.get('submittedNum')

        if m.get('time') is not None:
            self.time = m.get('time')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

