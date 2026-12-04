# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_imagesearch20201214 import models as main_models
from darabonba.model import DaraModel

class AddImageResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        message: str = None,
        pic_info: main_models.AddImageResponseBodyPicInfo = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code.
        # 
        # - 0: The request is successful.
        # - Non-zero: The request failed.
        self.code = code
        # The error message.
        # > No data is returned for a successful request. An error message is returned for a failed request.
        self.message = message
        # The category prediction and subject identification results.
        self.pic_info = pic_info
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.pic_info:
            self.pic_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.pic_info is not None:
            result['PicInfo'] = self.pic_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PicInfo') is not None:
            temp_model = main_models.AddImageResponseBodyPicInfo()
            self.pic_info = temp_model.from_map(m.get('PicInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class AddImageResponseBodyPicInfo(DaraModel):
    def __init__(
        self,
        all_categories: List[main_models.AddImageResponseBodyPicInfoAllCategories] = None,
        category_id: int = None,
        multi_region: List[main_models.AddImageResponseBodyPicInfoMultiRegion] = None,
        region: str = None,
    ):
        # All categories supported by the system.
        self.all_categories = all_categories
        # The category prediction result. If a category is specified in the request, the specified category is used.
        self.category_id = category_id
        # The collection of subject identification results.
        # > You must upgrade the SDK to V3.1.1 or later to use this parameter.
        self.multi_region = multi_region
        # The subject identification result. The subject area of the image. The format is `x1,x2,y1,y2`, where `x1,y1` specifies the upper-left corner and `x2,y2` specifies the lower-right corner. If a subject area is specified in the request, the specified subject area is used.
        self.region = region

    def validate(self):
        if self.all_categories:
            for v1 in self.all_categories:
                 if v1:
                    v1.validate()
        if self.multi_region:
            for v1 in self.multi_region:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AllCategories'] = []
        if self.all_categories is not None:
            for k1 in self.all_categories:
                result['AllCategories'].append(k1.to_map() if k1 else None)

        if self.category_id is not None:
            result['CategoryId'] = self.category_id

        result['MultiRegion'] = []
        if self.multi_region is not None:
            for k1 in self.multi_region:
                result['MultiRegion'].append(k1.to_map() if k1 else None)

        if self.region is not None:
            result['Region'] = self.region

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.all_categories = []
        if m.get('AllCategories') is not None:
            for k1 in m.get('AllCategories'):
                temp_model = main_models.AddImageResponseBodyPicInfoAllCategories()
                self.all_categories.append(temp_model.from_map(k1))

        if m.get('CategoryId') is not None:
            self.category_id = m.get('CategoryId')

        self.multi_region = []
        if m.get('MultiRegion') is not None:
            for k1 in m.get('MultiRegion'):
                temp_model = main_models.AddImageResponseBodyPicInfoMultiRegion()
                self.multi_region.append(temp_model.from_map(k1))

        if m.get('Region') is not None:
            self.region = m.get('Region')

        return self

class AddImageResponseBodyPicInfoMultiRegion(DaraModel):
    def __init__(
        self,
        region: str = None,
    ):
        # The subject identification result. The subject area of the image. The format is x1,x2,y1,y2, where x1,y1 specifies the upper-left corner and x2,y2 specifies the lower-right corner. If a subject area is specified in the request, the specified subject area is used.
        self.region = region

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.region is not None:
            result['Region'] = self.region

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Region') is not None:
            self.region = m.get('Region')

        return self



class AddImageResponseBodyPicInfoAllCategories(DaraModel):
    def __init__(
        self,
        id: int = None,
        name: str = None,
    ):
        # The category ID.
        self.id = id
        # The category name.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

