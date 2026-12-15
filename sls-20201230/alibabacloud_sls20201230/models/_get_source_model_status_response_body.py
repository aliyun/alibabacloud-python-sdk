# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSourceModelStatusResponseBody(DaraModel):
    def __init__(
        self,
        element_count: int = None,
        task_state: str = None,
    ):
        # The number of elements in the current model. The value is less than the final value while modeling is in progress and may be 0 when the task is initially submitted.
        self.element_count = element_count
        # The status of the most recent modeling task. Valid values: pending (Queued), running (Generating), succeeded (Completed), failed (Failed), and none (No corresponding task exists and the model has no data).
        self.task_state = task_state

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.element_count is not None:
            result['elementCount'] = self.element_count

        if self.task_state is not None:
            result['taskState'] = self.task_state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('elementCount') is not None:
            self.element_count = m.get('elementCount')

        if m.get('taskState') is not None:
            self.task_state = m.get('taskState')

        return self

