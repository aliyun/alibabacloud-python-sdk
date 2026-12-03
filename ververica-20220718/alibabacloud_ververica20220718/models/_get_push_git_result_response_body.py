# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ververica20220718 import models as main_models
from darabonba.model import DaraModel

class GetPushGitResultResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetPushGitResultResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        http_code: int = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result of the asynchronous Git push operation.
        self.data = data
        # The business error code. This parameter is not empty when success is false, and is empty when success is true.
        self.error_code = error_code
        # The business error message. This parameter is not empty when success is false, and is empty when success is true.
        self.error_message = error_message
        # The business status code, which is uniformly set to 200. The success field indicates whether the business request is successful.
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
            temp_model = main_models.GetPushGitResultResponseBodyData()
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

class GetPushGitResultResponseBodyData(DaraModel):
    def __init__(
        self,
        latest_commit_id: str = None,
        message: str = None,
        push_success: bool = None,
        ticket_status: str = None,
    ):
        # The latest commit ID after the push operation is completed.
        self.latest_commit_id = latest_commit_id
        # The push operation information.
        self.message = message
        # Indicates whether the push operation is successful.
        self.push_success = push_success
        # The ticket status. Valid values: EXECUTING (executing), FINISHED (finished), and FAILED (failed).
        self.ticket_status = ticket_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.latest_commit_id is not None:
            result['latestCommitId'] = self.latest_commit_id

        if self.message is not None:
            result['message'] = self.message

        if self.push_success is not None:
            result['pushSuccess'] = self.push_success

        if self.ticket_status is not None:
            result['ticketStatus'] = self.ticket_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('latestCommitId') is not None:
            self.latest_commit_id = m.get('latestCommitId')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('pushSuccess') is not None:
            self.push_success = m.get('pushSuccess')

        if m.get('ticketStatus') is not None:
            self.ticket_status = m.get('ticketStatus')

        return self

