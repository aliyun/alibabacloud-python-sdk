# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RunDecisionModelShrinkRequest(DaraModel):
    def __init__(
        self,
        input_shrink: str = None,
        model_code: str = None,
    ):
        # The model input. Specify a JSON object that contains the shared context `state` and the question set `questions`. You can submit 1 to 16 questions at a time. The example in the table only determines the refund status. For the combined usage of the three question types, refer to the supplementary description of request parameters below.
        # 
        # This parameter is required.
        self.input_shrink = input_shrink
        # The decision model specification. Explicitly specify `JEV_PLUS` or `JEV_TURBO` in the request.
        self.model_code = model_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input_shrink is not None:
            result['Input'] = self.input_shrink

        if self.model_code is not None:
            result['ModelCode'] = self.model_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Input') is not None:
            self.input_shrink = m.get('Input')

        if m.get('ModelCode') is not None:
            self.model_code = m.get('ModelCode')

        return self

