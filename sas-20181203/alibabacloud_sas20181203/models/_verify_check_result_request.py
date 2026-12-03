# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class VerifyCheckResultRequest(DaraModel):
    def __init__(
        self,
        check_ids: List[int] = None,
        force: bool = None,
        instance_ids: List[str] = None,
        resource_directory_account_id: int = None,
        task_source: str = None,
    ):
        # The list of check item IDs.
        self.check_ids = check_ids
        # Specifies whether to forcibly execute the specified check item. Default value: false.
        # 
        # - true: Forcibly executes the specified check item. Forcible execution means that the check item is initiated directly without being subject to frequency or quantity limits, which may result in repeated executions of the same check within a short period of time.
        # - false (default): Does not forcibly execute the specified check item. This ensures that the same check item is executed only once within a short period of time.
        self.force = force
        # The list of instance IDs for the assets of the check items.
        self.instance_ids = instance_ids
        self.resource_directory_account_id = resource_directory_account_id
        # The source of the task. Valid values:
        # 
        # - **YAO_CHI**: ApsaraDB console.
        self.task_source = task_source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_ids is not None:
            result['CheckIds'] = self.check_ids

        if self.force is not None:
            result['Force'] = self.force

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.task_source is not None:
            result['TaskSource'] = self.task_source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckIds') is not None:
            self.check_ids = m.get('CheckIds')

        if m.get('Force') is not None:
            self.force = m.get('Force')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('TaskSource') is not None:
            self.task_source = m.get('TaskSource')

        return self

