# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListMissionsRequest(DaraModel):
    def __init__(
        self,
        digital_employee_name: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # Filters the results by the exact name of the associated digital employee.
        self.digital_employee_name = digital_employee_name
        # The maximum number of records to return per page. Valid values: 1 to 100. Default value: 20.
        self.max_results = max_results
        # The pagination cursor token. Pass the nextToken returned from the previous query to retrieve the next page of results.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.digital_employee_name is not None:
            result['digitalEmployeeName'] = self.digital_employee_name

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('digitalEmployeeName') is not None:
            self.digital_employee_name = m.get('digitalEmployeeName')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

