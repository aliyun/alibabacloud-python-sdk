# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class DescribeProductMetaResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        product_codes: List[main_models.DescribeProductMetaResponseBodyProductCodes] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The actual maximum number of products per page used in this query.
        self.max_results = max_results
        # The pagination token for the next page. If more results are available, you can pass this value as is to the nextToken parameter in the next request. Asterisks in the example indicate masked characters.
        self.next_token = next_token
        # The list of Alibaba Cloud service metadata on the current page. Each entry aggregates metrics, system events, and inspection metadata by product code.
        self.product_codes = product_codes
        # Id of the request
        self.request_id = request_id
        # The total number of Alibaba Cloud services that meet the filter conditions, counted by product.
        self.total_count = total_count

    def validate(self):
        if self.product_codes:
            for v1 in self.product_codes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        result['productCodes'] = []
        if self.product_codes is not None:
            for k1 in self.product_codes:
                result['productCodes'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        self.product_codes = []
        if m.get('productCodes') is not None:
            for k1 in m.get('productCodes'):
                temp_model = main_models.DescribeProductMetaResponseBodyProductCodes()
                self.product_codes.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class DescribeProductMetaResponseBodyProductCodes(DaraModel):
    def __init__(
        self,
        event_meta: main_models.DescribeProductMetaResponseBodyProductCodesEventMeta = None,
        inspection_meta: main_models.DescribeProductMetaResponseBodyProductCodesInspectionMeta = None,
        metric_meta: main_models.DescribeProductMetaResponseBodyProductCodesMetricMeta = None,
        product_code: str = None,
    ):
        # The system event metadata of the Alibaba Cloud service.
        self.event_meta = event_meta
        # The inspection metadata of the Alibaba Cloud service.
        self.inspection_meta = inspection_meta
        # The metric metadata of the Alibaba Cloud service, organized by metric namespace.
        self.metric_meta = metric_meta
        # The product code of the Alibaba Cloud service for which metrics, system events, and inspection metadata are aggregated.
        self.product_code = product_code

    def validate(self):
        if self.event_meta:
            self.event_meta.validate()
        if self.inspection_meta:
            self.inspection_meta.validate()
        if self.metric_meta:
            self.metric_meta.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_meta is not None:
            result['eventMeta'] = self.event_meta.to_map()

        if self.inspection_meta is not None:
            result['inspectionMeta'] = self.inspection_meta.to_map()

        if self.metric_meta is not None:
            result['metricMeta'] = self.metric_meta.to_map()

        if self.product_code is not None:
            result['productCode'] = self.product_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('eventMeta') is not None:
            temp_model = main_models.DescribeProductMetaResponseBodyProductCodesEventMeta()
            self.event_meta = temp_model.from_map(m.get('eventMeta'))

        if m.get('inspectionMeta') is not None:
            temp_model = main_models.DescribeProductMetaResponseBodyProductCodesInspectionMeta()
            self.inspection_meta = temp_model.from_map(m.get('inspectionMeta'))

        if m.get('metricMeta') is not None:
            temp_model = main_models.DescribeProductMetaResponseBodyProductCodesMetricMeta()
            self.metric_meta = temp_model.from_map(m.get('metricMeta'))

        if m.get('productCode') is not None:
            self.product_code = m.get('productCode')

        return self

class DescribeProductMetaResponseBodyProductCodesMetricMeta(DaraModel):
    def __init__(
        self,
        namespaces: List[main_models.DescribeProductMetaResponseBodyProductCodesMetricMetaNamespaces] = None,
    ):
        # The list of metric namespaces for the Alibaba Cloud service.
        self.namespaces = namespaces

    def validate(self):
        if self.namespaces:
            for v1 in self.namespaces:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['namespaces'] = []
        if self.namespaces is not None:
            for k1 in self.namespaces:
                result['namespaces'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.namespaces = []
        if m.get('namespaces') is not None:
            for k1 in m.get('namespaces'):
                temp_model = main_models.DescribeProductMetaResponseBodyProductCodesMetricMetaNamespaces()
                self.namespaces.append(temp_model.from_map(k1))

        return self

class DescribeProductMetaResponseBodyProductCodesMetricMetaNamespaces(DaraModel):
    def __init__(
        self,
        categories: List[main_models.DescribeProductMetaResponseBodyProductCodesMetricMetaNamespacesCategories] = None,
        description: str = None,
        namespace: str = None,
    ):
        # The list of product specification categories under the metric namespace.
        self.categories = categories
        # The description of the metric namespace. The language is specified by aliyunLang.
        self.description = description
        # The identifier of the metric namespace for the Alibaba Cloud service.
        self.namespace = namespace

    def validate(self):
        if self.categories:
            for v1 in self.categories:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['categories'] = []
        if self.categories is not None:
            for k1 in self.categories:
                result['categories'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['description'] = self.description

        if self.namespace is not None:
            result['namespace'] = self.namespace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.categories = []
        if m.get('categories') is not None:
            for k1 in m.get('categories'):
                temp_model = main_models.DescribeProductMetaResponseBodyProductCodesMetricMetaNamespacesCategories()
                self.categories.append(temp_model.from_map(k1))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        return self

class DescribeProductMetaResponseBodyProductCodesMetricMetaNamespacesCategories(DaraModel):
    def __init__(
        self,
        category: str = None,
        description: str = None,
        entity_types: List[str] = None,
    ):
        # The product specification category code under the metric namespace.
        self.category = category
        # The description of the product specification category. The language is specified by aliyunLang.
        self.description = description
        # The list of entity type identifiers associated with the metric category.
        self.entity_types = entity_types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['category'] = self.category

        if self.description is not None:
            result['description'] = self.description

        if self.entity_types is not None:
            result['entityTypes'] = self.entity_types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('category') is not None:
            self.category = m.get('category')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('entityTypes') is not None:
            self.entity_types = m.get('entityTypes')

        return self

class DescribeProductMetaResponseBodyProductCodesInspectionMeta(DaraModel):
    def __init__(
        self,
        namespaces: List[main_models.DescribeProductMetaResponseBodyProductCodesInspectionMetaNamespaces] = None,
    ):
        # The list of inspection namespace entries under the Alibaba Cloud service.
        self.namespaces = namespaces

    def validate(self):
        if self.namespaces:
            for v1 in self.namespaces:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['namespaces'] = []
        if self.namespaces is not None:
            for k1 in self.namespaces:
                result['namespaces'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.namespaces = []
        if m.get('namespaces') is not None:
            for k1 in m.get('namespaces'):
                temp_model = main_models.DescribeProductMetaResponseBodyProductCodesInspectionMetaNamespaces()
                self.namespaces.append(temp_model.from_map(k1))

        return self

class DescribeProductMetaResponseBodyProductCodesInspectionMetaNamespaces(DaraModel):
    def __init__(
        self,
        category: str = None,
        display_name: str = None,
        entity_types: List[str] = None,
        namespace: str = None,
        product_code: str = None,
    ):
        # The inspection category code corresponding to the inspection namespace entry.
        self.category = category
        # The display name of the inspection namespace entry.
        self.display_name = display_name
        # The list of entity type identifiers associated with the inspection entry.
        self.entity_types = entity_types
        # The namespace identifier of the inspection entry.
        self.namespace = namespace
        # The code of the Alibaba Cloud service to which the inspection namespace belongs. For example, for Elastic Compute Service (ECS), ecs is an indicative value when this field is present. The current implementation may omit this field. Read the product code from the outer productCodes[].productCode instead.
        self.product_code = product_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['category'] = self.category

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.entity_types is not None:
            result['entityTypes'] = self.entity_types

        if self.namespace is not None:
            result['namespace'] = self.namespace

        if self.product_code is not None:
            result['productCode'] = self.product_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('category') is not None:
            self.category = m.get('category')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('entityTypes') is not None:
            self.entity_types = m.get('entityTypes')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        if m.get('productCode') is not None:
            self.product_code = m.get('productCode')

        return self

class DescribeProductMetaResponseBodyProductCodesEventMeta(DaraModel):
    def __init__(
        self,
        products: List[main_models.DescribeProductMetaResponseBodyProductCodesEventMetaProducts] = None,
    ):
        # The list of system event products under the Alibaba Cloud service.
        self.products = products

    def validate(self):
        if self.products:
            for v1 in self.products:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['products'] = []
        if self.products is not None:
            for k1 in self.products:
                result['products'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.products = []
        if m.get('products') is not None:
            for k1 in m.get('products'):
                temp_model = main_models.DescribeProductMetaResponseBodyProductCodesEventMetaProducts()
                self.products.append(temp_model.from_map(k1))

        return self

class DescribeProductMetaResponseBodyProductCodesEventMetaProducts(DaraModel):
    def __init__(
        self,
        description: str = None,
        product: str = None,
    ):
        # The description of the system event product. The language is specified by aliyunLang.
        self.description = description
        # The product identifier on the system event side.
        self.product = product

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.product is not None:
            result['product'] = self.product

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('product') is not None:
            self.product = m.get('product')

        return self

