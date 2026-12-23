# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class ListAgentConnectionsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        items: List[main_models.ListAgentConnectionsResponseBodyItems] = None,
        message: str = None,
        page: int = None,
        page_size: int = None,
        request_id: str = None,
        total: int = None,
    ):
        # The business status code. A value of 200 indicates success. A backend error code (ERR.* or InvalidParameter.*) indicates failure.
        self.code = code
        # The list of application connections on the current page.
        self.items = items
        # The error message. This field is empty if the request is successful.
        self.message = message
        # The current page number.
        self.page = page
        # The number of entries per page.
        self.page_size = page_size
        # The request tracking ID.
        self.request_id = request_id
        # The total number of visible connections that meet the filter conditions.
        self.total = total

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.page is not None:
            result['page'] = self.page

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListAgentConnectionsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('page') is not None:
            self.page = m.get('page')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListAgentConnectionsResponseBodyItems(DaraModel):
    def __init__(
        self,
        available: bool = None,
        connection_code: str = None,
        connection_id: str = None,
        description: str = None,
        name: str = None,
        status: str = None,
        unavailable_reason: str = None,
    ):
        # Indicates whether the current user can select this connection.
        self.available = available
        # The connection code of the application snippet.
        self.connection_code = connection_code
        # The environment identifier of the connection. If this field has a value, pass it along with the connection code.
        self.connection_id = connection_id
        # The description of the application connection.
        self.description = description
        # The display name of the application connection.
        self.name = name
        # The connection status of the current user. Valid values: ACTIVE: connected. INACTIVE: pending configuration.
        self.status = status
        # The reason why the connection is unavailable and the suggested solution.
        self.unavailable_reason = unavailable_reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.available is not None:
            result['available'] = self.available

        if self.connection_code is not None:
            result['connectionCode'] = self.connection_code

        if self.connection_id is not None:
            result['connectionId'] = self.connection_id

        if self.description is not None:
            result['description'] = self.description

        if self.name is not None:
            result['name'] = self.name

        if self.status is not None:
            result['status'] = self.status

        if self.unavailable_reason is not None:
            result['unavailableReason'] = self.unavailable_reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('available') is not None:
            self.available = m.get('available')

        if m.get('connectionCode') is not None:
            self.connection_code = m.get('connectionCode')

        if m.get('connectionId') is not None:
            self.connection_id = m.get('connectionId')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('unavailableReason') is not None:
            self.unavailable_reason = m.get('unavailableReason')

        return self

