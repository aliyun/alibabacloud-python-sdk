# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RenderAlertMetricResponseBody(DaraModel):
    def __init__(
        self,
        alert_metric_id: str = None,
        expr: str = None,
        request_id: str = None,
    ):
        # The input metric ID used to confirm the request source.
        self.alert_metric_id = alert_metric_id
        # The rendered complete query expression that can be directly executed.
        self.expr = expr
        # The unique ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_metric_id is not None:
            result['alertMetricId'] = self.alert_metric_id

        if self.expr is not None:
            result['expr'] = self.expr

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertMetricId') is not None:
            self.alert_metric_id = m.get('alertMetricId')

        if m.get('expr') is not None:
            self.expr = m.get('expr')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

