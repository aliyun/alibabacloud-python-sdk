# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAppDatabaseRecordShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        client_token: str = None,
        record_shrink: str = None,
        table: str = None,
    ):
        # The business ID of the target site. Use a site that is managed by the current account and initialized with the standard CMS.
        self.biz_id = biz_id
        # The idempotency token used to identify a specific creation request. Keep the token and request content unchanged when you retry the request.
        self.client_token = client_token
        # The record to be created. The keys are writable column names, and the values must match the data types of the columns. To add a product, you must provide the title and slug.
        self.record_shrink = record_shrink
        # The name of the site content table. Use lowercase table names. The valid values depend on the operation. For example, products represents product data.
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

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.record_shrink is not None:
            result['Record'] = self.record_shrink

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Record') is not None:
            self.record_shrink = m.get('Record')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

