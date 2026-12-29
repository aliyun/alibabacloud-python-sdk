# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyConcernNecessityRequest(DaraModel):
    def __init__(
        self,
        concern_necessity: str = None,
        resource_directory_account_id: str = None,
    ):
        # The list of vulnerability priorities. Valid values:
        # - asap: High.
        # - later: Medium.
        # - nntf: Low.
        self.concern_necessity = concern_necessity
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.concern_necessity is not None:
            result['ConcernNecessity'] = self.concern_necessity

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConcernNecessity') is not None:
            self.concern_necessity = m.get('ConcernNecessity')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

