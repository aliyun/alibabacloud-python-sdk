# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class SaveAppProductAtomicResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.SaveAppProductAtomicResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code returned when the request fails.
        self.code = code
        # The result of saving the product, its categories, and its specifications in a single transaction.
        self.data = data
        # The error message returned when the request fails.
        self.message = message
        # The unique identifier of the request. You can use this ID for troubleshooting.
        self.request_id = request_id
        # Indicates whether the request was successful. For batch operations, also check the processing result of each record.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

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

        if m.get('Data') is not None:
            temp_model = main_models.SaveAppProductAtomicResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class SaveAppProductAtomicResponseBodyData(DaraModel):
    def __init__(
        self,
        created: bool = None,
        product: Dict[str, Any] = None,
        product_category_links: List[Dict[str, Any]] = None,
        product_skus: List[Dict[str, Any]] = None,
        revision: int = None,
    ):
        # Indicates whether a record was created.
        self.created = created
        # The saved product main record.
        self.product = product
        # The product-category association records returned in this save operation.
        self.product_category_links = product_category_links
        # The SKU records returned in this save operation.
        self.product_skus = product_skus
        # The record version number after the operation is completed. You can use this version number for the next version check.
        self.revision = revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created is not None:
            result['Created'] = self.created

        if self.product is not None:
            result['Product'] = self.product

        if self.product_category_links is not None:
            result['ProductCategoryLinks'] = self.product_category_links

        if self.product_skus is not None:
            result['ProductSkus'] = self.product_skus

        if self.revision is not None:
            result['Revision'] = self.revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Created') is not None:
            self.created = m.get('Created')

        if m.get('Product') is not None:
            self.product = m.get('Product')

        if m.get('ProductCategoryLinks') is not None:
            self.product_category_links = m.get('ProductCategoryLinks')

        if m.get('ProductSkus') is not None:
            self.product_skus = m.get('ProductSkus')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        return self

