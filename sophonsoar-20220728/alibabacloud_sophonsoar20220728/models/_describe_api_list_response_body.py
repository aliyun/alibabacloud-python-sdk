# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_sophonsoar20220728 import models as main_models
from darabonba.model import DaraModel

class DescribeApiListResponseBody(DaraModel):
    def __init__(
        self,
        api_list: List[main_models.DescribeApiListResponseBodyApiList] = None,
        request_id: str = None,
    ):
        # The information about the service.
        self.api_list = api_list
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.api_list:
            for v1 in self.api_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ApiList'] = []
        if self.api_list is not None:
            for k1 in self.api_list:
                result['ApiList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.api_list = []
        if m.get('ApiList') is not None:
            for k1 in m.get('ApiList'):
                temp_model = main_models.DescribeApiListResponseBodyApiList()
                self.api_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeApiListResponseBodyApiList(DaraModel):
    def __init__(
        self,
        doc_url: str = None,
        hide_flag: bool = None,
        pop_code: str = None,
        product_name: str = None,
        request_url: Dict[str, Any] = None,
    ):
        # The link to the API references of the Alibaba Cloud service.
        self.doc_url = doc_url
        self.hide_flag = hide_flag
        # The POP code of the Alibaba Cloud service.
        self.pop_code = pop_code
        # The name of the Alibaba Cloud service.
        self.product_name = product_name
        self.request_url = request_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.doc_url is not None:
            result['DocUrl'] = self.doc_url

        if self.hide_flag is not None:
            result['HideFlag'] = self.hide_flag

        if self.pop_code is not None:
            result['PopCode'] = self.pop_code

        if self.product_name is not None:
            result['ProductName'] = self.product_name

        if self.request_url is not None:
            result['RequestUrl'] = self.request_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DocUrl') is not None:
            self.doc_url = m.get('DocUrl')

        if m.get('HideFlag') is not None:
            self.hide_flag = m.get('HideFlag')

        if m.get('PopCode') is not None:
            self.pop_code = m.get('PopCode')

        if m.get('ProductName') is not None:
            self.product_name = m.get('ProductName')

        if m.get('RequestUrl') is not None:
            self.request_url = m.get('RequestUrl')

        return self

