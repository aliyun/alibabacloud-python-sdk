# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreatePipelineRequest(DaraModel):
    def __init__(
        self,
        name: str = None,
        priority: int = None,
        speed: str = None,
    ):
        # The name of the pipeline.
        # 
        # This parameter is required.
        self.name = name
        # The priority of the pipeline. Valid values: 1 to 10. Default value: 6. A larger value indicates a higher priority.
        self.priority = priority
        # The type of the pipeline. Valid values:
        # - Standard: standard pipeline
        # - Boost: accelerated transcoding pipeline
        # - NarrowBandHDV2: Narrowband HD 2.0 pipeline
        # 
        # This parameter is required.
        self.speed = speed

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.speed is not None:
            result['Speed'] = self.speed

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('Speed') is not None:
            self.speed = m.get('Speed')

        return self

