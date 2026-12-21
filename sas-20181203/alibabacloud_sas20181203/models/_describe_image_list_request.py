# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeImageListRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        page_size: int = None,
        repo_name: str = None,
        risk_status: str = None,
    ):
        # The page number of the page to return. Pages start from 1. Default value: 1.
        self.current_page = current_page
        # The number of entries to return on each page. Default value: 20.
        self.page_size = page_size
        # The name of the image repository. Exact match filtering is applied. If you do not specify this parameter, no filter is applied.
        self.repo_name = repo_name
        # The risk status of the image for exact match filtering. Valid values:
        # - **YES**: The image has risks.
        # - **NO**: The image has no risks.
        self.risk_status = risk_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.repo_name is not None:
            result['RepoName'] = self.repo_name

        if self.risk_status is not None:
            result['RiskStatus'] = self.risk_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RepoName') is not None:
            self.repo_name = m.get('RepoName')

        if m.get('RiskStatus') is not None:
            self.risk_status = m.get('RiskStatus')

        return self

