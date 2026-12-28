# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class GetRLLogContextResponseBody(DaraModel):
    def __init__(
        self,
        anchor_index: int = None,
        job_id: str = None,
        lines: List[main_models.RLLogContextLine] = None,
        mode: str = None,
        request_id: str = None,
        truncated: bool = None,
    ):
        # The index of the anchor line in Lines. This value is empty if the fallback path does not match the anchor line, in which case Lines contains all lines in the window.
        self.anchor_index = anchor_index
        # The job ID.
        self.job_id = job_id
        # The context lines in ascending order of time.
        self.lines = lines
        # The log location method, which can be agent_collect_time for the exact path or raw_time_cluster for the fallback path.
        self.mode = mode
        # The request ID.
        self.request_id = request_id
        # Specifies whether the number of original lines in the fallback path has reached the upper limit of 5,000.
        self.truncated = truncated

    def validate(self):
        if self.lines:
            for v1 in self.lines:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.anchor_index is not None:
            result['AnchorIndex'] = self.anchor_index

        if self.job_id is not None:
            result['JobId'] = self.job_id

        result['Lines'] = []
        if self.lines is not None:
            for k1 in self.lines:
                result['Lines'].append(k1.to_map() if k1 else None)

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.truncated is not None:
            result['Truncated'] = self.truncated

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnchorIndex') is not None:
            self.anchor_index = m.get('AnchorIndex')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        self.lines = []
        if m.get('Lines') is not None:
            for k1 in m.get('Lines'):
                temp_model = main_models.RLLogContextLine()
                self.lines.append(temp_model.from_map(k1))

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Truncated') is not None:
            self.truncated = m.get('Truncated')

        return self

