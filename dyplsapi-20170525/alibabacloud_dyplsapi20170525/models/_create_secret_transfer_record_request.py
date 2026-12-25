# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSecretTransferRecordRequest(DaraModel):
    def __init__(
        self,
        last_partner_key: str = None,
        number_list: str = None,
        origin_partner_key: str = None,
    ):
        # The key of the new number pool after migration.
        self.last_partner_key = last_partner_key
        # The numbers to migrate. You can specify a single number or multiple numbers. A maximum of 500 numbers can be migrated at a time. Separate multiple numbers with line breaks.
        self.number_list = number_list
        # The key of the original number pool to be migrated.
        self.origin_partner_key = origin_partner_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.last_partner_key is not None:
            result['LastPartnerKey'] = self.last_partner_key

        if self.number_list is not None:
            result['NumberList'] = self.number_list

        if self.origin_partner_key is not None:
            result['OriginPartnerKey'] = self.origin_partner_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LastPartnerKey') is not None:
            self.last_partner_key = m.get('LastPartnerKey')

        if m.get('NumberList') is not None:
            self.number_list = m.get('NumberList')

        if m.get('OriginPartnerKey') is not None:
            self.origin_partner_key = m.get('OriginPartnerKey')

        return self

