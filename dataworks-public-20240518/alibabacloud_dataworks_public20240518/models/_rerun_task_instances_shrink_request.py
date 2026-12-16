# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RerunTaskInstancesShrinkRequest(DaraModel):
    def __init__(
        self,
        comment: str = None,
        ids_shrink: str = None,
        use_latest_config: bool = None,
    ):
        # The comment.
        self.comment = comment
        # The list of IDs of the task instances to rerun. You can specify up to 100 IDs at a time. You can obtain the IDs from the PagingInfo.TaskInstances[].Id field in the response of the [ListTaskInstances](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListTaskInstances) operation.
        self.ids_shrink = ids_shrink
        # Specifies whether to refresh the task configuration before rerunning the instance. A value of true indicates that the latest configuration of the task is used. Default value: false, which indicates that the current configuration of the instance is used.
        self.use_latest_config = use_latest_config

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['Comment'] = self.comment

        if self.ids_shrink is not None:
            result['Ids'] = self.ids_shrink

        if self.use_latest_config is not None:
            result['UseLatestConfig'] = self.use_latest_config

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('Ids') is not None:
            self.ids_shrink = m.get('Ids')

        if m.get('UseLatestConfig') is not None:
            self.use_latest_config = m.get('UseLatestConfig')

        return self

