# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aideepsign20260511 import models as main_models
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
        point_summary: List[main_models.ExtractTextWatermarkResponseBodyPointSummary] = None,
        points_detail_json: str = None,
        possible_watermark_probability: float = None,
        request_id: str = None,
        scope: str = None,
        success: bool = None,
        warnings: List[str] = None,
    ):
        # Indicates whether the request is successful. "OK" is returned if the request is successful.
        self.code = code
        # The decision code. Valid values: 100: A watermark with the specified key is detected. 10: Insufficient evidence to draw a conclusion.
        self.decision_code = decision_code
        # Indicates whether a watermark is detected.
        self.detected = detected
        # The extraction algorithm version.
        self.extraction_version = extraction_version
        # The HTTP status code. A value of 200 is returned if the request is successful.
        self.http_status_code = http_status_code
        # The request-level description or error cause. For extraction operations, this is the decision description when the request is successful.
        self.message = message
        # The hierarchical hit statistics. Each element contains `Layer` (the watermark layer identifier), `Detected` (the number of candidate points in the layer), and `Matched` (the number of matched points in the layer).
        self.point_summary = point_summary
        # The hit point details in JSON format. This parameter is returned when `IncludePoints` is set to `true`. The size of the returned data may be large.
        self.points_detail_json = points_detail_json
        # The probability of a suspected watermark. This parameter is returned only when the watermark is suspected.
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
        if self.point_summary:
            for v1 in self.point_summary:
                 if v1:
                    v1.validate()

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

        result['PointSummary'] = []
        if self.point_summary is not None:
            for k1 in self.point_summary:
                result['PointSummary'].append(k1.to_map() if k1 else None)

        if self.points_detail_json is not None:
            result['PointsDetailJson'] = self.points_detail_json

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

        self.point_summary = []
        if m.get('PointSummary') is not None:
            for k1 in m.get('PointSummary'):
                temp_model = main_models.ExtractTextWatermarkResponseBodyPointSummary()
                self.point_summary.append(temp_model.from_map(k1))

        if m.get('PointsDetailJson') is not None:
            self.points_detail_json = m.get('PointsDetailJson')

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

class ExtractTextWatermarkResponseBodyPointSummary(DaraModel):
    def __init__(
        self,
        detected: int = None,
        layer: str = None,
        matched: int = None,
    ):
        # The number of candidate points in the layer.
        self.detected = detected
        # The watermark layer identifier.
        self.layer = layer
        # The number of matched points in the layer.
        self.matched = matched

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.detected is not None:
            result['Detected'] = self.detected

        if self.layer is not None:
            result['Layer'] = self.layer

        if self.matched is not None:
            result['Matched'] = self.matched

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Detected') is not None:
            self.detected = m.get('Detected')

        if m.get('Layer') is not None:
            self.layer = m.get('Layer')

        if m.get('Matched') is not None:
            self.matched = m.get('Matched')

        return self

