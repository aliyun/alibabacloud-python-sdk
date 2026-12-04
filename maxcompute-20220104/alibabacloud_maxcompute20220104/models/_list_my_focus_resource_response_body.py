# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListMyFocusResourceResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListMyFocusResourceResponseBodyData] = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The list of resources that match the filter conditions. If no resources match the conditions, an empty list is returned.
        self.data = data
        # The error code returned when the call fails. The example indicates an internal server error.
        self.error_code = error_code
        # The error message returned when the call fails. The example indicates a database operation failure.
        self.error_msg = error_msg
        # The HTTP status code of the error response. The example indicates that the server encountered an unexpected exception.
        self.http_code = http_code
        # The request ID of the current call, which can be used to query request logs and troubleshoot exceptions.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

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
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.ListMyFocusResourceResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListMyFocusResourceResponseBodyData(DaraModel):
    def __init__(
        self,
        res_ext: str = None,
        res_name: str = None,
        res_type: str = None,
    ):
        # The extended information saved in the watchlist entry. The console saves the region of the resource as a JSON string.
        self.res_ext = res_ext
        # The project name or quota name of the watchlist entry.
        self.res_name = res_name
        # The resource type of the watchlist entry. The value is PROJECT for projects.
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

