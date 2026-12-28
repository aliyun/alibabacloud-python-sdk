# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIntegrationPolicyCollectorJobTargetsShrinkRequest(DaraModel):
    def __init__(
        self,
        bind_resource_id: str = None,
        collector_name: str = None,
        collector_release_name: str = None,
        integration_policy_id: str = None,
        job_name: str = None,
        job_name_filter: str = None,
        labels_shrink: str = None,
        max_results: str = None,
        next_token: str = None,
        state: str = None,
        target_ip: str = None,
    ):
        # The bound resource ID. This parameter is used when the policy ID is unavailable in container scenarios.
        self.bind_resource_id = bind_resource_id
        # The name of the collector used in scenarios without a release. You can obtain the collectorName from the response of ListIntegrationPolicyCollectors and pass it together with integrationPolicyId.
        self.collector_name = collector_name
        # The release name of the collector.
        self.collector_release_name = collector_release_name
        # The policy ID.
        self.integration_policy_id = integration_policy_id
        # The job name. If this parameter is specified, the target list is queried.
        self.job_name = job_name
        # The keyword used to filter collection tasks by performing a contains match on the task name.
        self.job_name_filter = job_name_filter
        # The service discovery or target labels. This parameter takes effect only when the target list is queried.
        self.labels_shrink = labels_shrink
        # The maximum number of entries to return on a single page.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The target state, such as up, down, or unknown. This parameter takes effect only when the target list is queried.
        self.state = state
        # The target IP address. This parameter takes effect only when the target list is queried.
        self.target_ip = target_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bind_resource_id is not None:
            result['bindResourceId'] = self.bind_resource_id

        if self.collector_name is not None:
            result['collectorName'] = self.collector_name

        if self.collector_release_name is not None:
            result['collectorReleaseName'] = self.collector_release_name

        if self.integration_policy_id is not None:
            result['integrationPolicyId'] = self.integration_policy_id

        if self.job_name is not None:
            result['jobName'] = self.job_name

        if self.job_name_filter is not None:
            result['jobNameFilter'] = self.job_name_filter

        if self.labels_shrink is not None:
            result['labels'] = self.labels_shrink

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.state is not None:
            result['state'] = self.state

        if self.target_ip is not None:
            result['targetIp'] = self.target_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bindResourceId') is not None:
            self.bind_resource_id = m.get('bindResourceId')

        if m.get('collectorName') is not None:
            self.collector_name = m.get('collectorName')

        if m.get('collectorReleaseName') is not None:
            self.collector_release_name = m.get('collectorReleaseName')

        if m.get('integrationPolicyId') is not None:
            self.integration_policy_id = m.get('integrationPolicyId')

        if m.get('jobName') is not None:
            self.job_name = m.get('jobName')

        if m.get('jobNameFilter') is not None:
            self.job_name_filter = m.get('jobNameFilter')

        if m.get('labels') is not None:
            self.labels_shrink = m.get('labels')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('targetIp') is not None:
            self.target_ip = m.get('targetIp')

        return self

