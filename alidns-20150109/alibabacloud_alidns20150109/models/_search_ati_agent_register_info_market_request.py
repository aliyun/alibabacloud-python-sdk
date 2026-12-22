# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SearchAtiAgentRegisterInfoMarketRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        protocol: str = None,
        status: str = None,
        trust_level: str = None,
    ):
        # Ensures the idempotence of the request. You can generate a value for this parameter on your client to ensure that the value is unique across different requests. The ClientToken parameter supports only ASCII characters and cannot exceed 64 characters in length. If you do not specify this parameter, the system automatically uses the RequestId of the API request as the ClientToken. The RequestId of each API request may be different.
        self.client_token = client_token
        # The keyword used for search. The keyword matches the agent name, domain name, and description.
        self.keyword = keyword
        # The number of entries to return per query.
        self.max_results = max_results
        # The token used to start the next query.
        self.next_token = next_token
        # The page number. Pages start from page **1**. Default value: **1**.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The paging Settings for the number of entries to return on each page in a paged query. Maximum value: 100. Default value: 20.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The communication protocol standard followed by the agent endpoint, which determines how callers invoke and interact with the agent. Protocols and descriptions: MCP: Model Context Protocol, an agent tool calling protocol introduced by Anthropic. A2A: Agent-to-Agent Protocol, a cross-agent communication protocol introduced by Google. OpenAPI: standard RESTful API specification (Swagger/OpenAPI). Purpose: this protocol identity tells other agents or clients how to communicate with the agent. For example, the MCP protocol uses the MCP SDK, A2A uses the A2A SDK, and OpenAPI uses standard HTTP requests.
        self.protocol = protocol
        # The agent status used to query agents.
        self.status = status
        # The trust level used to query agents.
        self.trust_level = trust_level

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.status is not None:
            result['Status'] = self.status

        if self.trust_level is not None:
            result['TrustLevel'] = self.trust_level

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TrustLevel') is not None:
            self.trust_level = m.get('TrustLevel')

        return self

