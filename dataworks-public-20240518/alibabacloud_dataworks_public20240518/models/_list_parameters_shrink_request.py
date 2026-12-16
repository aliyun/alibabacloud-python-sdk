# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListParametersShrinkRequest(DaraModel):
    def __init__(
        self,
        ids_shrink: str = None,
        names_shrink: str = None,
        owner: str = None,
        page_number: int = None,
        page_size: int = None,
        project_id: int = None,
        scope: str = None,
        sort_by: str = None,
        type: str = None,
    ):
        # The list of parameter IDs.
        self.ids_shrink = ids_shrink
        # The list of full parameter names to query. Exact match by name.
        self.names_shrink = names_shrink
        # The account ID of the owner.
        self.owner = owner
        # The page number. Default value: 1.
        self.page_number = page_number
        # The number of entries to return on each page. Default value: 20.
        self.page_size = page_size
        # The ID of the workspace to query. This parameter is required when Scope is set to Project. You can obtain the ID by calling the [ListProjects](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListProjects) operation.
        self.project_id = project_id
        # The scope of the parameter. Default value: Project. Other types are not currently supported.
        self.scope = scope
        # The list of fields by which to sort the results. Fields such as modification time and creation time are supported. The format is SortField+SortOrder(Desc/Asc), where Asc can be omitted. Valid values for the sort field:
        # - ModifyTime (Desc/Asc)
        # - CreateTime (Desc/Asc)
        # - Name (Desc/Asc)
        self.sort_by = sort_by
        # The type of the parameter. Valid values:
        # - PlainConstant: plaintext constant
        # - SecretConstant: ciphertext constant
        # - Variable: variable
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ids_shrink is not None:
            result['Ids'] = self.ids_shrink

        if self.names_shrink is not None:
            result['Names'] = self.names_shrink

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.sort_by is not None:
            result['SortBy'] = self.sort_by

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Ids') is not None:
            self.ids_shrink = m.get('Ids')

        if m.get('Names') is not None:
            self.names_shrink = m.get('Names')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('SortBy') is not None:
            self.sort_by = m.get('SortBy')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

