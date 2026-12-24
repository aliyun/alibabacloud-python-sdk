# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDatabaseRequest(DaraModel):
    def __init__(
        self,
        db_description: str = None,
        db_name: str = None,
        db_password: str = None,
        db_type: str = None,
        db_user_name: str = None,
        host: str = None,
        instance_id: str = None,
        port: int = None,
    ):
        # The database description.
        self.db_description = db_description
        # The name of the database.
        self.db_name = db_name
        # The password used to access the database.
        self.db_password = db_password
        # The database type.
        self.db_type = db_type
        # The username used to access the database.
        self.db_user_name = db_user_name
        # The address used to access the database through the host where the gateway resides.
        # 
        # This parameter is required.
        self.host = host
        # The database instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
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

        if self.host is not None:
            result['Host'] = self.host

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.port is not None:
            result['Port'] = self.port

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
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

        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        return self

