# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from darabonba.model import DaraModel

class ListDatasetsRequest(DaraModel):
    def __init__(
        self,
        dataset_name: str = None,
        labels: Dict[str, List[str]] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # Filters datasets by a substring of the dataset name. If omitted, no name filtering is applied. Wildcards are treated as literal characters.
        self.dataset_name = dataset_name
        # Filters datasets by labels.
        self.labels = labels
        # The maximum number of entries to return per page. Valid values: 1 to 100. Default value: 100.
        self.max_results = max_results
        # The pagination token. You do not need to specify this parameter in the first request. For subsequent requests, pass the nextToken returned in the previous response.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset_name is not None:
            result['datasetName'] = self.dataset_name

        if self.labels is not None:
            result['labels'] = self.labels

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('datasetName') is not None:
            self.dataset_name = m.get('datasetName')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

