# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_adb20211201 import models as main_models
from darabonba.model import DaraModel

class GetLineageEvidenceResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetLineageEvidenceResponseBodyData = None,
        request_id: str = None,
    ):
        # The details of the lineage evidence. If no corresponding evidence is found, the details are empty.
        self.data = data
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetLineageEvidenceResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetLineageEvidenceResponseBodyData(DaraModel):
    def __init__(
        self,
        process_id: str = None,
        raw_sql: str = None,
    ):
        # The process ID of the lineage evidence, which corresponds to the ProcessId in the request.
        self.process_id = process_id
        # The raw SQL recorded in the evidence, which may contain comments and literals. If the evidence originates from Spark, this field is an empty string.
        self.raw_sql = raw_sql

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.process_id is not None:
            result['ProcessId'] = self.process_id

        if self.raw_sql is not None:
            result['RawSql'] = self.raw_sql

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProcessId') is not None:
            self.process_id = m.get('ProcessId')

        if m.get('RawSql') is not None:
            self.raw_sql = m.get('RawSql')

        return self

