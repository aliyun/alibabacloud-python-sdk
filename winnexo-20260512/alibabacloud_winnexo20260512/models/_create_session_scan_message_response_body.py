# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSessionScanMessageResponseBody(DaraModel):
    def __init__(
        self,
        assistant_message_id: str = None,
        code: str = None,
        generation_id: str = None,
        generation_status: str = None,
        message: str = None,
        phase: str = None,
        request_id: str = None,
        submit_status: str = None,
        task_key: str = None,
    ):
        # The message ID of the assistant response for the current turn.
        self.assistant_message_id = assistant_message_id
        # The business status code. A value of 200 indicates success. A backend error code (ERR.* or InvalidParameter.*) indicates failure.
        self.code = code
        # The turn ID of the custom analysis, which is used to locate the response within the same execution.
        self.generation_id = generation_id
        # The generation status. Valid values: QUEUED: Queued. RUNNING: Generating. SUCCESS: Successful. FAILED: Failed. CANCELLED: Canceled.
        self.generation_status = generation_status
        # The error description. This parameter is empty if the request is successful.
        self.message = message
        # The processing phase of the generation for the current turn.
        self.phase = phase
        # The request tracking ID.
        self.request_id = request_id
        # The acceptance status of the generation request. Valid values: PENDING: Pending. ACCEPTED: Accepted.
        self.submit_status = submit_status
        # The execution ID of a scan, which is returned by the run operation or the execution record list.
        self.task_key = task_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.assistant_message_id is not None:
            result['assistantMessageId'] = self.assistant_message_id

        if self.code is not None:
            result['code'] = self.code

        if self.generation_id is not None:
            result['generationId'] = self.generation_id

        if self.generation_status is not None:
            result['generationStatus'] = self.generation_status

        if self.message is not None:
            result['message'] = self.message

        if self.phase is not None:
            result['phase'] = self.phase

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.submit_status is not None:
            result['submitStatus'] = self.submit_status

        if self.task_key is not None:
            result['taskKey'] = self.task_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assistantMessageId') is not None:
            self.assistant_message_id = m.get('assistantMessageId')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('generationId') is not None:
            self.generation_id = m.get('generationId')

        if m.get('generationStatus') is not None:
            self.generation_status = m.get('generationStatus')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('phase') is not None:
            self.phase = m.get('phase')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('submitStatus') is not None:
            self.submit_status = m.get('submitStatus')

        if m.get('taskKey') is not None:
            self.task_key = m.get('taskKey')

        return self

