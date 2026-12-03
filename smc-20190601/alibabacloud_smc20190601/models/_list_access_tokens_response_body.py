# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_smc20190601 import models as main_models
from darabonba.model import DaraModel

class ListAccessTokensResponseBody(DaraModel):
    def __init__(
        self,
        access_tokens: main_models.ListAccessTokensResponseBodyAccessTokens = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        self.access_tokens = access_tokens
        # The number of entries per page. Valid values:
        # 
        # - 10
        # - 20
        # - 50
        # 
        # Default value: 20.
        self.page_number = page_number
        # The current page number.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of migration sources.
        self.total_count = total_count

    def validate(self):
        if self.access_tokens:
            self.access_tokens.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_tokens is not None:
            result['AccessTokens'] = self.access_tokens.to_map()

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessTokens') is not None:
            temp_model = main_models.ListAccessTokensResponseBodyAccessTokens()
            self.access_tokens = temp_model.from_map(m.get('AccessTokens'))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListAccessTokensResponseBodyAccessTokens(DaraModel):
    def __init__(
        self,
        access_token: List[main_models.ListAccessTokensResponseBodyAccessTokensAccessToken] = None,
    ):
        self.access_token = access_token

    def validate(self):
        if self.access_token:
            for v1 in self.access_token:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AccessToken'] = []
        if self.access_token is not None:
            for k1 in self.access_token:
                result['AccessToken'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.access_token = []
        if m.get('AccessToken') is not None:
            for k1 in m.get('AccessToken'):
                temp_model = main_models.ListAccessTokensResponseBodyAccessTokensAccessToken()
                self.access_token.append(temp_model.from_map(k1))

        return self

class ListAccessTokensResponseBodyAccessTokensAccessToken(DaraModel):
    def __init__(
        self,
        access_token_id: str = None,
        count: str = None,
        creation_time: str = None,
        description: str = None,
        name: str = None,
        registered_count: str = None,
        status: str = None,
        time_to_live_in_days: str = None,
    ):
        self.access_token_id = access_token_id
        self.count = count
        self.creation_time = creation_time
        self.description = description
        self.name = name
        self.registered_count = registered_count
        self.status = status
        self.time_to_live_in_days = time_to_live_in_days

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_token_id is not None:
            result['AccessTokenId'] = self.access_token_id

        if self.count is not None:
            result['Count'] = self.count

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.registered_count is not None:
            result['RegisteredCount'] = self.registered_count

        if self.status is not None:
            result['Status'] = self.status

        if self.time_to_live_in_days is not None:
            result['TimeToLiveInDays'] = self.time_to_live_in_days

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessTokenId') is not None:
            self.access_token_id = m.get('AccessTokenId')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RegisteredCount') is not None:
            self.registered_count = m.get('RegisteredCount')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TimeToLiveInDays') is not None:
            self.time_to_live_in_days = m.get('TimeToLiveInDays')

        return self

