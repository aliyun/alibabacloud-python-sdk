# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ververica20220718 import models as main_models
from darabonba.model import DaraModel

class ResolveGitConflictAsyncRequest(DaraModel):
    def __init__(
        self,
        conflicts: List[main_models.Conflict] = None,
        latest_commit_id: str = None,
    ):
        # The list of conflicting files. The list must include the resolved file content.
        # 
        # This parameter is required.
        self.conflicts = conflicts
        # The latest commit ID returned in the pull result.
        # 
        # This parameter is required.
        self.latest_commit_id = latest_commit_id

    def validate(self):
        if self.conflicts:
            for v1 in self.conflicts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['conflicts'] = []
        if self.conflicts is not None:
            for k1 in self.conflicts:
                result['conflicts'].append(k1.to_map() if k1 else None)

        if self.latest_commit_id is not None:
            result['latestCommitId'] = self.latest_commit_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.conflicts = []
        if m.get('conflicts') is not None:
            for k1 in m.get('conflicts'):
                temp_model = main_models.Conflict()
                self.conflicts.append(temp_model.from_map(k1))

        if m.get('latestCommitId') is not None:
            self.latest_commit_id = m.get('latestCommitId')

        return self

