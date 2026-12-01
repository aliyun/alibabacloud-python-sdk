# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSnapshotRequest(DaraModel):
    def __init__(
        self,
        team_id: str = None,
    ):
        # The ID of the team to which the snapshot belongs. This parameter is required. If this parameter is not specified, the API returns a 400 error.
        self.team_id = team_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.team_id is not None:
            result['teamID'] = self.team_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('teamID') is not None:
            self.team_id = m.get('teamID')

        return self

