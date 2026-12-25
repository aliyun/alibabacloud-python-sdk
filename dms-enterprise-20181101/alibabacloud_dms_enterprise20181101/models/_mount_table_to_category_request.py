# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MountTableToCategoryRequest(DaraModel):
    def __init__(
        self,
        category_id: int = None,
        category_path: str = None,
        create_missing_category: bool = None,
        db_id: str = None,
        parent_category_id: int = None,
        table_name: str = None,
        tid: int = None,
    ):
        # The ID of the target leaf category. This parameter and CategoryPath are mutually exclusive, and CategoryId takes precedence. You can call the ListAssetCategories operation to query the ID. If neither CategoryId nor CategoryPath is specified, the table is only unmounted from its existing categories.
        self.category_id = category_id
        # The path of the target category. Separate levels with forward slashes (/). The system locates existing categories level by level, up to four levels deep. The final category must be a leaf category.
        self.category_path = category_path
        # Specifies whether to create the categories in the CategoryPath level by level if they do not exist. Default value: false. If this parameter is set to false and the categories do not exist, a 404 error is returned to prevent accidental creation of categories due to incorrect paths.
        self.create_missing_category = create_missing_category
        # The database ID. You can call the [ListDatabases](https://help.aliyun.com/document_detail/141873.html) operation to obtain the database ID.
        # 
        # This parameter is required.
        self.db_id = db_id
        # The ID of the starting parent category for CategoryPath. If you leave this parameter empty, the search starts from the root category.
        self.parent_category_id = parent_category_id
        # The table name.
        # 
        # This parameter is required.
        self.table_name = table_name
        # The tenant ID. You can obtain the tenant ID by moving the pointer over the profile picture in the upper-right corner of the console. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_id is not None:
            result['CategoryId'] = self.category_id

        if self.category_path is not None:
            result['CategoryPath'] = self.category_path

        if self.create_missing_category is not None:
            result['CreateMissingCategory'] = self.create_missing_category

        if self.db_id is not None:
            result['DbId'] = self.db_id

        if self.parent_category_id is not None:
            result['ParentCategoryId'] = self.parent_category_id

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryId') is not None:
            self.category_id = m.get('CategoryId')

        if m.get('CategoryPath') is not None:
            self.category_path = m.get('CategoryPath')

        if m.get('CreateMissingCategory') is not None:
            self.create_missing_category = m.get('CreateMissingCategory')

        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('ParentCategoryId') is not None:
            self.parent_category_id = m.get('ParentCategoryId')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

