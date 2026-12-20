# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class FileImportUsersResponseBody(DaraModel):
    def __init__(
        self,
        batch_no: int = None,
        request_id: str = None,
    ):
        # The batch number of the current user import.
        self.batch_no = batch_no
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.batch_no is not None:
            result['BatchNo'] = self.batch_no

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BatchNo') is not None:
            self.batch_no = m.get('BatchNo')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

