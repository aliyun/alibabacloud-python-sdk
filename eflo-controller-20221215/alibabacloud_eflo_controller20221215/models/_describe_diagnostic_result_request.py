# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDiagnosticResultRequest(DaraModel):
    def __init__(
        self,
        diagnostic_id: str = None,
    ):
        # The diagnostic ID. This parameter is required. If you do not specify this parameter, the API returns an error. You can obtain the ID from the response of the CreateDiagnosticTask operation when you create a diagnostic task, or by calling the ListDiagnosticResults operation to query existing diagnostic tasks.
        self.diagnostic_id = diagnostic_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.diagnostic_id is not None:
            result['DiagnosticId'] = self.diagnostic_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiagnosticId') is not None:
            self.diagnostic_id = m.get('DiagnosticId')

        return self

