# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetJobAnalyzeQuotaDistributionResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetJobAnalyzeQuotaDistributionResponseBodyData = None,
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
            temp_model = main_models.GetJobAnalyzeQuotaDistributionResponseBodyData()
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

class GetJobAnalyzeQuotaDistributionResponseBodyData(DaraModel):
    def __init__(
        self,
        current_time: int = None,
        quota_nickname: str = None,
        running: main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataRunning = None,
        waiting: main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataWaiting = None,
    ):
        self.current_time = current_time
        self.quota_nickname = quota_nickname
        self.running = running
        self.waiting = waiting

    def validate(self):
        if self.running:
            self.running.validate()
        if self.waiting:
            self.waiting.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_time is not None:
            result['currentTime'] = self.current_time

        if self.quota_nickname is not None:
            result['quotaNickname'] = self.quota_nickname

        if self.running is not None:
            result['running'] = self.running.to_map()

        if self.waiting is not None:
            result['waiting'] = self.waiting.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('currentTime') is not None:
            self.current_time = m.get('currentTime')

        if m.get('quotaNickname') is not None:
            self.quota_nickname = m.get('quotaNickname')

        if m.get('running') is not None:
            temp_model = main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataRunning()
            self.running = temp_model.from_map(m.get('running'))

        if m.get('waiting') is not None:
            temp_model = main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataWaiting()
            self.waiting = temp_model.from_map(m.get('waiting'))

        return self

class GetJobAnalyzeQuotaDistributionResponseBodyDataWaiting(DaraModel):
    def __init__(
        self,
        current_job: main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataWaitingCurrentJob = None,
        distribution: List[main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataWaitingDistribution] = None,
        total_cu: int = None,
        total_job_count: int = None,
    ):
        self.current_job = current_job
        self.distribution = distribution
        self.total_cu = total_cu
        self.total_job_count = total_job_count

    def validate(self):
        if self.current_job:
            self.current_job.validate()
        if self.distribution:
            for v1 in self.distribution:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_job is not None:
            result['currentJob'] = self.current_job.to_map()

        result['distribution'] = []
        if self.distribution is not None:
            for k1 in self.distribution:
                result['distribution'].append(k1.to_map() if k1 else None)

        if self.total_cu is not None:
            result['totalCu'] = self.total_cu

        if self.total_job_count is not None:
            result['totalJobCount'] = self.total_job_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('currentJob') is not None:
            temp_model = main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataWaitingCurrentJob()
            self.current_job = temp_model.from_map(m.get('currentJob'))

        self.distribution = []
        if m.get('distribution') is not None:
            for k1 in m.get('distribution'):
                temp_model = main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataWaitingDistribution()
                self.distribution.append(temp_model.from_map(k1))

        if m.get('totalCu') is not None:
            self.total_cu = m.get('totalCu')

        if m.get('totalJobCount') is not None:
            self.total_job_count = m.get('totalJobCount')

        return self

class GetJobAnalyzeQuotaDistributionResponseBodyDataWaitingDistribution(DaraModel):
    def __init__(
        self,
        cu: int = None,
        job_count: int = None,
        percent: float = None,
        priority: int = None,
    ):
        self.cu = cu
        self.job_count = job_count
        self.percent = percent
        self.priority = priority

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cu is not None:
            result['cu'] = self.cu

        if self.job_count is not None:
            result['jobCount'] = self.job_count

        if self.percent is not None:
            result['percent'] = self.percent

        if self.priority is not None:
            result['priority'] = self.priority

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cu') is not None:
            self.cu = m.get('cu')

        if m.get('jobCount') is not None:
            self.job_count = m.get('jobCount')

        if m.get('percent') is not None:
            self.percent = m.get('percent')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        return self

class GetJobAnalyzeQuotaDistributionResponseBodyDataWaitingCurrentJob(DaraModel):
    def __init__(
        self,
        cu: int = None,
        instance_id: str = None,
        percent: float = None,
        priority: int = None,
    ):
        self.cu = cu
        self.instance_id = instance_id
        self.percent = percent
        self.priority = priority

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cu is not None:
            result['cu'] = self.cu

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.percent is not None:
            result['percent'] = self.percent

        if self.priority is not None:
            result['priority'] = self.priority

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cu') is not None:
            self.cu = m.get('cu')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('percent') is not None:
            self.percent = m.get('percent')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        return self

class GetJobAnalyzeQuotaDistributionResponseBodyDataRunning(DaraModel):
    def __init__(
        self,
        current_job: main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataRunningCurrentJob = None,
        distribution: List[main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataRunningDistribution] = None,
        total_cu: int = None,
        total_job_count: int = None,
    ):
        self.current_job = current_job
        self.distribution = distribution
        self.total_cu = total_cu
        self.total_job_count = total_job_count

    def validate(self):
        if self.current_job:
            self.current_job.validate()
        if self.distribution:
            for v1 in self.distribution:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_job is not None:
            result['currentJob'] = self.current_job.to_map()

        result['distribution'] = []
        if self.distribution is not None:
            for k1 in self.distribution:
                result['distribution'].append(k1.to_map() if k1 else None)

        if self.total_cu is not None:
            result['totalCu'] = self.total_cu

        if self.total_job_count is not None:
            result['totalJobCount'] = self.total_job_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('currentJob') is not None:
            temp_model = main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataRunningCurrentJob()
            self.current_job = temp_model.from_map(m.get('currentJob'))

        self.distribution = []
        if m.get('distribution') is not None:
            for k1 in m.get('distribution'):
                temp_model = main_models.GetJobAnalyzeQuotaDistributionResponseBodyDataRunningDistribution()
                self.distribution.append(temp_model.from_map(k1))

        if m.get('totalCu') is not None:
            self.total_cu = m.get('totalCu')

        if m.get('totalJobCount') is not None:
            self.total_job_count = m.get('totalJobCount')

        return self

class GetJobAnalyzeQuotaDistributionResponseBodyDataRunningDistribution(DaraModel):
    def __init__(
        self,
        cu: int = None,
        job_count: int = None,
        percent: float = None,
        priority: int = None,
    ):
        self.cu = cu
        self.job_count = job_count
        self.percent = percent
        self.priority = priority

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cu is not None:
            result['cu'] = self.cu

        if self.job_count is not None:
            result['jobCount'] = self.job_count

        if self.percent is not None:
            result['percent'] = self.percent

        if self.priority is not None:
            result['priority'] = self.priority

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cu') is not None:
            self.cu = m.get('cu')

        if m.get('jobCount') is not None:
            self.job_count = m.get('jobCount')

        if m.get('percent') is not None:
            self.percent = m.get('percent')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        return self

class GetJobAnalyzeQuotaDistributionResponseBodyDataRunningCurrentJob(DaraModel):
    def __init__(
        self,
        cu: int = None,
        instance_id: str = None,
        percent: float = None,
        priority: int = None,
    ):
        self.cu = cu
        self.instance_id = instance_id
        self.percent = percent
        self.priority = priority

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cu is not None:
            result['cu'] = self.cu

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.percent is not None:
            result['percent'] = self.percent

        if self.priority is not None:
            result['priority'] = self.priority

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cu') is not None:
            self.cu = m.get('cu')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('percent') is not None:
            self.percent = m.get('percent')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        return self

