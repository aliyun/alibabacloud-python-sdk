# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RLProgressStep(DaraModel):
    def __init__(
        self,
        current: int = None,
        eta_sec: int = None,
        pace_sec: float = None,
        pct: float = None,
        time: int = None,
        total: int = None,
    ):
        # The current step.
        self.current = current
        # The estimated time remaining, in seconds. This value is not provided when it cannot be estimated. A value of 0 may be returned when the training is confirmed to be complete, even if PaceSec is not provided.
        self.eta_sec = eta_sec
        # The average time per step over the recent step progress, in seconds. This value is not provided when there is insufficient information.
        self.pace_sec = pace_sec
        # The training progress percentage. A value of 100% may be returned for confirmed completed progress, where Current may be less than Total. Do not determine whether the training is complete based solely on the current step number.
        self.pct = pct
        # The timestamp of the latest step (in UNIX seconds).
        self.time = time
        # The total number of steps (retrieved from the configuration dump).
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current is not None:
            result['Current'] = self.current

        if self.eta_sec is not None:
            result['EtaSec'] = self.eta_sec

        if self.pace_sec is not None:
            result['PaceSec'] = self.pace_sec

        if self.pct is not None:
            result['Pct'] = self.pct

        if self.time is not None:
            result['Time'] = self.time

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Current') is not None:
            self.current = m.get('Current')

        if m.get('EtaSec') is not None:
            self.eta_sec = m.get('EtaSec')

        if m.get('PaceSec') is not None:
            self.pace_sec = m.get('PaceSec')

        if m.get('Pct') is not None:
            self.pct = m.get('Pct')

        if m.get('Time') is not None:
            self.time = m.get('Time')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

