# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_mts20140618 import models as main_models
from darabonba.model import DaraModel

class QuerySmarttagJobResponseBody(DaraModel):
    def __init__(
        self,
        job_status: str = None,
        message: str = None,
        request_id: str = None,
        results: main_models.QuerySmarttagJobResponseBodyResults = None,
        user_data: str = None,
    ):
        # The status of the job. Valid values:
        # 
        # - **Success**: The job succeeded.
        # 
        # - **Fail**: The job failed.
        # 
        # - **Processing**: The job is being processed.
        # 
        # - **Submitted**: The job is submitted and pending processing.
        self.job_status = job_status
        # The message about job processing.
        self.message = message
        # The ID of the request.
        self.request_id = request_id
        self.results = results
        # The information passed through when a callback is triggered by Message Service (MNS). For the message format, see the **Callback message format definition** section below.
        self.user_data = user_data

    def validate(self):
        if self.results:
            self.results.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_status is not None:
            result['JobStatus'] = self.job_status

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.results is not None:
            result['Results'] = self.results.to_map()

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobStatus') is not None:
            self.job_status = m.get('JobStatus')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Results') is not None:
            temp_model = main_models.QuerySmarttagJobResponseBodyResults()
            self.results = temp_model.from_map(m.get('Results'))

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class QuerySmarttagJobResponseBodyResults(DaraModel):
    def __init__(
        self,
        result: List[main_models.QuerySmarttagJobResponseBodyResultsResult] = None,
    ):
        self.result = result

    def validate(self):
        if self.result:
            for v1 in self.result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Result'] = []
        if self.result is not None:
            for k1 in self.result:
                result['Result'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('Result') is not None:
            for k1 in m.get('Result'):
                temp_model = main_models.QuerySmarttagJobResponseBodyResultsResult()
                self.result.append(temp_model.from_map(k1))

        return self

class QuerySmarttagJobResponseBodyResultsResult(DaraModel):
    def __init__(
        self,
        data: str = None,
        type: str = None,
    ):
        self.data = data
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

