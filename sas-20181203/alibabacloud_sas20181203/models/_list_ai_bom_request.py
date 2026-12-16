# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAiBomRequest(DaraModel):
    def __init__(
        self,
        bom_name: str = None,
        bom_type: int = None,
        current_page: int = None,
        lang: str = None,
        max_results: int = None,
        next_token: str = None,
        page_size: int = None,
        risk_status: str = None,
    ):
        # The BOM asset name, which is the asset subtype identifier. Fuzzy match is supported. The translated name is also reverse-looked up as an identifier for matching based on the Lang parameter. Sample values: ecsInstance, serverless, linJun, ecsImage, ecsSnapshot, containerImage, pai, modelArts, tiOne, sageMaker, azureAiService, and azureMachineLearning. For AI services and tools, this parameter specifies the specific service or tool name.
        self.bom_name = bom_name
        # The BOM type. Valid values:
        # - **0**: AI workload.
        # - **1**: AI image artifact.
        # - **2**: AI development and training.
        # - **3**: AI service.
        # - **4**: AI tool and component.
        # If you do not specify this parameter, all types are queried.
        self.bom_type = bom_type
        # The page number of the current page. Default value: 1. This parameter takes effect only when the value is greater than 0.
        self.current_page = current_page
        # Specifies the language type for requests and response messages. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The maximum number of entries per page for token-based pagination. This is a reserved parameter and does not take effect in the current version. Use CurrentPage and PageSize for pagination.
        self.max_results = max_results
        # The token for token-based pagination. This is a reserved parameter and does not take effect in the current version. Use CurrentPage and PageSize for pagination.
        self.next_token = next_token
        # The number of entries to return on each page. Default value: 20. This parameter takes effect only when the value is greater than 0 and does not exceed 100. Otherwise, the default value 20 is used.
        self.page_size = page_size
        # Specifies whether to filter by risk status. Valid values:
        # - **YES**: Returns only records with risks.
        # - **NO**: Returns only records without risks.
        # If you do not specify this parameter, no filtering is applied.
        self.risk_status = risk_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bom_name is not None:
            result['BomName'] = self.bom_name

        if self.bom_type is not None:
            result['BomType'] = self.bom_type

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.risk_status is not None:
            result['RiskStatus'] = self.risk_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BomName') is not None:
            self.bom_name = m.get('BomName')

        if m.get('BomType') is not None:
            self.bom_type = m.get('BomType')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RiskStatus') is not None:
            self.risk_status = m.get('RiskStatus')

        return self

