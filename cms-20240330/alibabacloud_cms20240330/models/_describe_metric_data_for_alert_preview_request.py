# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeMetricDataForAlertPreviewRequest(DaraModel):
    def __init__(
        self,
        comparator: str = None,
        condition_config: str = None,
        datasource: str = None,
        datasource_config: str = None,
        direction: str = None,
        end_time: int = None,
        forecast_horizon_secs: int = None,
        limit: int = None,
        preview_action: str = None,
        query: str = None,
        query_config: str = None,
        query_index: int = None,
        start_time: int = None,
        threshold: float = None,
        workspace: str = None,
    ):
        # The comparison direction.
        self.comparator = comparator
        # The detection condition configuration (V2, recommended).
        self.condition_config = condition_config
        # The applicable data source types: APM_DS and PROMETHEUS_DS.
        self.datasource = datasource
        # The datasource config (V2, recommended).
        self.datasource_config = datasource_config
        # The threshold direction.
        self.direction = direction
        # The end timestamp of the query.
        self.end_time = end_time
        # The forecast horizon in seconds for the baseline preview.
        self.forecast_horizon_secs = forecast_horizon_secs
        # The maximum number of time series returned during a standard curve preview.
        self.limit = limit
        # The preview action.
        self.preview_action = preview_action
        # The PromQL or custom query statement used to retrieve metric data.
        self.query = query
        # The query configuration (V2, recommended).
        self.query_config = query_config
        # The index of the multi-subquery.
        self.query_index = query_index
        # The start timestamp of the query.
        self.start_time = start_time
        # The playback threshold.
        self.threshold = threshold
        # The workspace.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comparator is not None:
            result['comparator'] = self.comparator

        if self.condition_config is not None:
            result['conditionConfig'] = self.condition_config

        if self.datasource is not None:
            result['datasource'] = self.datasource

        if self.datasource_config is not None:
            result['datasourceConfig'] = self.datasource_config

        if self.direction is not None:
            result['direction'] = self.direction

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.forecast_horizon_secs is not None:
            result['forecastHorizonSecs'] = self.forecast_horizon_secs

        if self.limit is not None:
            result['limit'] = self.limit

        if self.preview_action is not None:
            result['previewAction'] = self.preview_action

        if self.query is not None:
            result['query'] = self.query

        if self.query_config is not None:
            result['queryConfig'] = self.query_config

        if self.query_index is not None:
            result['queryIndex'] = self.query_index

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.threshold is not None:
            result['threshold'] = self.threshold

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('comparator') is not None:
            self.comparator = m.get('comparator')

        if m.get('conditionConfig') is not None:
            self.condition_config = m.get('conditionConfig')

        if m.get('datasource') is not None:
            self.datasource = m.get('datasource')

        if m.get('datasourceConfig') is not None:
            self.datasource_config = m.get('datasourceConfig')

        if m.get('direction') is not None:
            self.direction = m.get('direction')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('forecastHorizonSecs') is not None:
            self.forecast_horizon_secs = m.get('forecastHorizonSecs')

        if m.get('limit') is not None:
            self.limit = m.get('limit')

        if m.get('previewAction') is not None:
            self.preview_action = m.get('previewAction')

        if m.get('query') is not None:
            self.query = m.get('query')

        if m.get('queryConfig') is not None:
            self.query_config = m.get('queryConfig')

        if m.get('queryIndex') is not None:
            self.query_index = m.get('queryIndex')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('threshold') is not None:
            self.threshold = m.get('threshold')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

