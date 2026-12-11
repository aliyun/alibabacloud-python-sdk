# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class GetPodContextEventsResponseBody(DaraModel):
    def __init__(
        self,
        events: List[main_models.EventInfo] = None,
        job_id: str = None,
        pod_id: str = None,
        request_id: str = None,
    ):
        # The list of context events retrieved in this query.
        self.events = events
        # The job ID.
        self.job_id = job_id
        # The ID of the task node to which the queried event belongs.
        self.pod_id = pod_id
        # The ID of the request, which is used for diagnostics and troubleshooting.
        self.request_id = request_id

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

        if self.pod_id is not None:
            result['PodId'] = self.pod_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.events = []
        if m.get('Events') is not None:
            for k1 in m.get('Events'):
                temp_model = main_models.EventInfo()
                self.events.append(temp_model.from_map(k1))

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('PodId') is not None:
            self.pod_id = m.get('PodId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

