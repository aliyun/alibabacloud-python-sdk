# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class InvokeAiFunctionAsyncRequest(DaraModel):
    def __init__(
        self,
        function_version: str = None,
        inputs: Dict[str, str] = None,
    ):
        # This parameter is required.
        self.function_version = function_version
        # This parameter is required.
        self.inputs = inputs

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.function_version is not None:
            result['functionVersion'] = self.function_version

        if self.inputs is not None:
            result['inputs'] = self.inputs

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('functionVersion') is not None:
            self.function_version = m.get('functionVersion')

        if m.get('inputs') is not None:
            self.inputs = m.get('inputs')

        return self

