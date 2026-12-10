# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDataSetRecordRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        data_set_id: str = None,
        data_set_record_values: str = None,
        lang: str = None,
    ):
        # The optional request token. The operation checks for duplicate records based on the primary key of the dataset.
        self.client_token = client_token
        # The ID of the dataset to which the record is written.
        # 
        # This parameter is required.
        self.data_set_id = data_set_id
        # The JSON object string, which must contain the primary key field of the dataset and its value.
        # 
        # This parameter is required.
        self.data_set_record_values = data_set_record_values
        # The language type. Valid values: zh (Chinese) and en (English).
        self.lang = lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.data_set_id is not None:
            result['DataSetId'] = self.data_set_id

        if self.data_set_record_values is not None:
            result['DataSetRecordValues'] = self.data_set_record_values

        if self.lang is not None:
            result['Lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DataSetId') is not None:
            self.data_set_id = m.get('DataSetId')

        if m.get('DataSetRecordValues') is not None:
            self.data_set_record_values = m.get('DataSetRecordValues')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        return self

