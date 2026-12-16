# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from darabonba.model import DaraModel

class QueryAppDatabaseRecordsRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        cursor: Dict[str, Any] = None,
        filters: List[Dict[str, Any]] = None,
        include: List[str] = None,
        include_deleted: bool = None,
        include_deleted_children: bool = None,
        need_total: bool = None,
        order_by: List[Dict[str, Any]] = None,
        page: int = None,
        page_size: int = None,
        pagination_mode: str = None,
        select: List[str] = None,
        table: str = None,
    ):
        self.biz_id = biz_id
        self.cursor = cursor
        self.filters = filters
        self.include = include
        self.include_deleted = include_deleted
        self.include_deleted_children = include_deleted_children
        self.need_total = need_total
        self.order_by = order_by
        self.page = page
        self.page_size = page_size
        self.pagination_mode = pagination_mode
        self.select = select
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.cursor is not None:
            result['Cursor'] = self.cursor

        if self.filters is not None:
            result['Filters'] = self.filters

        if self.include is not None:
            result['Include'] = self.include

        if self.include_deleted is not None:
            result['IncludeDeleted'] = self.include_deleted

        if self.include_deleted_children is not None:
            result['IncludeDeletedChildren'] = self.include_deleted_children

        if self.need_total is not None:
            result['NeedTotal'] = self.need_total

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.pagination_mode is not None:
            result['PaginationMode'] = self.pagination_mode

        if self.select is not None:
            result['Select'] = self.select

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('Cursor') is not None:
            self.cursor = m.get('Cursor')

        if m.get('Filters') is not None:
            self.filters = m.get('Filters')

        if m.get('Include') is not None:
            self.include = m.get('Include')

        if m.get('IncludeDeleted') is not None:
            self.include_deleted = m.get('IncludeDeleted')

        if m.get('IncludeDeletedChildren') is not None:
            self.include_deleted_children = m.get('IncludeDeletedChildren')

        if m.get('NeedTotal') is not None:
            self.need_total = m.get('NeedTotal')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PaginationMode') is not None:
            self.pagination_mode = m.get('PaginationMode')

        if m.get('Select') is not None:
            self.select = m.get('Select')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

