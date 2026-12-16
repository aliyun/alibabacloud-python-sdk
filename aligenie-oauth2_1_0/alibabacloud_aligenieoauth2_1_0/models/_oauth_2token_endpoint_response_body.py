# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OAuth2TokenEndpointResponseBody(DaraModel):
    def __init__(
        self,
        access_token: str = None,
        expires_in: int = None,
        refresh_token: str = None,
        request_id: str = None,
        scope: str = None,
        token_type: str = None,
    ):
        # The token issued by Tmall Genie to your application.
        self.access_token = access_token
        # The remaining lifecycle of the access token, in seconds.
        self.expires_in = expires_in
        # A token that can be used to obtain a new access token.
        self.refresh_token = refresh_token
        # Request ID.
        self.request_id = request_id
        # The permission scope granted by the access_token, represented as a space-separated list of case-sensitive strings.
        self.scope = scope
        # The type of the returned token. Currently, the value of this field is always set to Bearer.
        self.token_type = token_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_token is not None:
            result['AccessToken'] = self.access_token

        if self.expires_in is not None:
            result['ExpiresIn'] = self.expires_in

        if self.refresh_token is not None:
            result['RefreshToken'] = self.refresh_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.token_type is not None:
            result['TokenType'] = self.token_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessToken') is not None:
            self.access_token = m.get('AccessToken')

        if m.get('ExpiresIn') is not None:
            self.expires_in = m.get('ExpiresIn')

        if m.get('RefreshToken') is not None:
            self.refresh_token = m.get('RefreshToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('TokenType') is not None:
            self.token_type = m.get('TokenType')

        return self

