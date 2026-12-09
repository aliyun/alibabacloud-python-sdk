# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetExportTransferFileRecordsResultResponseBody(DaraModel):
    def __init__(
        self,
        is_completed: bool = None,
        request_id: str = None,
        url: str = None,
    ):
        # Indicates whether the export task is complete.
        self.is_completed = is_completed
        # The unique identifier of the API request.
        self.request_id = request_id
        # The URL of the exported result file.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.is_completed is not None:
            result['IsCompleted'] = self.is_completed

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IsCompleted') is not None:
            self.is_completed = m.get('IsCompleted')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

