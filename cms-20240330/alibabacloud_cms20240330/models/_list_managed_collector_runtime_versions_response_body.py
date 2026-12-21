# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListManagedCollectorRuntimeVersionsResponseBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListManagedCollectorRuntimeVersionsResponseBodyItems] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The query results on the current page. To query the next page, use the nextToken value returned in the response.
        self.items = items
        # The actual page size used. If this parameter is omitted or set to 0, the default value 20 is used. The maximum value is 100.
        self.max_results = max_results
        # The pagination token for the next page. An empty value indicates that no more pages are available.
        self.next_token = next_token
        # The unique identifier of the request. You can use this ID to locate the request on the server and troubleshoot issues.
        self.request_id = request_id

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
        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListManagedCollectorRuntimeVersionsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListManagedCollectorRuntimeVersionsResponseBodyItems(DaraModel):
    def __init__(
        self,
        collector_version: str = None,
        components: List[str] = None,
        example_yaml: str = None,
        recommended: bool = None,
    ):
        # The open-source version number of the Collector. The available values are returned by the ListManagedCollectorRuntimeVersions operation in the current region. When you switch versions, you must also submit a complete configYaml that matches the target version.
        self.collector_version = collector_version
        # The list of component names supported by the current Collector version.
        self.components = components
        # The initial native YAML example for this version. Before you create an instance, adjust the example based on the actual receiving protocol and data processing requirements, and submit it as configYaml.
        self.example_yaml = example_yaml
        # Specifies whether the Collector version is recommended in the current region. A value of true indicates that the version is recommended. A value of false indicates that the version is available but not recommended.
        self.recommended = recommended

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.collector_version is not None:
            result['collectorVersion'] = self.collector_version

        if self.components is not None:
            result['components'] = self.components

        if self.example_yaml is not None:
            result['exampleYaml'] = self.example_yaml

        if self.recommended is not None:
            result['recommended'] = self.recommended

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('collectorVersion') is not None:
            self.collector_version = m.get('collectorVersion')

        if m.get('components') is not None:
            self.components = m.get('components')

        if m.get('exampleYaml') is not None:
            self.example_yaml = m.get('exampleYaml')

        if m.get('recommended') is not None:
            self.recommended = m.get('recommended')

        return self

