# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class GetRLSampleResponseBody(DaraModel):
    def __init__(
        self,
        events: List[main_models.RLSampleEvent] = None,
        job_id: str = None,
        prompt_uid: str = None,
        request_id: str = None,
        sample_index: str = None,
        total_count: int = None,
    ):
        # The event stream sorted in ascending order by time.
        self.events = events
        # The job ID.
        self.job_id = job_id
        # The sample UID.
        self.prompt_uid = prompt_uid
        # The request ID.
        self.request_id = request_id
        # The trajectory index.
        self.sample_index = sample_index
        # The total number of returned events.
        self.total_count = total_count

    def validate(self):
        if self.events:
            for v1 in self.events:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Events'] = []
        if self.events is not None:
            for k1 in self.events:
                result['Events'].append(k1.to_map() if k1 else None)

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.prompt_uid is not None:
            result['PromptUid'] = self.prompt_uid

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.sample_index is not None:
            result['SampleIndex'] = self.sample_index

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.events = []
        if m.get('Events') is not None:
            for k1 in m.get('Events'):
                temp_model = main_models.RLSampleEvent()
                self.events.append(temp_model.from_map(k1))

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('PromptUid') is not None:
            self.prompt_uid = m.get('PromptUid')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SampleIndex') is not None:
            self.sample_index = m.get('SampleIndex')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

