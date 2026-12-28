# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListEndpointConnectorsResponseBody(DaraModel):
    def __init__(
        self,
        endpoint_connectors: List[main_models.ListEndpointConnectorsResponseBodyEndpointConnectors] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of endpoint connectors returned in the current query.
        self.endpoint_connectors = endpoint_connectors
        # The maximum number of items returned per page during paging in the current paged query.
        self.max_results = max_results
        # The pagination token used to retrieve the next page of results. The value is a string. To retrieve the next page, pass the nextToken returned in the current response to the next request.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id
        # The total number of endpoint connectors that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.endpoint_connectors:
            for v1 in self.endpoint_connectors:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['endpointConnectors'] = []
        if self.endpoint_connectors is not None:
            for k1 in self.endpoint_connectors:
                result['endpointConnectors'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.endpoint_connectors = []
        if m.get('endpointConnectors') is not None:
            for k1 in m.get('endpointConnectors'):
                temp_model = main_models.ListEndpointConnectorsResponseBodyEndpointConnectors()
                self.endpoint_connectors.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListEndpointConnectorsResponseBodyEndpointConnectors(DaraModel):
    def __init__(
        self,
        alias: str = None,
        connector_id: str = None,
        created_at: int = None,
        description: str = None,
        endpoint: str = None,
        name: str = None,
        properties: Dict[str, str] = None,
        type: str = None,
        updated_at: int = None,
        workspace: str = None,
    ):
        # The display alias of the endpoint connector.
        self.alias = alias
        # The ID of the endpoint connector.
        self.connector_id = connector_id
        # The time when the endpoint connector was created.
        self.created_at = created_at
        # The configuration description of the endpoint connector.
        self.description = description
        # The service endpoint URL configured for the endpoint connector.
        self.endpoint = endpoint
        # The configuration name of the endpoint connector. The name is unique within the same workspace and connector type.
        self.name = name
        # The extended configuration specific to the connector type. Each key represents a configuration item, and the value is a string. The actual properties depend on the connector configuration. The example shows the key-value structure of custom properties.
        self.properties = properties
        # The connector type. Valid values: `model_service` (model service) and `agent_app` (agent application).
        self.type = type
        # The time when the endpoint connector was updated.
        self.updated_at = updated_at
        # The name of the workspace to which the endpoint connector belongs.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['alias'] = self.alias

        if self.connector_id is not None:
            result['connectorId'] = self.connector_id

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.description is not None:
            result['description'] = self.description

        if self.endpoint is not None:
            result['endpoint'] = self.endpoint

        if self.name is not None:
            result['name'] = self.name

        if self.properties is not None:
            result['properties'] = self.properties

        if self.type is not None:
            result['type'] = self.type

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alias') is not None:
            self.alias = m.get('alias')

        if m.get('connectorId') is not None:
            self.connector_id = m.get('connectorId')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('properties') is not None:
            self.properties = m.get('properties')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

