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
        # The business ID of the target site. Use a site that the current account has permission to manage and that has standard CMS initialized.
        self.biz_id = biz_id
        # The idempotency token used to identify the same creation request. Keep the token and request content unchanged when you retry the request.
        self.client_token = client_token
        # The record in JSON format. The fields must be included in the write whitelist.
        self.record_shrink = record_shrink
        # The name of the site content table. Use lowercase table names. The available options depend on the operation. For example, products refers to the products table.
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

