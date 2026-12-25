# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class ListAssetCategoriesResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListAssetCategoriesResponseBodyData] = None,
        error_code: str = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The folder tree (up to 4 levels).
        self.data = data
        # The error code.
        self.error_code = error_code
        # The error message.
        self.error_message = error_message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # - **true**: The request is successful.
        # - **false**: The request fails.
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
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListAssetCategoriesResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListAssetCategoriesResponseBodyData(DaraModel):
    def __init__(
        self,
        children: List[main_models.ListAssetCategoriesResponseBodyDataChildren] = None,
        depth: int = None,
        description: str = None,
        id: int = None,
        name: str = None,
        path: str = None,
    ):
        # The list of subfolders.
        self.children = children
        # The level relative to the query starting point (starting from 1).
        self.depth = depth
        # The folder description.
        self.description = description
        # The folder ID.
        self.id = id
        # The folder name.
        self.name = name
        # The folder path from the query starting point.
        self.path = path

    def validate(self):
        if self.children:
            for v1 in self.children:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Children'] = []
        if self.children is not None:
            for k1 in self.children:
                result['Children'].append(k1.to_map() if k1 else None)

        if self.depth is not None:
            result['Depth'] = self.depth

        if self.description is not None:
            result['Description'] = self.description

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.path is not None:
            result['Path'] = self.path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.children = []
        if m.get('Children') is not None:
            for k1 in m.get('Children'):
                temp_model = main_models.ListAssetCategoriesResponseBodyDataChildren()
                self.children.append(temp_model.from_map(k1))

        if m.get('Depth') is not None:
            self.depth = m.get('Depth')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        return self

class ListAssetCategoriesResponseBodyDataChildren(DaraModel):
    def __init__(
        self,
        children: List[main_models.ListAssetCategoriesResponseBodyDataChildrenChildren] = None,
        depth: int = None,
        description: str = None,
        id: int = None,
        name: str = None,
        path: str = None,
    ):
        # The list of subfolders.
        self.children = children
        # The level relative to the query starting point (starting from 1).
        self.depth = depth
        # The folder description.
        self.description = description
        # The folder ID.
        self.id = id
        # The folder name.
        self.name = name
        # The folder path from the query starting point.
        self.path = path

    def validate(self):
        if self.children:
            for v1 in self.children:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Children'] = []
        if self.children is not None:
            for k1 in self.children:
                result['Children'].append(k1.to_map() if k1 else None)

        if self.depth is not None:
            result['Depth'] = self.depth

        if self.description is not None:
            result['Description'] = self.description

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.path is not None:
            result['Path'] = self.path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.children = []
        if m.get('Children') is not None:
            for k1 in m.get('Children'):
                temp_model = main_models.ListAssetCategoriesResponseBodyDataChildrenChildren()
                self.children.append(temp_model.from_map(k1))

        if m.get('Depth') is not None:
            self.depth = m.get('Depth')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        return self

class ListAssetCategoriesResponseBodyDataChildrenChildren(DaraModel):
    def __init__(
        self,
        children: List[main_models.ListAssetCategoriesResponseBodyDataChildrenChildrenChildren] = None,
        depth: int = None,
        description: str = None,
        id: int = None,
        name: str = None,
        path: str = None,
    ):
        # The list of subfolders.
        self.children = children
        # The level relative to the query starting point (starting from 1).
        self.depth = depth
        # The folder description.
        self.description = description
        # The folder ID.
        self.id = id
        # The folder name.
        self.name = name
        # The folder path from the query starting point.
        self.path = path

    def validate(self):
        if self.children:
            for v1 in self.children:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Children'] = []
        if self.children is not None:
            for k1 in self.children:
                result['Children'].append(k1.to_map() if k1 else None)

        if self.depth is not None:
            result['Depth'] = self.depth

        if self.description is not None:
            result['Description'] = self.description

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.path is not None:
            result['Path'] = self.path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.children = []
        if m.get('Children') is not None:
            for k1 in m.get('Children'):
                temp_model = main_models.ListAssetCategoriesResponseBodyDataChildrenChildrenChildren()
                self.children.append(temp_model.from_map(k1))

        if m.get('Depth') is not None:
            self.depth = m.get('Depth')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        return self

class ListAssetCategoriesResponseBodyDataChildrenChildrenChildren(DaraModel):
    def __init__(
        self,
        depth: int = None,
        description: str = None,
        id: int = None,
        name: str = None,
        path: str = None,
    ):
        # The level relative to the query starting point (starting from 1).
        self.depth = depth
        # The folder description.
        self.description = description
        # The folder ID.
        self.id = id
        # The folder name.
        self.name = name
        # The folder path from the query starting point.
        self.path = path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.depth is not None:
            result['Depth'] = self.depth

        if self.description is not None:
            result['Description'] = self.description

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.path is not None:
            result['Path'] = self.path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Depth') is not None:
            self.depth = m.get('Depth')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        return self

