# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RLSampleEvent(DaraModel):
    def __init__(
        self,
        detail: str = None,
        from_: str = None,
        global_step: str = None,
        stage: str = None,
        timestamp_ms: int = None,
        to: str = None,
    ):
        # The supplementary information for the event. The specific content depends on the event type.
        self.detail = detail
        # The source component or execution stage of the event.
        self.from_ = from_
        # The decimal string of the training step. An empty string is used when the corresponding information is not collected.
        self.global_step = global_step
        # The training or sampling stage to which the event belongs.
        self.stage = stage
        # The millisecond timestamp.
        self.timestamp_ms = timestamp_ms
        # The destination component or execution action of the event.
        self.to = to

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.detail is not None:
            result['Detail'] = self.detail

        if self.from_ is not None:
            result['From'] = self.from_

        if self.global_step is not None:
            result['GlobalStep'] = self.global_step

        if self.stage is not None:
            result['Stage'] = self.stage

        if self.timestamp_ms is not None:
            result['TimestampMs'] = self.timestamp_ms

        if self.to is not None:
            result['To'] = self.to

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Detail') is not None:
            self.detail = m.get('Detail')

        if m.get('From') is not None:
            self.from_ = m.get('From')

        if m.get('GlobalStep') is not None:
            self.global_step = m.get('GlobalStep')

        if m.get('Stage') is not None:
            self.stage = m.get('Stage')

        if m.get('TimestampMs') is not None:
            self.timestamp_ms = m.get('TimestampMs')

        if m.get('To') is not None:
            self.to = m.get('To')

        return self

