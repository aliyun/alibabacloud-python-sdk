# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitAIAppJobResponseBody(DaraModel):
    def __init__(
        self,
        history_pending: bool = None,
        job_id: str = None,
        request_id: str = None,
        run_id: str = None,
    ):
        # Indicates whether the history is pending write-back.
        self.history_pending = history_pending
        # The task ID.
        self.job_id = job_id
        # The request ID.
        self.request_id = request_id
        # The node run record identifier.
        self.run_id = run_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.history_pending is not None:
            result['HistoryPending'] = self.history_pending

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.run_id is not None:
            result['RunId'] = self.run_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HistoryPending') is not None:
            self.history_pending = m.get('HistoryPending')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        return self

