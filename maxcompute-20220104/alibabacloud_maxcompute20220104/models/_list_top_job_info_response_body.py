# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListTopJobInfoResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListTopJobInfoResponseBodyData = None,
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
            temp_model = main_models.ListTopJobInfoResponseBodyData()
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

class ListTopJobInfoResponseBodyData(DaraModel):
    def __init__(
        self,
        job_info_type: str = None,
        metric: str = None,
        top_job_info_list: List[main_models.ListTopJobInfoResponseBodyDataTopJobInfoList] = None,
        type: str = None,
    ):
        self.job_info_type = job_info_type
        self.metric = metric
        self.top_job_info_list = top_job_info_list
        self.type = type

    def validate(self):
        if self.top_job_info_list:
            for v1 in self.top_job_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_info_type is not None:
            result['jobInfoType'] = self.job_info_type

        if self.metric is not None:
            result['metric'] = self.metric

        result['topJobInfoList'] = []
        if self.top_job_info_list is not None:
            for k1 in self.top_job_info_list:
                result['topJobInfoList'].append(k1.to_map() if k1 else None)

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('jobInfoType') is not None:
            self.job_info_type = m.get('jobInfoType')

        if m.get('metric') is not None:
            self.metric = m.get('metric')

        self.top_job_info_list = []
        if m.get('topJobInfoList') is not None:
            for k1 in m.get('topJobInfoList'):
                temp_model = main_models.ListTopJobInfoResponseBodyDataTopJobInfoList()
                self.top_job_info_list.append(temp_model.from_map(k1))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ListTopJobInfoResponseBodyDataTopJobInfoList(DaraModel):
    def __init__(
        self,
        id: str = None,
        status: str = None,
        value_map: Dict[str, float] = None,
    ):
        self.id = id
        self.status = status
        self.value_map = value_map

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['id'] = self.id

        if self.status is not None:
            result['status'] = self.status

        if self.value_map is not None:
            result['valueMap'] = self.value_map

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('valueMap') is not None:
            self.value_map = m.get('valueMap')

        return self

