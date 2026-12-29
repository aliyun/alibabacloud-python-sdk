# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpListFileCategoriesResponseBody(DaraModel):
    def __init__(
        self,
        file_category_list: List[main_models.SddpListFileCategoriesResponseBodyFileCategoryList] = None,
        request_id: str = None,
    ):
        # The list of file categories.
        self.file_category_list = file_category_list
        # The unique identifier of the request. You can use it to query call records.
        self.request_id = request_id

    def validate(self):
        if self.file_category_list:
            for v1 in self.file_category_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['FileCategoryList'] = []
        if self.file_category_list is not None:
            for k1 in self.file_category_list:
                result['FileCategoryList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.file_category_list = []
        if m.get('FileCategoryList') is not None:
            for k1 in m.get('FileCategoryList'):
                temp_model = main_models.SddpListFileCategoriesResponseBodyFileCategoryList()
                self.file_category_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class SddpListFileCategoriesResponseBodyFileCategoryList(DaraModel):
    def __init__(
        self,
        code: int = None,
        name: str = None,
    ):
        # The file category code. You can obtain it by calling SddpListFileCategories.
        self.code = code
        # The name of the file category.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

