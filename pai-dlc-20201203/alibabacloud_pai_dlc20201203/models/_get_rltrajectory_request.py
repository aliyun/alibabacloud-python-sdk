# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetRLTrajectoryRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        prompt_uid: str = None,
        sample_index: str = None,
        start_time: str = None,
    ):
        # The end time of the query window in UTC RFC 3339 format. Default value: the current time.
        self.end_time = end_time
        # The sample UID.
        # 
        # This parameter is required.
        self.prompt_uid = prompt_uid
        # The trajectory index.
        # 
        # This parameter is required.
        self.sample_index = sample_index
        # The start time of the query window in UTC RFC 3339 format. Default value: 7 days before the end time.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.prompt_uid is not None:
            result['PromptUid'] = self.prompt_uid

        if self.sample_index is not None:
            result['SampleIndex'] = self.sample_index

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('PromptUid') is not None:
            self.prompt_uid = m.get('PromptUid')

        if m.get('SampleIndex') is not None:
            self.sample_index = m.get('SampleIndex')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

