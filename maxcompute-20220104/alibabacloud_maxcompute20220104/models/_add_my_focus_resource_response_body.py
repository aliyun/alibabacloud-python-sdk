# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class AddMyFocusResourceResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.AddMyFocusResourceResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The focused resource that is successfully added. The response returns the resource type, name, and extended information from the request.
        self.data = data
        # The error code returned when the call fails.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_msg = error_msg
        # The HTTP status code corresponding to the error response. The example shows the status code for a request parameter validation failure.
        self.http_code = http_code
        # The request ID of the current call. You can use this ID to query request logs and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.AddMyFocusResourceResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self



class AddMyFocusResourceResponseBodyData(DaraModel):
    def __init__(
        self,
        res_ext: str = None,
        res_name: str = None,
        res_type: str = None,
    ):
        # The optional extended information saved with the focus entry. The console saves the region where the resource is located as a JSON string.
        self.res_ext = res_ext
        # The name of the resource to focus on. Use the project name for projects and the quota name for quotas.
        self.res_name = res_name
        # The type of the resource to focus on. Use PROJECT for projects.
        self.res_type = res_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.res_ext is not None:
            result['resExt'] = self.res_ext

        if self.res_name is not None:
            result['resName'] = self.res_name

        if self.res_type is not None:
            result['resType'] = self.res_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('resExt') is not None:
            self.res_ext = m.get('resExt')

        if m.get('resName') is not None:
            self.res_name = m.get('resName')

        if m.get('resType') is not None:
            self.res_type = m.get('resType')

        return self

