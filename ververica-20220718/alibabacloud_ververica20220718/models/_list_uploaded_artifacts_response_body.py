# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ververica20220718 import models as main_models
from darabonba.model import DaraModel

class ListUploadedArtifactsResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListUploadedArtifactsResponseBodyData] = None,
        error_code: str = None,
        error_message: str = None,
        http_code: int = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The list of uploaded artifacts.
        self.data = data
        # The error code. This parameter is not empty when the success parameter is false, and is empty when the success parameter is true.
        self.error_code = error_code
        # The error message. This parameter is not empty when the success parameter is false, and is empty when the success parameter is true.
        self.error_message = error_message
        # The business status code, which is always 200. The success parameter indicates whether the request is successful.
        self.http_code = http_code
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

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

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.ListUploadedArtifactsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class ListUploadedArtifactsResponseBodyData(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        file_name: str = None,
        remark: str = None,
        uri: str = None,
    ):
        # The creation time. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The file name.
        self.file_name = file_name
        # The remark.
        self.remark = remark
        # The URI of the artifact in the storage system.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.remark is not None:
            result['remark'] = self.remark

        if self.uri is not None:
            result['uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('remark') is not None:
            self.remark = m.get('remark')

        if m.get('uri') is not None:
            self.uri = m.get('uri')

        return self

