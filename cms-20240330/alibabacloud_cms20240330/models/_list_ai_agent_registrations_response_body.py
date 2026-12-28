# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListAiAgentRegistrationsResponseBody(DaraModel):
    def __init__(
        self,
        agent_list: List[main_models.ListAiAgentRegistrationsResponseBodyAgentList] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of enabled AI agent registration records returned on the current page.
        self.agent_list = agent_list
        # The actual maximum number of records returned per page used by the server.
        self.max_results = max_results
        # The pagination token used to query the next page. If a non-empty value is returned, pass it as is to the `nextToken` parameter in the next request. An empty string indicates that no more pages are available.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id
        # The total number of registration records that meet the query conditions, returned in the first query. Subsequent pages return `-1`. You can use the total count returned on the first page.
        self.total_count = total_count

    def validate(self):
        if self.agent_list:
            for v1 in self.agent_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['agentList'] = []
        if self.agent_list is not None:
            for k1 in self.agent_list:
                result['agentList'].append(k1.to_map() if k1 else None)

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
        self.agent_list = []
        if m.get('agentList') is not None:
            for k1 in m.get('agentList'):
                temp_model = main_models.ListAiAgentRegistrationsResponseBodyAgentList()
                self.agent_list.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListAiAgentRegistrationsResponseBodyAgentList(DaraModel):
    def __init__(
        self,
        description: str = None,
        description_en: str = None,
        name: str = None,
        name_en: str = None,
        rate_limit_per_min: int = None,
        source: str = None,
        status: str = None,
        uuid: str = None,
    ):
        # The main feature description of the AI agent.
        self.description = description
        # The English feature description of the AI agent.
        self.description_en = description_en
        # The primary display name of the AI agent.
        self.name = name
        # The English display name of the AI agent.
        self.name_en = name_en
        # The maximum rate for delivering events to the AI agent, in events per minute.
        self.rate_limit_per_min = rate_limit_per_min
        # The source of the AI agent registration record. `SYSTEM` indicates a system-level registration.
        self.source = source
        # The registration status of the AI agent. `ACTIVE` indicates that the AI agent is enabled.
        self.status = status
        # The unique identifier of the AI agent.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.description_en is not None:
            result['descriptionEn'] = self.description_en

        if self.name is not None:
            result['name'] = self.name

        if self.name_en is not None:
            result['nameEn'] = self.name_en

        if self.rate_limit_per_min is not None:
            result['rateLimitPerMin'] = self.rate_limit_per_min

        if self.source is not None:
            result['source'] = self.source

        if self.status is not None:
            result['status'] = self.status

        if self.uuid is not None:
            result['uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('descriptionEn') is not None:
            self.description_en = m.get('descriptionEn')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nameEn') is not None:
            self.name_en = m.get('nameEn')

        if m.get('rateLimitPerMin') is not None:
            self.rate_limit_per_min = m.get('rateLimitPerMin')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')

        return self

