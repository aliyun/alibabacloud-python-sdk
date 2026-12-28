# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from darabonba.model import DaraModel

class GetRLTrajectoryResponseBody(DaraModel):
    def __init__(
        self,
        job_id: str = None,
        prompt_uid: str = None,
        request_id: str = None,
        sample_index: str = None,
        total_count: int = None,
        turns: List[Dict[str, Any]] = None,
    ):
        # The job ID.
        self.job_id = job_id
        # The sample UID.
        self.prompt_uid = prompt_uid
        # The request ID.
        self.request_id = request_id
        # The trajectory index.
        self.sample_index = sample_index
        # The number of turn rows. The maximum number of turns per trajectory is 100.
        self.total_count = total_count
        # The raw rows of sgl-metric for each turn. The schema is dynamic. Logstore column names are retained. JSON strings are parsed back into objects, and system fields with the __ prefix are removed.
        self.turns = turns

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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

        if self.turns is not None:
            result['Turns'] = self.turns

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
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

        if m.get('Turns') is not None:
            self.turns = m.get('Turns')

        return self

