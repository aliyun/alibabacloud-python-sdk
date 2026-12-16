# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class SubmitImageGenerationTaskForPartnerResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        allow_retry: bool = None,
        app_name: str = None,
        dynamic_code: str = None,
        dynamic_message: str = None,
        error_args: List[Any] = None,
        error_code: str = None,
        error_msg: str = None,
        module: main_models.SubmitImageGenerationTaskForPartnerResponseBodyModule = None,
        request_id: str = None,
        root_error_code: str = None,
        root_error_msg: str = None,
        success: bool = None,
        synchro: bool = None,
    ):
        # The detailed cause of access denial. This parameter is returned only in scenarios such as RAM authentication failures.
        self.access_denied_detail = access_denied_detail
        # Indicates whether the caller is allowed to retry the current request.
        self.allow_retry = allow_retry
        # The name of the application that generated the error code.
        self.app_name = app_name
        # The dynamic error code returned by the platform to supplement the specific error.
        self.dynamic_code = dynamic_code
        # The dynamic error message used to replace parameter placeholders in the error message.
        self.dynamic_message = dynamic_message
        # The list of error parameters returned to describe the parameters involved in the error.
        self.error_args = error_args
        # The error code returned when the request fails. This parameter is empty when the request is successful.
        self.error_code = error_code
        # The error message returned when the request fails. This parameter is empty when the request is successful.
        self.error_msg = error_msg
        # The business response data, which includes the ID, status, and total number of accepted images of the accepted task.
        self.module = module
        # The unique identifier of the request, which is used to locate and troubleshoot call issues.
        self.request_id = request_id
        # The root cause error code used to troubleshoot downstream or internal service exceptions.
        self.root_error_code = root_error_code
        # The root cause error message used to troubleshoot downstream or internal service exceptions.
        self.root_error_msg = root_error_msg
        # Indicates whether the submission request is successful. A success only indicates that the task is persistently accepted, not that the image generation is complete.
        self.success = success
        # The synchronous processing identifier compatible with the legacy result structure. It does not indicate that the image generation task is synchronously completed.
        self.synchro = synchro

    def validate(self):
        if self.module:
            self.module.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.allow_retry is not None:
            result['AllowRetry'] = self.allow_retry

        if self.app_name is not None:
            result['AppName'] = self.app_name

        if self.dynamic_code is not None:
            result['DynamicCode'] = self.dynamic_code

        if self.dynamic_message is not None:
            result['DynamicMessage'] = self.dynamic_message

        if self.error_args is not None:
            result['ErrorArgs'] = self.error_args

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        if self.module is not None:
            result['Module'] = self.module.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.root_error_code is not None:
            result['RootErrorCode'] = self.root_error_code

        if self.root_error_msg is not None:
            result['RootErrorMsg'] = self.root_error_msg

        if self.success is not None:
            result['Success'] = self.success

        if self.synchro is not None:
            result['Synchro'] = self.synchro

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('AllowRetry') is not None:
            self.allow_retry = m.get('AllowRetry')

        if m.get('AppName') is not None:
            self.app_name = m.get('AppName')

        if m.get('DynamicCode') is not None:
            self.dynamic_code = m.get('DynamicCode')

        if m.get('DynamicMessage') is not None:
            self.dynamic_message = m.get('DynamicMessage')

        if m.get('ErrorArgs') is not None:
            self.error_args = m.get('ErrorArgs')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('Module') is not None:
            temp_model = main_models.SubmitImageGenerationTaskForPartnerResponseBodyModule()
            self.module = temp_model.from_map(m.get('Module'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RootErrorCode') is not None:
            self.root_error_code = m.get('RootErrorCode')

        if m.get('RootErrorMsg') is not None:
            self.root_error_msg = m.get('RootErrorMsg')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Synchro') is not None:
            self.synchro = m.get('Synchro')

        return self

class SubmitImageGenerationTaskForPartnerResponseBodyModule(DaraModel):
    def __init__(
        self,
        status: str = None,
        task_id: str = None,
        total_count: int = None,
    ):
        # The status is PENDING for initial acceptance. Idempotent replay returns the current execution status of the original task. For images and partial failures, refer to the snapshot from the query API.
        self.status = status
        # The UUID of the persisted task. Idempotent replay uses the original ID for querying.
        self.task_id = task_id
        # The original total number of accepted images, ranging from 1 to 10. This number does not decrease due to generation failures.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

