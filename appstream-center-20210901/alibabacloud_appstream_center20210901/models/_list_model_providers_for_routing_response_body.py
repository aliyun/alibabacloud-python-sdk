# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_appstream_center20210901 import models as main_models
from darabonba.model import DaraModel

class ListModelProvidersForRoutingResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListModelProvidersForRoutingResponseBodyData = None,
        request_id: str = None,
    ):
        # The candidate results of the current query.
        self.data = data
        # The request ID, which uniquely identifies the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ListModelProvidersForRoutingResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListModelProvidersForRoutingResponseBodyData(DaraModel):
    def __init__(
        self,
        provider_list: List[main_models.ListModelProvidersForRoutingResponseBodyDataProviderList] = None,
    ):
        # The additional third-party providers available for the current scenario.
        self.provider_list = provider_list

    def validate(self):
        if self.provider_list:
            for v1 in self.provider_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ProviderList'] = []
        if self.provider_list is not None:
            for k1 in self.provider_list:
                result['ProviderList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.provider_list = []
        if m.get('ProviderList') is not None:
            for k1 in m.get('ProviderList'):
                temp_model = main_models.ListModelProvidersForRoutingResponseBodyDataProviderList()
                self.provider_list.append(temp_model.from_map(k1))

        return self

class ListModelProvidersForRoutingResponseBodyDataProviderList(DaraModel):
    def __init__(
        self,
        name: str = None,
        provider_name: str = None,
        provider_type: str = None,
    ):
        # The display name of the provider.
        self.name = name
        # The provider code used to query candidate models.
        self.provider_name = provider_name
        # The type of the provider.
        self.provider_type = provider_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.provider_name is not None:
            result['ProviderName'] = self.provider_name

        if self.provider_type is not None:
            result['ProviderType'] = self.provider_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProviderName') is not None:
            self.provider_name = m.get('ProviderName')

        if m.get('ProviderType') is not None:
            self.provider_type = m.get('ProviderType')

        return self

