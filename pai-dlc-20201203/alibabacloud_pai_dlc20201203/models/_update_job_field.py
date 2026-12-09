# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateJobField(DaraModel):
    def __init__(
        self,
        expected_value: str = None,
        field: str = None,
        operation_id: str = None,
        reason_code: str = None,
        reason_message: str = None,
        status: str = None,
    ):
        # The expected value of the UpdateJob asynchronous operation.
        self.expected_value = expected_value
        # The field of the UpdateJob asynchronous operation.
        self.field = field
        # The ID of the UpdateJob asynchronous operation.
        self.operation_id = operation_id
        # The error code of the UpdateJob asynchronous operation.
        self.reason_code = reason_code
        # The error message of the UpdateJob asynchronous operation.
        self.reason_message = reason_message
        # The status of the UpdateJob asynchronous operation.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expected_value is not None:
            result['ExpectedValue'] = self.expected_value

        if self.field is not None:
            result['Field'] = self.field

        if self.operation_id is not None:
            result['OperationID'] = self.operation_id

        if self.reason_code is not None:
            result['ReasonCode'] = self.reason_code

        if self.reason_message is not None:
            result['ReasonMessage'] = self.reason_message

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpectedValue') is not None:
            self.expected_value = m.get('ExpectedValue')

        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('OperationID') is not None:
            self.operation_id = m.get('OperationID')

        if m.get('ReasonCode') is not None:
            self.reason_code = m.get('ReasonCode')

        if m.get('ReasonMessage') is not None:
            self.reason_message = m.get('ReasonMessage')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

