# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bailian20231229 import models as main_models
from darabonba.model import DaraModel

class ListConnector2InstanceResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListConnector2InstanceResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        status: str = None,
        success: bool = None,
    ):
        # The response status code.
        self.code = code
        # The returned data.
        self.data = data
        # The message about the request result.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # The status code returned by the API operation.
        self.status = status
        # Indicates whether the request is successful.
        self.success = success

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

        if self.status is not None:
            result['status'] = self.status

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.ListConnector2InstanceResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class ListConnector2InstanceResponseBodyData(DaraModel):
    def __init__(
        self,
        has_next: bool = None,
        instance_list: List[main_models.ListConnector2InstanceResponseBodyDataInstanceList] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # Indicates whether a next page is available.
        self.has_next = has_next
        # The list of instances.
        self.instance_list = instance_list
        # The maximum number of entries to return.
        self.max_results = max_results
        # The token used for token-based pagination. Pass this token in a subsequent request to retrieve the next page.
        self.next_token = next_token

    def validate(self):
        if self.instance_list:
            for v1 in self.instance_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.has_next is not None:
            result['hasNext'] = self.has_next

        result['instanceList'] = []
        if self.instance_list is not None:
            for k1 in self.instance_list:
                result['instanceList'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hasNext') is not None:
            self.has_next = m.get('hasNext')

        self.instance_list = []
        if m.get('instanceList') is not None:
            for k1 in m.get('instanceList'):
                temp_model = main_models.ListConnector2InstanceResponseBodyDataInstanceList()
                self.instance_list.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

class ListConnector2InstanceResponseBodyDataInstanceList(DaraModel):
    def __init__(
        self,
        description: str = None,
        instance_id: str = None,
        instance_name: str = None,
        toolkit_code: str = None,
        toolkit_description: str = None,
        toolkit_name: str = None,
    ):
        # The description of the connector connection instance.
        self.description = description
        # The instance ID.
        self.instance_id = instance_id
        # The name of the connection instance.
        self.instance_name = instance_name
        # app code
        self.toolkit_code = toolkit_code
        # The description of the application.
        self.toolkit_description = toolkit_description
        # The name of the application.
        self.toolkit_name = toolkit_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.instance_name is not None:
            result['instanceName'] = self.instance_name

        if self.toolkit_code is not None:
            result['toolkitCode'] = self.toolkit_code

        if self.toolkit_description is not None:
            result['toolkitDescription'] = self.toolkit_description

        if self.toolkit_name is not None:
            result['toolkitName'] = self.toolkit_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')

        if m.get('toolkitCode') is not None:
            self.toolkit_code = m.get('toolkitCode')

        if m.get('toolkitDescription') is not None:
            self.toolkit_description = m.get('toolkitDescription')

        if m.get('toolkitName') is not None:
            self.toolkit_name = m.get('toolkitName')

        return self

