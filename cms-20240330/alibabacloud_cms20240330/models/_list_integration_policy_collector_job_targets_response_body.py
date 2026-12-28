# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListIntegrationPolicyCollectorJobTargetsResponseBody(DaraModel):
    def __init__(
        self,
        jobs: List[main_models.ListIntegrationPolicyCollectorJobTargetsResponseBodyJobs] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        targets: List[main_models.ListIntegrationPolicyCollectorJobTargetsResponseBodyTargets] = None,
        total_count: int = None,
    ):
        # The list of collection tasks. This parameter is returned when jobName is not specified.
        self.jobs = jobs
        # The maximum number of entries returned on the current page.
        self.max_results = max_results
        # The pagination token for the next page. To continue the query, pass this value as is to the nextToken request parameter.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The list of collection targets under the specified collection task. This parameter is returned when jobName is specified.
        self.targets = targets
        # The total number of entries returned for the query.
        self.total_count = total_count

    def validate(self):
        if self.jobs:
            for v1 in self.jobs:
                 if v1:
                    v1.validate()
        if self.targets:
            for v1 in self.targets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['jobs'] = []
        if self.jobs is not None:
            for k1 in self.jobs:
                result['jobs'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['targets'] = []
        if self.targets is not None:
            for k1 in self.targets:
                result['targets'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.jobs = []
        if m.get('jobs') is not None:
            for k1 in m.get('jobs'):
                temp_model = main_models.ListIntegrationPolicyCollectorJobTargetsResponseBodyJobs()
                self.jobs.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.targets = []
        if m.get('targets') is not None:
            for k1 in m.get('targets'):
                temp_model = main_models.ListIntegrationPolicyCollectorJobTargetsResponseBodyTargets()
                self.targets.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListIntegrationPolicyCollectorJobTargetsResponseBodyTargets(DaraModel):
    def __init__(
        self,
        discovered_labels: Dict[str, str] = None,
        global_url: str = None,
        health: str = None,
        labels: Dict[str, str] = None,
        last_error: str = None,
        last_scrape: str = None,
        last_scrape_duration: float = None,
        last_scrape_series: int = None,
        scrape_pool: str = None,
        scrape_url: str = None,
        state: str = None,
    ):
        # The service discovery labels.
        self.discovered_labels = discovered_labels
        # The global metrics URL used to access the collection target.
        self.global_url = global_url
        # The health status of the collection target.
        self.health = health
        # The labels of the collection target after relabeling. The key is the label name and the value is the label content.
        self.labels = labels
        # The error message of the last scrape for the target.
        self.last_error = last_error
        # The time of the last scrape for the target.
        self.last_scrape = last_scrape
        # The duration of the last metrics scrape for the target.
        self.last_scrape_duration = last_scrape_duration
        # The number of time series obtained in the last scrape for the target.
        self.last_scrape_series = last_scrape_series
        # The name of the scrape pool to which the collection target belongs.
        self.scrape_pool = scrape_pool
        # The URL used by the collector to read metrics from the target.
        self.scrape_url = scrape_url
        # The category of the collection target. A value of active indicates an active target, and a value of dropped indicates a dropped target.
        self.state = state

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.discovered_labels is not None:
            result['discoveredLabels'] = self.discovered_labels

        if self.global_url is not None:
            result['globalUrl'] = self.global_url

        if self.health is not None:
            result['health'] = self.health

        if self.labels is not None:
            result['labels'] = self.labels

        if self.last_error is not None:
            result['lastError'] = self.last_error

        if self.last_scrape is not None:
            result['lastScrape'] = self.last_scrape

        if self.last_scrape_duration is not None:
            result['lastScrapeDuration'] = self.last_scrape_duration

        if self.last_scrape_series is not None:
            result['lastScrapeSeries'] = self.last_scrape_series

        if self.scrape_pool is not None:
            result['scrapePool'] = self.scrape_pool

        if self.scrape_url is not None:
            result['scrapeUrl'] = self.scrape_url

        if self.state is not None:
            result['state'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('discoveredLabels') is not None:
            self.discovered_labels = m.get('discoveredLabels')

        if m.get('globalUrl') is not None:
            self.global_url = m.get('globalUrl')

        if m.get('health') is not None:
            self.health = m.get('health')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('lastError') is not None:
            self.last_error = m.get('lastError')

        if m.get('lastScrape') is not None:
            self.last_scrape = m.get('lastScrape')

        if m.get('lastScrapeDuration') is not None:
            self.last_scrape_duration = m.get('lastScrapeDuration')

        if m.get('lastScrapeSeries') is not None:
            self.last_scrape_series = m.get('lastScrapeSeries')

        if m.get('scrapePool') is not None:
            self.scrape_pool = m.get('scrapePool')

        if m.get('scrapeUrl') is not None:
            self.scrape_url = m.get('scrapeUrl')

        if m.get('state') is not None:
            self.state = m.get('state')

        return self

class ListIntegrationPolicyCollectorJobTargetsResponseBodyJobs(DaraModel):
    def __init__(
        self,
        active_target_count: int = None,
        down_target_count: int = None,
        dropped_target_count: int = None,
        job_name: str = None,
        last_scrape_duration: float = None,
        last_scrape_series: int = None,
        last_scrape_time: str = None,
        unknown_target_count: int = None,
        up_target_count: int = None,
    ):
        # The number of active targets.
        self.active_target_count = active_target_count
        # The number of down targets.
        self.down_target_count = down_target_count
        # The number of dropped targets.
        self.dropped_target_count = dropped_target_count
        # The job name.
        self.job_name = job_name
        # The duration of the last scrape.
        self.last_scrape_duration = last_scrape_duration
        # The number of time series collected in the last scrape.
        self.last_scrape_series = last_scrape_series
        # The time of the last scrape for the collection task.
        self.last_scrape_time = last_scrape_time
        # The number of targets whose collection state is unknown.
        self.unknown_target_count = unknown_target_count
        # The number of targets whose collection state is up.
        self.up_target_count = up_target_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.active_target_count is not None:
            result['activeTargetCount'] = self.active_target_count

        if self.down_target_count is not None:
            result['downTargetCount'] = self.down_target_count

        if self.dropped_target_count is not None:
            result['droppedTargetCount'] = self.dropped_target_count

        if self.job_name is not None:
            result['jobName'] = self.job_name

        if self.last_scrape_duration is not None:
            result['lastScrapeDuration'] = self.last_scrape_duration

        if self.last_scrape_series is not None:
            result['lastScrapeSeries'] = self.last_scrape_series

        if self.last_scrape_time is not None:
            result['lastScrapeTime'] = self.last_scrape_time

        if self.unknown_target_count is not None:
            result['unknownTargetCount'] = self.unknown_target_count

        if self.up_target_count is not None:
            result['upTargetCount'] = self.up_target_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('activeTargetCount') is not None:
            self.active_target_count = m.get('activeTargetCount')

        if m.get('downTargetCount') is not None:
            self.down_target_count = m.get('downTargetCount')

        if m.get('droppedTargetCount') is not None:
            self.dropped_target_count = m.get('droppedTargetCount')

        if m.get('jobName') is not None:
            self.job_name = m.get('jobName')

        if m.get('lastScrapeDuration') is not None:
            self.last_scrape_duration = m.get('lastScrapeDuration')

        if m.get('lastScrapeSeries') is not None:
            self.last_scrape_series = m.get('lastScrapeSeries')

        if m.get('lastScrapeTime') is not None:
            self.last_scrape_time = m.get('lastScrapeTime')

        if m.get('unknownTargetCount') is not None:
            self.unknown_target_count = m.get('unknownTargetCount')

        if m.get('upTargetCount') is not None:
            self.up_target_count = m.get('upTargetCount')

        return self

