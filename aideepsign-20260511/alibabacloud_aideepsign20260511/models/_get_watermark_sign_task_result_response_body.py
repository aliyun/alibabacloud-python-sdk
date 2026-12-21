# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetWatermarkSignTaskResultResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        error_code: str = None,
        error_message: str = None,
        http_status_code: int = None,
        message: str = None,
        object_key: str = None,
        request_id: str = None,
        signed_file_url: str = None,
        stage: str = None,
        status: str = None,
        success: bool = None,
        task_id: str = None,
    ):
        # The **business error code**. `"OK"` is returned when the request succeeds.
        self.code = code
        # The error code of the task. This parameter is returned when Status is FAILED.
        self.error_code = error_code
        # The error message of the task. This parameter is returned under the same conditions as ErrorCode.
        self.error_message = error_message
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The error message returned when the task fails.
        self.message = message
        # The destination object key returned when the signing result is written to the user\"s bucket. This parameter is returned only when the task succeeds.
        self.object_key = object_key
        # Id of the request
        self.request_id = request_id
        # The temporary download URL of the signed file. This parameter is returned when the task succeeds in internal bucket mode.
        self.signed_file_url = signed_file_url
        # The current processing stage. Valid values:
        # - WATERMARK: The invisible watermark embedding stage.
        # - SIGNING: The C2PA signing stage.
        self.stage = stage
        # The status of the task. Valid values:
        # - PROCESSING: The task is being processed.
        # - SUCCEEDED: The task succeeded. This is a terminal state.
        # - FAILED: The task failed. This is a terminal state.
        # - CANCELED: The task is canceled. This is a terminal state.
        self.status = status
        # Indicates whether the request succeeded.
        self.success = success
        # The ID of the combined task.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.object_key is not None:
            result['ObjectKey'] = self.object_key

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.signed_file_url is not None:
            result['SignedFileUrl'] = self.signed_file_url

        if self.stage is not None:
            result['Stage'] = self.stage

        if self.status is not None:
            result['Status'] = self.status

        if self.success is not None:
            result['Success'] = self.success

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('ObjectKey') is not None:
            self.object_key = m.get('ObjectKey')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SignedFileUrl') is not None:
            self.signed_file_url = m.get('SignedFileUrl')

        if m.get('Stage') is not None:
            self.stage = m.get('Stage')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

