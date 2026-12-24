# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ConnectDatabaseRequest(DaraModel):
    def __init__(
        self,
        db_name: str = None,
        db_password: str = None,
        db_type: str = None,
        db_user_name: str = None,
        gateway_id: str = None,
        host: str = None,
        port: int = None,
    ):
        # The name of the database.
        self.db_name = db_name
        # The password used to access the database.
        self.db_password = db_password
        # The type of the database.
        self.db_type = db_type
        # The username used to access the database.
        self.db_user_name = db_user_name
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The address used to access the database through the host where the gateway resides.
        # 
        # This parameter is required.
        self.host = host
        # The port used to access the database through the host where the gateway resides.
        # 
        # This parameter is required.
        self.port = port

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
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

        return self

