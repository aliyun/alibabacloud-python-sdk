# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryAppDatabaseRecordsShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        cursor_shrink: str = None,
        filters_shrink: str = None,
        include_shrink: str = None,
        include_deleted: bool = None,
        include_deleted_children: bool = None,
        need_total: bool = None,
        order_by_shrink: str = None,
        page: int = None,
        page_size: int = None,
        pagination_mode: str = None,
        select_shrink: str = None,
        table: str = None,
    ):
        # The business ID of the target site. Use a site that the current account has permissions to manage and that has initialized the standard CMS.
        self.biz_id = biz_id
        # The starting point for cursor-based pagination. Do not pass this parameter for the first query. For subsequent queries, pass the NextCursor value from the previous page as is, retaining six decimal places for the UTC time.
        self.cursor_shrink = cursor_shrink
        # The list of filter conditions. Each condition specifies a field (Field), an operator (Op), and a comparison value (Value).
        self.filters_shrink = filters_shrink
        # The associated data to return simultaneously. For products, you can expand product_skus and product_category_links.
        self.include_shrink = include_shrink
        # Specifies whether to include soft-deleted primary records. Default value: false.
        self.include_deleted = include_deleted
        # Specifies whether to include soft-deleted child records when expanding associated data. Default value: false.
        self.include_deleted_children = include_deleted_children
        # Specifies whether to count the total number of records that meet the conditions. Standard pagination counts the total by default, while cursor-based pagination does not.
        self.need_total = need_total
        # The sorting rules for standard paging. The Direction parameter can be set to asc or desc. Cursor-based paging is fixed in ascending order by update time and primary key.
        self.order_by_shrink = order_by_shrink
        # The page number for standard pagination. Pages start from 1.
        self.page = page
        # The number of records per page. Default value: 20. Standard pagination supports up to 200 records per page, and cursor-based pagination supports up to 500 records per page.
        self.page_size = page_size
        # The pagination mode. offset queries by page number, and cursor queries by cursor. Default value: offset.
        self.pagination_mode = pagination_mode
        # The list of field names to return. When synchronizing records with versions, we recommend including id, revision, and updated_at.
        self.select_shrink = select_shrink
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

        if self.cursor_shrink is not None:
            result['Cursor'] = self.cursor_shrink

        if self.filters_shrink is not None:
            result['Filters'] = self.filters_shrink

        if self.include_shrink is not None:
            result['Include'] = self.include_shrink

        if self.include_deleted is not None:
            result['IncludeDeleted'] = self.include_deleted

        if self.include_deleted_children is not None:
            result['IncludeDeletedChildren'] = self.include_deleted_children

        if self.need_total is not None:
            result['NeedTotal'] = self.need_total

        if self.order_by_shrink is not None:
            result['OrderBy'] = self.order_by_shrink

        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.pagination_mode is not None:
            result['PaginationMode'] = self.pagination_mode

        if self.select_shrink is not None:
            result['Select'] = self.select_shrink

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('Cursor') is not None:
            self.cursor_shrink = m.get('Cursor')

        if m.get('Filters') is not None:
            self.filters_shrink = m.get('Filters')

        if m.get('Include') is not None:
            self.include_shrink = m.get('Include')

        if m.get('IncludeDeleted') is not None:
            self.include_deleted = m.get('IncludeDeleted')

        if m.get('IncludeDeletedChildren') is not None:
            self.include_deleted_children = m.get('IncludeDeletedChildren')

        if m.get('NeedTotal') is not None:
            self.need_total = m.get('NeedTotal')

        if m.get('OrderBy') is not None:
            self.order_by_shrink = m.get('OrderBy')

        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PaginationMode') is not None:
            self.pagination_mode = m.get('PaginationMode')

        if m.get('Select') is not None:
            self.select_shrink = m.get('Select')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

