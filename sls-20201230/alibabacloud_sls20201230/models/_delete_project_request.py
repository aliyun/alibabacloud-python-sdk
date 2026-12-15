# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteProjectRequest(DaraModel):
    def __init__(
        self,
        force_delete: bool = None,
        move_to_recycle_bin: bool = None,
    ):
        # Specifies whether to force delete the project. If this parameter is set to true, the project bypasses the recycle bin and is permanently deleted, skipping the revoke process.
        self.force_delete = force_delete
        # Specifies whether to move the project to the recycle bin.
        self.move_to_recycle_bin = move_to_recycle_bin

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.force_delete is not None:
            result['forceDelete'] = self.force_delete

        if self.move_to_recycle_bin is not None:
            result['moveToRecycleBin'] = self.move_to_recycle_bin

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('forceDelete') is not None:
            self.force_delete = m.get('forceDelete')

        if m.get('moveToRecycleBin') is not None:
            self.move_to_recycle_bin = m.get('moveToRecycleBin')

        return self

