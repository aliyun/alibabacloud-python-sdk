# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dypnsapi20170525 import models as main_models
from darabonba.model import DaraModel

class DescribeVerifySchemeResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        scheme_query_result_dto: main_models.DescribeVerifySchemeResponseBodySchemeQueryResultDTO = None,
    ):
        # The status code.
        # 
        # - A value of OK indicates that the request is successful.
        # 
        # - For other error codes, see [Server API response codes](https://help.aliyun.com/document_detail/85198.html).
        self.code = code
        # The description of the status code.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The struct.
        self.scheme_query_result_dto = scheme_query_result_dto

    def validate(self):
        if self.scheme_query_result_dto:
            self.scheme_query_result_dto.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.scheme_query_result_dto is not None:
            result['SchemeQueryResultDTO'] = self.scheme_query_result_dto.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SchemeQueryResultDTO') is not None:
            temp_model = main_models.DescribeVerifySchemeResponseBodySchemeQueryResultDTO()
            self.scheme_query_result_dto = temp_model.from_map(m.get('SchemeQueryResultDTO'))

        return self

class DescribeVerifySchemeResponseBodySchemeQueryResultDTO(DaraModel):
    def __init__(
        self,
        app_encrypt_info: str = None,
    ):
        # The key generated when you create a scheme code in the console.
        self.app_encrypt_info = app_encrypt_info

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_encrypt_info is not None:
            result['AppEncryptInfo'] = self.app_encrypt_info

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppEncryptInfo') is not None:
            self.app_encrypt_info = m.get('AppEncryptInfo')

        return self

