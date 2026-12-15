# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dlfnext20250310 import models as main_models
from darabonba.model import DaraModel

class CleanRoomAnalysisOutput(DaraModel):
    def __init__(
        self,
        max_rows: int = None,
        name: str = None,
        output_destination: main_models.CleanRoomOutputDestination = None,
    ):
        # The maximum number of rows allowed for output in a single run. The value must be a positive integer ranging from 1 to 2147483646.
        self.max_rows = max_rows
        # The name of the logical output table, which must match the regular expression [a-z][a-z0-9_]{0,127}. At runtime, a runId suffix is appended, and the data is written directly to the destination Paimon database configured by the workspace creator.
        self.name = name
        # The destination output database information frozen when the analysis version is submitted. This information is derived from the outputDestination configuration of the workspace creator and does not need to be specified when submitting an analysis request.
        self.output_destination = output_destination

    def validate(self):
        if self.output_destination:
            self.output_destination.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_rows is not None:
            result['maxRows'] = self.max_rows

        if self.name is not None:
            result['name'] = self.name

        if self.output_destination is not None:
            result['outputDestination'] = self.output_destination.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxRows') is not None:
            self.max_rows = m.get('maxRows')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('outputDestination') is not None:
            temp_model = main_models.CleanRoomOutputDestination()
            self.output_destination = temp_model.from_map(m.get('outputDestination'))

        return self

