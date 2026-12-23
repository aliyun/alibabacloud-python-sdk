# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class ListAvailableBusinessActionsResponseBody(DaraModel):
    def __init__(
        self,
        blocked: bool = None,
        code: str = None,
        diagnostics: List[main_models.ListAvailableBusinessActionsResponseBodyDiagnostics] = None,
        items: List[main_models.ListAvailableBusinessActionsResponseBodyItems] = None,
        message: str = None,
        page: int = None,
        page_size: int = None,
        request_id: str = None,
        total: int = None,
    ):
        # Indicates whether the directory query is blocked. For related causes, see diagnostics.
        self.blocked = blocked
        # The response status code of the request.
        self.code = code
        # The list of diagnostic information for the directory query.
        self.diagnostics = diagnostics
        # The list of available business actions on the current page.
        self.items = items
        # The response message of the request.
        self.message = message
        # The page number of the returned results.
        self.page = page
        # The number of items per page for the returned results.
        self.page_size = page_size
        # The unique identifier of the request, which is used to locate the request.
        self.request_id = request_id
        # The total number of business actions that meet the query conditions.
        self.total = total

    def validate(self):
        if self.diagnostics:
            for v1 in self.diagnostics:
                 if v1:
                    v1.validate()
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.blocked is not None:
            result['blocked'] = self.blocked

        if self.code is not None:
            result['code'] = self.code

        result['diagnostics'] = []
        if self.diagnostics is not None:
            for k1 in self.diagnostics:
                result['diagnostics'].append(k1.to_map() if k1 else None)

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
        if m.get('blocked') is not None:
            self.blocked = m.get('blocked')

        if m.get('code') is not None:
            self.code = m.get('code')

        self.diagnostics = []
        if m.get('diagnostics') is not None:
            for k1 in m.get('diagnostics'):
                temp_model = main_models.ListAvailableBusinessActionsResponseBodyDiagnostics()
                self.diagnostics.append(temp_model.from_map(k1))

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListAvailableBusinessActionsResponseBodyItems()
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

class ListAvailableBusinessActionsResponseBodyItems(DaraModel):
    def __init__(
        self,
        action_id: str = None,
        description: str = None,
        matched: bool = None,
        name: str = None,
        operation_kinds: List[str] = None,
        published_version: int = None,
        rank: int = None,
        target_refs: List[main_models.ListAvailableBusinessActionsResponseBodyItemsTargetRefs] = None,
    ):
        # The business action ID. After the action is selected, it is sent along with the published version and name in the chat message.
        self.action_id = action_id
        # The feature description of the business action.
        self.description = description
        # Indicates whether the business action matches the specified digital employees. Matched items are displayed first.
        self.matched = matched
        # The name of the business action. After the action is selected, it is sent along with the action ID and published version in the chat message.
        self.name = name
        # The list of operation types included in the business action.
        self.operation_kinds = operation_kinds
        # The published version of the business action. After the action is selected, it is sent along with the action ID and name in the chat message.
        self.published_version = published_version
        # The matching rank value of the business action.
        self.rank = rank
        # The list of target object type references for the business action.
        self.target_refs = target_refs

    def validate(self):
        if self.target_refs:
            for v1 in self.target_refs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_id is not None:
            result['actionId'] = self.action_id

        if self.description is not None:
            result['description'] = self.description

        if self.matched is not None:
            result['matched'] = self.matched

        if self.name is not None:
            result['name'] = self.name

        if self.operation_kinds is not None:
            result['operationKinds'] = self.operation_kinds

        if self.published_version is not None:
            result['publishedVersion'] = self.published_version

        if self.rank is not None:
            result['rank'] = self.rank

        result['targetRefs'] = []
        if self.target_refs is not None:
            for k1 in self.target_refs:
                result['targetRefs'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actionId') is not None:
            self.action_id = m.get('actionId')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('matched') is not None:
            self.matched = m.get('matched')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('operationKinds') is not None:
            self.operation_kinds = m.get('operationKinds')

        if m.get('publishedVersion') is not None:
            self.published_version = m.get('publishedVersion')

        if m.get('rank') is not None:
            self.rank = m.get('rank')

        self.target_refs = []
        if m.get('targetRefs') is not None:
            for k1 in m.get('targetRefs'):
                temp_model = main_models.ListAvailableBusinessActionsResponseBodyItemsTargetRefs()
                self.target_refs.append(temp_model.from_map(k1))

        return self

class ListAvailableBusinessActionsResponseBodyItemsTargetRefs(DaraModel):
    def __init__(
        self,
        graph_name: str = None,
        object_type_name: str = None,
    ):
        # The name of the object graph to which the target object type belongs.
        self.graph_name = graph_name
        # The name of the target object type.
        self.object_type_name = object_type_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.object_type_name is not None:
            result['objectTypeName'] = self.object_type_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('objectTypeName') is not None:
            self.object_type_name = m.get('objectTypeName')

        return self

class ListAvailableBusinessActionsResponseBodyDiagnostics(DaraModel):
    def __init__(
        self,
        hint: str = None,
        reason_code: str = None,
    ):
        # The handling hint corresponding to the diagnostic reason.
        self.hint = hint
        # The diagnostic reason code.
        self.reason_code = reason_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.hint is not None:
            result['hint'] = self.hint

        if self.reason_code is not None:
            result['reasonCode'] = self.reason_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hint') is not None:
            self.hint = m.get('hint')

        if m.get('reasonCode') is not None:
            self.reason_code = m.get('reasonCode')

        return self

