# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class CreateSparkSessionRequest(DaraModel):
    def __init__(
        self,
        livy_config: Dict[str, str] = None,
        livy_name: str = None,
        project_name: str = None,
        quota_nick_name: str = None,
        spark_config: str = None,
    ):
        # The Livy server configuration used to match or create a Livy server. Both keys and values are strings.
        self.livy_config = livy_config
        # The name of the Livy server to reuse. If omitted, the service matches a server from the pool and creates one if necessary.
        self.livy_name = livy_name
        # The name of the MaxCompute project where the Spark session is created.
        self.project_name = project_name
        # The name of the MaxCompute compute quota used by the session. If a Livy server is specified, the quota must match the quota of the Livy server.
        self.quota_nick_name = quota_nick_name
        # The Spark session configuration, passed as a Base64-encoded string of a JSON object. The example configures two executors.
        self.spark_config = spark_config

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.livy_config is not None:
            result['livyConfig'] = self.livy_config

        if self.livy_name is not None:
            result['livyName'] = self.livy_name

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.quota_nick_name is not None:
            result['quotaNickName'] = self.quota_nick_name

        if self.spark_config is not None:
            result['sparkConfig'] = self.spark_config

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('livyConfig') is not None:
            self.livy_config = m.get('livyConfig')

        if m.get('livyName') is not None:
            self.livy_name = m.get('livyName')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('quotaNickName') is not None:
            self.quota_nick_name = m.get('quotaNickName')

        if m.get('sparkConfig') is not None:
            self.spark_config = m.get('sparkConfig')

        return self

