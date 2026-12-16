# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OAuth2RevocationEndpointRequest(DaraModel):
    def __init__(
        self,
        token: str = None,
        token_type_hint: str = None,
    ):
        # The token to revoke, which can be an access token or a refresh token.  
        # If an access_token is provided, only the access token is revoked, and the refresh token can still be used to obtain a new access token.  
        # If a refresh_token is provided, both the access token and the corresponding refresh token are revoked.
        self.token = token
        # A hint about the type of token being revoked, which can be access_token or refresh_token, to help the authorization server identify the token type.
        self.token_type_hint = token_type_hint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.token is not None:
            result['Token'] = self.token

        if self.token_type_hint is not None:
            result['TokenTypeHint'] = self.token_type_hint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Token') is not None:
            self.token = m.get('Token')

        if m.get('TokenTypeHint') is not None:
            self.token_type_hint = m.get('TokenTypeHint')

        return self

