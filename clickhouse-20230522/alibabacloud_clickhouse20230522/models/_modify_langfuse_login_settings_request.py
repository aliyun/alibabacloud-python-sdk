# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyLangfuseLoginSettingsRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        disable_signup: bool = None,
        disable_username_password: bool = None,
        login_endpoint_type: str = None,
        region_id: str = None,
    ):
        # The Langfuse instance ID.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # Specifies whether to disable registration through the Langfuse UI. Valid values:
        # - true: Registration is disabled.
        # - false: Registration is allowed.
        # 
        # This parameter is required.
        self.disable_signup = disable_signup
        # Specifies whether to disable username and password logon. Valid values:
        # - true: Username and password logon is disabled.
        # - false: Username and password logon is allowed.
        # If username and password logon is disabled, users can log on only through SSO.
        # 
        # This parameter is required.
        self.disable_username_password = disable_username_password
        # The type of the logon endpoint. This parameter determines whether the SSO callback base URL uses a public endpoint or a VPC internal endpoint. Valid values:
        # - public: public network.
        # - vpc: VPC internal network.
        # The value is case-insensitive.
        # 
        # This parameter is required.
        self.login_endpoint_type = login_endpoint_type
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.disable_signup is not None:
            result['DisableSignup'] = self.disable_signup

        if self.disable_username_password is not None:
            result['DisableUsernamePassword'] = self.disable_username_password

        if self.login_endpoint_type is not None:
            result['LoginEndpointType'] = self.login_endpoint_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('DisableSignup') is not None:
            self.disable_signup = m.get('DisableSignup')

        if m.get('DisableUsernamePassword') is not None:
            self.disable_username_password = m.get('DisableUsernamePassword')

        if m.get('LoginEndpointType') is not None:
            self.login_endpoint_type = m.get('LoginEndpointType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

