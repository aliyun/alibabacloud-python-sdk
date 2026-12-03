# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_ververica20220718 import models as main_models
from darabonba.model import DaraModel

class GetGitStatusResultResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetGitStatusResultResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        http_code: int = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result of the Git status asynchronous operation.
        self.data = data
        # The business error code. This parameter is not empty when success is false, and is empty when success is true.
        self.error_code = error_code
        # The business error message. This parameter is not empty when success is false, and is empty when success is true.
        self.error_message = error_message
        # The business status code, which is always 200. The success parameter indicates whether the business request is successful.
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
            temp_model = main_models.GetGitStatusResultResponseBodyData()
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

class GetGitStatusResultResponseBodyData(DaraModel):
    def __init__(
        self,
        diffs: Dict[str, List[main_models.DataDiffsValue]] = None,
        message: str = None,
        status_success: bool = None,
        ticket_status: str = None,
    ):
        # The diff content between the local and remote repositories. The key is the diff type (ADD, MODIFY, DELETE, RENAME, or COPY), and the value is the list of diff files of this type.
        self.diffs = diffs
        # The status operation message.
        self.message = message
        # Indicates whether the Git status query is successful.
        self.status_success = status_success
        # The ticket status. Valid values: EXECUTING, FINISHED, and FAILED.
        self.ticket_status = ticket_status

    def validate(self):
        if self.diffs:
            for v1 in self.diffs.values():
                for v2 in v1:
                     if v2:
                        v2.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['diffs'] = {}
        if self.diffs is not None:
            for k1, v1 in self.diffs.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['diffs'][k1] = l1

        if self.message is not None:
            result['message'] = self.message

        if self.status_success is not None:
            result['statusSuccess'] = self.status_success

        if self.ticket_status is not None:
            result['ticketStatus'] = self.ticket_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.diffs = {}
        if m.get('diffs') is not None:
            for k1, v1 in m.get('diffs').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.DataDiffsValue()
                    l1.append(temp_model.from_map(k2))
                self.diffs[k1] = l1

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('statusSuccess') is not None:
            self.status_success = m.get('statusSuccess')

        if m.get('ticketStatus') is not None:
            self.ticket_status = m.get('ticketStatus')

        return self

