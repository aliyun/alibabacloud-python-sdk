# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class ListConsumersResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListConsumersResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The response code.
        self.code = code
        # The response data.
        self.data = data
        # The response message.
        self.message = message
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.ListConsumersResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListConsumersResponseBodyData(DaraModel):
    def __init__(
        self,
        expiration_summary: main_models.ListConsumersResponseBodyDataExpirationSummary = None,
        items: List[main_models.ListConsumersResponseBodyDataItems] = None,
        page_number: int = None,
        page_size: int = None,
        total_size: int = None,
    ):
        # The count of expiration reminders for all consumers under the same account and gateway type. This count is not affected by the name, description, status filters, or pagination. This field is returned only when includeExpirationSummary is set to true.
        self.expiration_summary = expiration_summary
        # The list of consumers.
        self.items = items
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The total number of entries.
        self.total_size = total_size

    def validate(self):
        if self.expiration_summary:
            self.expiration_summary.validate()
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expiration_summary is not None:
            result['expirationSummary'] = self.expiration_summary.to_map()

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_size is not None:
            result['totalSize'] = self.total_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expirationSummary') is not None:
            temp_model = main_models.ListConsumersResponseBodyDataExpirationSummary()
            self.expiration_summary = temp_model.from_map(m.get('expirationSummary'))

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListConsumersResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalSize') is not None:
            self.total_size = m.get('totalSize')

        return self

class ListConsumersResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        consumer_id: str = None,
        create_timestamp: int = None,
        deploy_status: str = None,
        description: str = None,
        enable: bool = None,
        expire_at: int = None,
        expire_status: str = None,
        ext_info: str = None,
        name: str = None,
        update_timestamp: int = None,
    ):
        # The consumer ID.
        self.consumer_id = consumer_id
        # The creation timestamp.
        self.create_timestamp = create_timestamp
        # The publish status of the API in the current environment.
        self.deploy_status = deploy_status
        # The description.
        self.description = description
        # Specifies whether the consumer is enabled.
        self.enable = enable
        # The expiration time of the consumer. The value is a UNIX timestamp in seconds in UTC. A null value indicates that the consumer is permanently valid.
        self.expire_at = expire_at
        # The expiration status. Valid values: Permanent, InEffect, AboutToExpire, and Expired. The status is accurate to the second. A remaining validity period of exactly seven days is considered AboutToExpire, and an expired period is considered Expired.
        self.expire_status = expire_status
        # The saved extended information of the consumer.
        self.ext_info = ext_info
        # The consumer name.
        self.name = name
        # The update timestamp.
        self.update_timestamp = update_timestamp

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_id is not None:
            result['consumerId'] = self.consumer_id

        if self.create_timestamp is not None:
            result['createTimestamp'] = self.create_timestamp

        if self.deploy_status is not None:
            result['deployStatus'] = self.deploy_status

        if self.description is not None:
            result['description'] = self.description

        if self.enable is not None:
            result['enable'] = self.enable

        if self.expire_at is not None:
            result['expireAt'] = self.expire_at

        if self.expire_status is not None:
            result['expireStatus'] = self.expire_status

        if self.ext_info is not None:
            result['extInfo'] = self.ext_info

        if self.name is not None:
            result['name'] = self.name

        if self.update_timestamp is not None:
            result['updateTimestamp'] = self.update_timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumerId') is not None:
            self.consumer_id = m.get('consumerId')

        if m.get('createTimestamp') is not None:
            self.create_timestamp = m.get('createTimestamp')

        if m.get('deployStatus') is not None:
            self.deploy_status = m.get('deployStatus')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('expireAt') is not None:
            self.expire_at = m.get('expireAt')

        if m.get('expireStatus') is not None:
            self.expire_status = m.get('expireStatus')

        if m.get('extInfo') is not None:
            self.ext_info = m.get('extInfo')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('updateTimestamp') is not None:
            self.update_timestamp = m.get('updateTimestamp')

        return self

class ListConsumersResponseBodyDataExpirationSummary(DaraModel):
    def __init__(
        self,
        about_to_expire: int = None,
        expired: int = None,
    ):
        # The number of unexpired consumers with a remaining validity period of no more than seven days, including those that are manually disabled.
        self.about_to_expire = about_to_expire
        # The number of expired consumers, including those that are manually disabled.
        self.expired = expired

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.about_to_expire is not None:
            result['aboutToExpire'] = self.about_to_expire

        if self.expired is not None:
            result['expired'] = self.expired

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aboutToExpire') is not None:
            self.about_to_expire = m.get('aboutToExpire')

        if m.get('expired') is not None:
            self.expired = m.get('expired')

        return self

