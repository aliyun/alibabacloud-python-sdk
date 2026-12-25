# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TestInstanceConnectionRequest(DaraModel):
    def __init__(
        self,
        account: str = None,
        db_type: str = None,
        host: str = None,
        id: str = None,
        instance_resource_id: str = None,
        instance_source: str = None,
        password: str = None,
        port: str = None,
        region: str = None,
    ):
        # The name of the account.
        self.account = account
        # The database type. For valid values, see [DbType parameter description](https://help.aliyun.com/document_detail/198106.html).
        self.db_type = db_type
        # The connection endpoint of the instance.
        self.host = host
        # The ID of the instance.
        self.id = id
        # The ID of the Alibaba Cloud database instance.
        self.instance_resource_id = instance_resource_id
        # The source of the instance.
        self.instance_source = instance_source
        # The database password.
        self.password = password
        # The connection port of the database.
        self.port = port
        # The region ID of the instance.
        self.region = region

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account is not None:
            result['Account'] = self.account

        if self.db_type is not None:
            result['DbType'] = self.db_type

        if self.host is not None:
            result['Host'] = self.host

        if self.id is not None:
            result['Id'] = self.id

        if self.instance_resource_id is not None:
            result['InstanceResourceId'] = self.instance_resource_id

        if self.instance_source is not None:
            result['InstanceSource'] = self.instance_source

        if self.password is not None:
            result['Password'] = self.password

        if self.port is not None:
            result['Port'] = self.port

        if self.region is not None:
            result['Region'] = self.region

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Account') is not None:
            self.account = m.get('Account')

        if m.get('DbType') is not None:
            self.db_type = m.get('DbType')

        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('InstanceResourceId') is not None:
            self.instance_resource_id = m.get('InstanceResourceId')

        if m.get('InstanceSource') is not None:
            self.instance_source = m.get('InstanceSource')

        if m.get('Password') is not None:
            self.password = m.get('Password')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        return self

