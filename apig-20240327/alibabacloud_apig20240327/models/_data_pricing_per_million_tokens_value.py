# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DataPricingPerMillionTokensValue(DaraModel):
    def __init__(
        self,
        input: float = None,
        output: float = None,
        cached_input: float = None,
    ):
        # The input tokens with a cache miss.
        self.input = input
        # The credits unit price per million output tokens.
        self.output = output
        # The input tokens with a cache hit.
        self.cached_input = cached_input

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input is not None:
            result['input'] = self.input

        if self.output is not None:
            result['output'] = self.output

        if self.cached_input is not None:
            result['cachedInput'] = self.cached_input

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('input') is not None:
            self.input = m.get('input')

        if m.get('output') is not None:
            self.output = m.get('output')

        if m.get('cachedInput') is not None:
            self.cached_input = m.get('cachedInput')

        return self

