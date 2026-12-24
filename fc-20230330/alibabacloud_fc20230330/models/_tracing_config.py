# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class TracingConfig(DaraModel):
    def __init__(
        self,
        params: Dict[str, str] = None,
        type: str = None,
    ):
        # The tracing parameters. The parameter is a map[string]string, where the key is "endpoint" and the value is your Tracing Analysis internal network endpoint. Example: endpoint: http://tracing-analysis-dc-hz.aliyuncs.com/adapt_xxx/api/otlp/traces.
        self.params = params
        # The Tracing Analysis protocol type. Currently, only Jaeger is supported.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.params is not None:
            result['params'] = self.params

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('params') is not None:
            self.params = m.get('params')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

