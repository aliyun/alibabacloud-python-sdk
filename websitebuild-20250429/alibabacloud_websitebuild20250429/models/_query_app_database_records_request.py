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
        # The business ID of the target site. Use a site that the current account has permissions to manage and that has initialized the standard CMS.
        self.biz_id = biz_id
        # The starting point for cursor-based pagination. Do not pass this parameter for the first query. For subsequent queries, pass the NextCursor value from the previous page as is, retaining six decimal places for the UTC time.
        self.cursor = cursor
        # The list of filter conditions. Each condition specifies a field (Field), an operator (Op), and a comparison value (Value).
        self.filters = filters
        # The associated data to return simultaneously. For products, you can expand product_skus and product_category_links.
        self.include = include
        # Specifies whether to include soft-deleted primary records. Default value: false.
        self.include_deleted = include_deleted
        # Specifies whether to include soft-deleted child records when expanding associated data. Default value: false.
        self.include_deleted_children = include_deleted_children
        # Specifies whether to count the total number of records that meet the conditions. Standard pagination counts the total by default, while cursor-based pagination does not.
        self.need_total = need_total
        # The sorting rules for standard paging. The Direction parameter can be set to asc or desc. Cursor-based paging is fixed in ascending order by update time and primary key.
        self.order_by = order_by
        # The page number for standard pagination. Pages start from 1.
        self.page = page
        # The number of records per page. Default value: 20. Standard pagination supports up to 200 records per page, and cursor-based pagination supports up to 500 records per page.
        self.page_size = page_size
        # The pagination mode. offset queries by page number, and cursor queries by cursor. Default value: offset.
        self.pagination_mode = pagination_mode
        # The list of field names to return. When synchronizing records with versions, we recommend including id, revision, and updated_at.
        self.select = select
        # The name of the site content table. Use lowercase table names. The available options depend on the operation. For example, products represents commodities.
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

