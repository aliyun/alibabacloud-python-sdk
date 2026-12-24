# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddDatabaseRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        db_description: str = None,
        db_name: str = None,
        db_password: str = None,
        db_type: str = None,
        db_user_name: str = None,
        gateway_id: str = None,
        host: str = None,
        port: int = None,
        region_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. The client generates the token. The token must be unique across different requests and is case-sensitive. The token can be up to 64 ASCII characters in length.
        self.client_token = client_token
        # The description of the database.
        self.db_description = db_description
        # The name of the database.
        self.db_name = db_name
        # The password used to access the database.
        # 
        # > Used only to verify whether the database connection is successful. No other operations are performed.
        self.db_password = db_password
        # The type of the database.
        self.db_type = db_type
        # The username used to access the database.
        self.db_user_name = db_user_name
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The address used to access the database through the host where the gateway is deployed.
        # 
        # This parameter is required.
        self.host = host
        # The port used to access the database through the host where the gateway is deployed.
        # 
        # This parameter is required.
        self.port = port
        # The region where the database resides.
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
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.db_description is not None:
            result['DbDescription'] = self.db_description

        if self.db_name is not None:
            result['DbName'] = self.db_name

        if self.db_password is not None:
            result['DbPassword'] = self.db_password

        if self.db_type is not None:
            result['DbType'] = self.db_type

        if self.db_user_name is not None:
            result['DbUserName'] = self.db_user_name

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.host is not None:
            result['Host'] = self.host

        if self.port is not None:
            result['Port'] = self.port

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DbDescription') is not None:
            self.db_description = m.get('DbDescription')

        if m.get('DbName') is not None:
            self.db_name = m.get('DbName')

        if m.get('DbPassword') is not None:
            self.db_password = m.get('DbPassword')

        if m.get('DbType') is not None:
            self.db_type = m.get('DbType')

        if m.get('DbUserName') is not None:
            self.db_user_name = m.get('DbUserName')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

