# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CancelDashboardExecutionResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        status: str = None,
    ):
        # The unique identity of the request. You can use this ID for Tracing Analysis and troubleshooting.
        self.request_id = request_id
        # The acceptance status of the cancellation request. Valid values: `CANCELLED` (the job is still in the queue and has been directly marked as canceled locally), `CANCELLING` (the cancellation request has been accepted but termination is not yet confirmed, which includes cases where the cancellation command has been sent to the upstream data source, the job is in the result writing phase, or the queue status is undergoing concurrent transitions), and `ALREADY_FINISHED` (the job has already finished).
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

