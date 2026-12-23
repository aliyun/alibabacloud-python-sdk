# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveNisTrafficAnalyzerDataMappingRequest(DaraModel):
    def __init__(
        self,
        dry_run: bool = None,
        mapping_id: str = None,
    ):
        self.dry_run = dry_run
        self.mapping_id = mapping_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.mapping_id is not None:
            result['MappingId'] = self.mapping_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('MappingId') is not None:
            self.mapping_id = m.get('MappingId')

        return self

