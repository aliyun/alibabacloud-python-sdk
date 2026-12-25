# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeGatewayFileStatusResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        status: str = None,
        success: bool = None,
    ):
        # The status code. A status code of 200 indicates that the request was successful.
        self.code = code
        # The description of the request result.
        self.message = message
        # The ID of the request.
        self.request_id = request_id
        # The status of the file in the file share of the file gateway. The following values are returned:
        # 
        # - Not found: The file path does not exist.
        # - Clean: The file is synchronized.
        # - Waiting to upload: The file is waiting to be uploaded.
        # - Uploading: The file is being uploaded.
        # - Waiting to download: The file is waiting to be downloaded.
        # - Downloading: The file is being downloaded.
        # - Unknown status: The file status is unknown. We recommend that you retry the request.
        self.status = status
        # The result of the request. The following values are returned:
        # 
        # - true: The request was successful.
        # - false: The request failed.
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

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

