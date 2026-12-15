# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAnalyzerResponseBody(DaraModel):
    def __init__(
        self,
        analyzer_arn: str = None,
        request_id: str = None,
    ):
        # The Alibaba Cloud Resource Name (ARN) of the Analyzer.
        self.analyzer_arn = analyzer_arn
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzer_arn is not None:
            result['AnalyzerArn'] = self.analyzer_arn

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzerArn') is not None:
            self.analyzer_arn = m.get('AnalyzerArn')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

