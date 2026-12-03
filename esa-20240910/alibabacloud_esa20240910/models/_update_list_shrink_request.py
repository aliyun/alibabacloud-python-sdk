# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateListShrinkRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        id: int = None,
        items_shrink: str = None,
        name: str = None,
    ):
        # The updated description of the list.
        # 
        # This parameter is required.
        self.description = description
        # The ID of the custom list. You can obtain the ID by calling the [ListLists](https://help.aliyun.com/document_detail/2850217.html) operation.
        # 
        # This parameter is required.
        self.id = id
        # The updated items in the list. The value is a JSON array string, such as `["1.1.1.1","2.2.2.2"]`.
        # 
        # **Full overwrite semantics**: The specified Items completely overwrite the existing list items instead of being appended to them.
        # 
        # > ⚠️ **If you do not specify this parameter or specify an empty value, the existing list items are cleared**. To retain the existing items and append new ones, call the GetList operation to retrieve the existing Items, concatenate the new items, and then submit them all at once.
        # 
        # **Item format**: The format depends on the Kind specified when the list was created. The UpdateList operation does not support modifying the Kind.
        # - If Kind is set to ip: Each item must be a valid IP address or CIDR block. If an item is invalid, the WrongValueMatched error is returned.
        # - For other Kind values: The item format follows the specified conventions. The number of items is limited by the tenant quota NumberItemsPerList. This limit does not apply to the ip kind.
        # 
        # This parameter is required.
        self.items_shrink = items_shrink
        # The updated name of the custom list. This parameter is required if you want to update the name. If you do not specify this parameter, the original name is retained.
        # 
        # **Naming rules**: The name can contain only letters, digits, and underscores (`^\w{1,64}$`) and must be 1 to 64 characters in length.
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.id is not None:
            result['Id'] = self.id

        if self.items_shrink is not None:
            result['Items'] = self.items_shrink

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Items') is not None:
            self.items_shrink = m.get('Items')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

