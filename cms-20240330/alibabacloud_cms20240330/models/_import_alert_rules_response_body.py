# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from darabonba.model import DaraModel

class ImportAlertRulesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: Any = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business response code in the response body. The value is 200 when batch processing results are returned.
        self.code = code
        # The processing results of the current batch import. total is the number of rules processed individually, successCount is the number of successful imports, skippedCount is the number of skipped or failed rules, and results contains the individual processing results.
        self.data = data
        # The error description when the entire batch import fails. An example is the field-level error cause when the rule list is empty, which corresponds to ParameterInvalid (HTTP 400). The final prompt from the gateway may include a prefix. This field is omitted when batch results are returned normally. For the processing description of a single rule, see data.results[].errorInfo.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the batch import request successfully returned processing results. When the value is true, you can check data.results[].success to confirm whether each rule was imported successfully.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

