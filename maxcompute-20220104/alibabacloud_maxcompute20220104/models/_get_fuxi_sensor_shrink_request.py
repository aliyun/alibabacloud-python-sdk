# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetFuxiSensorShrinkRequest(DaraModel):
    def __init__(
        self,
        access_id: str = None,
        access_key: str = None,
        auth_type: str = None,
        extend_params_shrink: str = None,
        h: str = None,
        instance_id: str = None,
        project_name: str = None,
        subkeys_shrink: str = None,
        token: str = None,
        yun_kp: str = None,
    ):
        # The legacy authentication parameter. You do not need to provide an AccessKey ID in this field for the current operation.
        self.access_id = access_id
        # The legacy authentication parameter. You do not need to provide an AccessKey secret in this field for the current operation.
        self.access_key = access_key
        # The legacy authentication parameter. This parameter can be omitted because the current operation uses the request identity to access the job instance.
        self.auth_type = auth_type
        # The query parameters. The value must include the log ID logId, the start time from, and the end time to. Time values are integer strings, and from must not be greater than to.
        self.extend_params_shrink = extend_params_shrink
        # The MaxCompute service registration endpoint.
        self.h = h
        # The instance ID is obtained from the path parameter instance. This query parameter can be omitted.
        self.instance_id = instance_id
        # The project name is obtained from the path parameter project. This query parameter can be omitted.
        self.project_name = project_name
        # The list of subkeys used by the selected LogView data items. If omitted, the value is an empty list.
        self.subkeys_shrink = subkeys_shrink
        # The legacy authentication parameter. You do not need to provide a token in this field for the current operation.
        self.token = token
        # The legacy account identifier. This parameter can be omitted because the current operation uses the request identity.
        self.yun_kp = yun_kp

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_id is not None:
            result['accessId'] = self.access_id

        if self.access_key is not None:
            result['accessKey'] = self.access_key

        if self.auth_type is not None:
            result['authType'] = self.auth_type

        if self.extend_params_shrink is not None:
            result['extendParams'] = self.extend_params_shrink

        if self.h is not None:
            result['h'] = self.h

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.subkeys_shrink is not None:
            result['subkeys'] = self.subkeys_shrink

        if self.token is not None:
            result['token'] = self.token

        if self.yun_kp is not None:
            result['yunKp'] = self.yun_kp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accessId') is not None:
            self.access_id = m.get('accessId')

        if m.get('accessKey') is not None:
            self.access_key = m.get('accessKey')

        if m.get('authType') is not None:
            self.auth_type = m.get('authType')

        if m.get('extendParams') is not None:
            self.extend_params_shrink = m.get('extendParams')

        if m.get('h') is not None:
            self.h = m.get('h')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('subkeys') is not None:
            self.subkeys_shrink = m.get('subkeys')

        if m.get('token') is not None:
            self.token = m.get('token')

        if m.get('yunKp') is not None:
            self.yun_kp = m.get('yunKp')

        return self

