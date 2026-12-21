# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ExtractTextWatermarkResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        decision_code: int = None,
        detected: bool = None,
        extraction_version: str = None,
        http_status_code: str = None,
        message: str = None,
        possible_watermark_probability: float = None,
        request_id: str = None,
        scope: str = None,
        success: bool = None,
        warnings: List[str] = None,
    ):
        # Indicates whether the request is successful. The value OK is returned if the request is successful.
        self.code = code
        # The decision code. A value of 100 indicates that a watermark with the specified key is detected. A value of 10 indicates insufficient evidence to draw a conclusion.
        self.decision_code = decision_code
        # Indicates whether a watermark is detected.
        self.detected = detected
        # The extraction algorithm version.
        self.extraction_version = extraction_version
        # The HTTP status code. A value of 200 is returned if the request is successful.
        self.http_status_code = http_status_code
        # The request-level description or error cause. For extraction operations, this is the decision description when the request is successful.
        self.message = message
        # The probability of a possible watermark. This parameter is returned only when the decision code is 10.
        self.possible_watermark_probability = possible_watermark_probability
        # The request ID.
        self.request_id = request_id
        # The decision scope.
        self.scope = scope
        # Indicates whether the request is successful.
        self.success = success
        # The algorithm warnings.
        self.warnings = warnings

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.decision_code is not None:
            result['DecisionCode'] = self.decision_code

        if self.detected is not None:
            result['Detected'] = self.detected

        if self.extraction_version is not None:
            result['ExtractionVersion'] = self.extraction_version

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.possible_watermark_probability is not None:
            result['PossibleWatermarkProbability'] = self.possible_watermark_probability

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.success is not None:
            result['Success'] = self.success

        if self.warnings is not None:
            result['Warnings'] = self.warnings

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('DecisionCode') is not None:
            self.decision_code = m.get('DecisionCode')

        if m.get('Detected') is not None:
            self.detected = m.get('Detected')

        if m.get('ExtractionVersion') is not None:
            self.extraction_version = m.get('ExtractionVersion')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PossibleWatermarkProbability') is not None:
            self.possible_watermark_probability = m.get('PossibleWatermarkProbability')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Warnings') is not None:
            self.warnings = m.get('Warnings')

        return self

