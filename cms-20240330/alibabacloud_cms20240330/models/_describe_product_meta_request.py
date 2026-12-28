# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeProductMetaRequest(DaraModel):
    def __init__(
        self,
        aliyun_lang: str = None,
        category: str = None,
        max_results: int = None,
        namespace: str = None,
        next_token: str = None,
        product_code: str = None,
    ):
        # The language of the description text for metrics and system events. Set this parameter to zh to prefer Chinese, or set it to en to prefer English.
        self.aliyun_lang = aliyun_lang
        # The product specification category code of the metric used to filter Alibaba Cloud services. The match is case-insensitive.
        self.category = category
        # The maximum number of products to return per page.
        self.max_results = max_results
        # The metric namespace used to filter Alibaba Cloud services. The match is case-insensitive.
        self.namespace = namespace
        # The pagination token used to query the next page. Leave this parameter empty for the first query. To query the next page, pass the nextToken value from the previous response as is and keep the filter conditions unchanged. Asterisks in the example indicate masked characters.
        self.next_token = next_token
        # The product code used to filter Alibaba Cloud services. The match is case-insensitive.
        self.product_code = product_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aliyun_lang is not None:
            result['aliyunLang'] = self.aliyun_lang

        if self.category is not None:
            result['category'] = self.category

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.namespace is not None:
            result['namespace'] = self.namespace

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.product_code is not None:
            result['productCode'] = self.product_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aliyunLang') is not None:
            self.aliyun_lang = m.get('aliyunLang')

        if m.get('category') is not None:
            self.category = m.get('category')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('productCode') is not None:
            self.product_code = m.get('productCode')

        return self

