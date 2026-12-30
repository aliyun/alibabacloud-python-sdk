# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateApsDatasoureResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        dbcluster_id: str = None,
        data: str = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The API status code or POP error code.
        self.code = code
        # The cluster ID.
        self.dbcluster_id = dbcluster_id
        # The detailed usage of cluster resources.
        self.data = data
        # The HTTP status code returned by the request. A status code of 200 indicates that the request was successful.
        self.http_status_code = http_status_code
        # The additional information about the call result. Valid values:
        # - If the request is normal, **Success** is returned. 
        # - If the request is abnormal, a specific error code is returned.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The precheck result. Valid values:
        # 
        # - **success**: The check passed.
        # - **false**: The check failed.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.data is not None:
            result['Data'] = self.data

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

