# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PushGitAsyncRequest(DaraModel):
    def __init__(
        self,
        commit_message: str = None,
    ):
        # The commit message.
        # 
        # This parameter is required.
        self.commit_message = commit_message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.commit_message is not None:
            result['commitMessage'] = self.commit_message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commitMessage') is not None:
            self.commit_message = m.get('commitMessage')

        return self

