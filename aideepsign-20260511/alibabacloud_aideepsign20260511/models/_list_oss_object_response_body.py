# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListOssObjectResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        file_count: int = None,
        http_status_code: int = None,
        limit_exceeded: bool = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The return code.
        self.code = code
        # The exact number of files in the directory when LimitExceeded is false. Returns 0 for an empty directory. When LimitExceeded is true, returns the limit plus 1, indicating that there are at least this many files.
        self.file_count = file_count
        # The HTTP status code.
        self.http_status_code = http_status_code
        # Indicates whether the file count exceeds the limit for C2PA batch signing tasks. The value is false when the count exactly reaches the limit. The service immediately returns true after finding the first file that exceeds the limit.
        self.limit_exceeded = limit_exceeded
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.file_count is not None:
            result['FileCount'] = self.file_count

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.limit_exceeded is not None:
            result['LimitExceeded'] = self.limit_exceeded

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('FileCount') is not None:
            self.file_count = m.get('FileCount')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('LimitExceeded') is not None:
            self.limit_exceeded = m.get('LimitExceeded')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

