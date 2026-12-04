# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class ListDatasetsResponseBody(DaraModel):
    def __init__(
        self,
        datasets: List[main_models.ListDatasetsResponseBodyDatasets] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total: int = None,
    ):
        # The list of datasets on the current page.
        self.datasets = datasets
        # The maximum number of entries to return for this request.
        self.max_results = max_results
        # The token for the next page of query results. If the total number of returned entries exceeds the maxResults limit, the data is truncated. You can use nextToken to query the next page of data.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The total number of records.
        self.total = total

    def validate(self):
        if self.datasets:
            for v1 in self.datasets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['datasets'] = []
        if self.datasets is not None:
            for k1 in self.datasets:
                result['datasets'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.datasets = []
        if m.get('datasets') is not None:
            for k1 in m.get('datasets'):
                temp_model = main_models.ListDatasetsResponseBodyDatasets()
                self.datasets.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListDatasetsResponseBodyDatasets(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        create_time: str = None,
        dataset_name: str = None,
        description: str = None,
        is_favorite: bool = None,
        labels: Dict[str, List[str]] = None,
        region_id: str = None,
        ttl_days: int = None,
        update_time: str = None,
    ):
        # The name of the AgentSpace.
        self.agent_space = agent_space
        # The time when the resource was created, in RFC 3339 format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.create_time = create_time
        # The name of the dataset.
        self.dataset_name = dataset_name
        # The description of the dataset.
        self.description = description
        # Indicates whether the dataset is favorited.
        self.is_favorite = is_favorite
        # The labels of the dataset.
        self.labels = labels
        # The region ID.
        self.region_id = region_id
        # The data retention period in days.
        self.ttl_days = ttl_days
        # The time when the resource was last updated, in RFC 3339 format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space is not None:
            result['agentSpace'] = self.agent_space

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.dataset_name is not None:
            result['datasetName'] = self.dataset_name

        if self.description is not None:
            result['description'] = self.description

        if self.is_favorite is not None:
            result['isFavorite'] = self.is_favorite

        if self.labels is not None:
            result['labels'] = self.labels

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.ttl_days is not None:
            result['ttlDays'] = self.ttl_days

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('datasetName') is not None:
            self.dataset_name = m.get('datasetName')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('isFavorite') is not None:
            self.is_favorite = m.get('isFavorite')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('ttlDays') is not None:
            self.ttl_days = m.get('ttlDays')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

