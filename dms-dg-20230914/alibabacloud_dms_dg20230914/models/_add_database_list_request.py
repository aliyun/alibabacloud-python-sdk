# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddDatabaseListRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        database_string: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. The client generates the token. The token must be unique across different requests, is case-sensitive, and can be up to 64 ASCII characters in length.
        self.client_token = client_token
        # The information about the databases to be added.
        # 
        # This parameter is required.
        self.database_string = database_string

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.database_string is not None:
            result['DatabaseString'] = self.database_string

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DatabaseString') is not None:
            self.database_string = m.get('DatabaseString')

        return self

