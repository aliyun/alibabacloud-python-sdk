# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetRLFlowAnalysisRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        start_time: str = None,
        trajectory_kind: str = None,
    ):
        # The end time of the query window in UTC RFC3339 format. Default value: the current time.
        self.end_time = end_time
        # The start time of the query window in UTC RFC3339 format. Default value: EndTime minus 7 days.
        self.start_time = start_time
        # The trajectory type. The value is case-sensitive. Set to train to select training sampling trajectories, or eval to select evaluation trajectories. If this parameter is omitted or left empty, the evaluation process is analyzed when only evaluation trajectories exist in the window. Otherwise, the training process is analyzed.
        self.trajectory_kind = trajectory_kind

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.trajectory_kind is not None:
            result['TrajectoryKind'] = self.trajectory_kind

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TrajectoryKind') is not None:
            self.trajectory_kind = m.get('TrajectoryKind')

        return self

