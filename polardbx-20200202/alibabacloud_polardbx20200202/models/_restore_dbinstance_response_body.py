# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RestoreDBInstanceResponseBody(DaraModel):
    def __init__(
        self,
        config_version: int = None,
        dbinstance_name: str = None,
        order_id: str = None,
        request_id: str = None,
        status: str = None,
    ):
        # The version number of the serverless configuration. The version number increments after the configuration is changed.
        self.config_version = config_version
        # The name of the instance.
        self.dbinstance_name = dbinstance_name
        # The order ID.
        self.order_id = order_id
        # The request ID.
        self.request_id = request_id
        # The current status of the serverless operation or configuration.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config_version is not None:
            result['ConfigVersion'] = self.config_version

        if self.dbinstance_name is not None:
            result['DBInstanceName'] = self.dbinstance_name

        if self.order_id is not None:
            result['OrderId'] = self.order_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConfigVersion') is not None:
            self.config_version = m.get('ConfigVersion')

        if m.get('DBInstanceName') is not None:
            self.dbinstance_name = m.get('DBInstanceName')

        if m.get('OrderId') is not None:
            self.order_id = m.get('OrderId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

