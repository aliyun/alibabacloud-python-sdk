# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RunSessionScanTaskResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        definition_id: str = None,
        dispatch_status: str = None,
        message: str = None,
        request_id: str = None,
        status: str = None,
        task_key: str = None,
    ):
        # The business status code. A value of 200 indicates success. A backend error code, such as ERR.* or InvalidParameter.*, indicates failure.
        self.code = code
        # The task definition ID, which is returned by the create or list task operation. The value must be a positive integer in string format.
        self.definition_id = definition_id
        # The scheduling and delivery status. The status changes asynchronously after the request is accepted.
        self.dispatch_status = dispatch_status
        # The error description. This field is empty if the request is successful.
        self.message = message
        # The request tracking ID.
        self.request_id = request_id
        # The scan status. Valid values:
        # - QUEUED: Queued.
        # - RUNNING: Running.
        # - SUCCESS: Successful.
        # - FAILED: Failed.
        # - CANCELLED: Canceled.
        self.status = status
        # The execution ID of the scan, which is returned by the run operation or the execution record list.
        self.task_key = task_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.definition_id is not None:
            result['definitionId'] = self.definition_id

        if self.dispatch_status is not None:
            result['dispatchStatus'] = self.dispatch_status

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.status is not None:
            result['status'] = self.status

        if self.task_key is not None:
            result['taskKey'] = self.task_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('definitionId') is not None:
            self.definition_id = m.get('definitionId')

        if m.get('dispatchStatus') is not None:
            self.dispatch_status = m.get('dispatchStatus')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskKey') is not None:
            self.task_key = m.get('taskKey')

        return self

