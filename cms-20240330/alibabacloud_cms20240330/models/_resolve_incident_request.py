# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ResolveIncidentRequest(DaraModel):
    def __init__(
        self,
        operator_contact_id: str = None,
        operator_name: str = None,
        root_cause_category: str = None,
        solution: str = None,
        workspace: str = None,
    ):
        # The contact ID of the operator.
        self.operator_contact_id = operator_contact_id
        # The name of the operator.
        self.operator_name = operator_name
        # The root cause category.
        self.root_cause_category = root_cause_category
        # The description of the Solutions.
        self.solution = solution
        # The name of the workspace.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.operator_contact_id is not None:
            result['operatorContactId'] = self.operator_contact_id

        if self.operator_name is not None:
            result['operatorName'] = self.operator_name

        if self.root_cause_category is not None:
            result['rootCauseCategory'] = self.root_cause_category

        if self.solution is not None:
            result['solution'] = self.solution

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('operatorContactId') is not None:
            self.operator_contact_id = m.get('operatorContactId')

        if m.get('operatorName') is not None:
            self.operator_name = m.get('operatorName')

        if m.get('rootCauseCategory') is not None:
            self.root_cause_category = m.get('rootCauseCategory')

        if m.get('solution') is not None:
            self.solution = m.get('solution')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

