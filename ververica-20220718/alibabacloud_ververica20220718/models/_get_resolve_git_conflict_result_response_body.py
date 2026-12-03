# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ververica20220718 import models as main_models
from darabonba.model import DaraModel

class GetResolveGitConflictResultResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetResolveGitConflictResultResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        http_code: int = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result of the asynchronous Git conflict resolution operation.
        self.data = data
        # The business error code. This parameter is not empty when success is false, and is empty when success is true.
        self.error_code = error_code
        # The business error message. This parameter is not empty when success is false, and is empty when success is true.
        self.error_message = error_message
        # The business status code, which is always 200. The success field indicates whether the business request is successful.
        self.http_code = http_code
        # The request ID.
        self.request_id = request_id
        # Indicates whether the business request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetResolveGitConflictResultResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class GetResolveGitConflictResultResponseBodyData(DaraModel):
    def __init__(
        self,
        apply_change_data_errors: List[main_models.GetResolveGitConflictResultResponseBodyDataApplyChangeDataErrors] = None,
        message: str = None,
        resolve_conflict_success: bool = None,
        ticket_status: str = None,
    ):
        # The list of errors that occur when applying changes to the draft after conflict resolution.
        self.apply_change_data_errors = apply_change_data_errors
        # The message about the conflict resolution operation.
        self.message = message
        # Indicates whether the conflict resolution operation is successful.
        self.resolve_conflict_success = resolve_conflict_success
        # The ticket status. Valid values:
        # - EXECUTING: The execution is in progress.
        # - FINISHED: The execution is completed.
        # - FAILED: The execution failed.
        self.ticket_status = ticket_status

    def validate(self):
        if self.apply_change_data_errors:
            for v1 in self.apply_change_data_errors:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['applyChangeDataErrors'] = []
        if self.apply_change_data_errors is not None:
            for k1 in self.apply_change_data_errors:
                result['applyChangeDataErrors'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.resolve_conflict_success is not None:
            result['resolveConflictSuccess'] = self.resolve_conflict_success

        if self.ticket_status is not None:
            result['ticketStatus'] = self.ticket_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.apply_change_data_errors = []
        if m.get('applyChangeDataErrors') is not None:
            for k1 in m.get('applyChangeDataErrors'):
                temp_model = main_models.GetResolveGitConflictResultResponseBodyDataApplyChangeDataErrors()
                self.apply_change_data_errors.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('resolveConflictSuccess') is not None:
            self.resolve_conflict_success = m.get('resolveConflictSuccess')

        if m.get('ticketStatus') is not None:
            self.ticket_status = m.get('ticketStatus')

        return self

class GetResolveGitConflictResultResponseBodyDataApplyChangeDataErrors(DaraModel):
    def __init__(
        self,
        message: str = None,
        path: str = None,
    ):
        # The error message.
        self.message = message
        # The path of the file where the error occurred.
        self.path = path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['message'] = self.message

        if self.path is not None:
            result['path'] = self.path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('path') is not None:
            self.path = m.get('path')

        return self

