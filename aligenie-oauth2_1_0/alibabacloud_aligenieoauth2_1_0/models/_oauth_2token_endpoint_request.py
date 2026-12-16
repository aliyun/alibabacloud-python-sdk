# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OAuth2TokenEndpointRequest(DaraModel):
    def __init__(
        self,
        code: str = None,
        grant_type: str = None,
        redirect_uri: str = None,
        refresh_token: str = None,
    ):
        # Authorization code. It is required when exchanging an authorization code for an access token.
        self.code = code
        # Grant type, required.  
        # authorization_code: Use an authorization code to obtain an access token.  
        # refresh_token: Refresh an access token.
        self.grant_type = grant_type
        # Redirection URI. This value must exactly match the parameter value you provided in the initial authorization request. Required when exchanging an authorization code for an access token.
        self.redirect_uri = redirect_uri
        # Refresh token, required when refreshing an access token.
        self.refresh_token = refresh_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.grant_type is not None:
            result['GrantType'] = self.grant_type

        if self.redirect_uri is not None:
            result['RedirectUri'] = self.redirect_uri

        if self.refresh_token is not None:
            result['RefreshToken'] = self.refresh_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('GrantType') is not None:
            self.grant_type = m.get('GrantType')

        if m.get('RedirectUri') is not None:
            self.redirect_uri = m.get('RedirectUri')

        if m.get('RefreshToken') is not None:
            self.refresh_token = m.get('RefreshToken')

        return self

