# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CancelImageTestRequest(DaraModel):
    def __init__(
        self,
        id: str = None,
        process_id: str = None,
    ):
        # The ID of the image for which you want to cancel the test.
        # 
        # - If you omit `ProcessId`, the current test of the image is canceled. You can call the [ListImages](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListImages) operation to find the target image and confirm that `PagingInfo.ImageList[].PublishStage` is `Testing`.
        # - If you specify `ProcessId`, the specified test execution is canceled. Use the `Data.ProcessId` value returned when you call the [RunImageTest](https://api.aliyun.com/document/dataworks-public/2024-05-18/RunImageTest) operation for the same image.
        # 
        # This parameter is required.
        self.id = id
        # The ID of the image test execution to cancel.
        self.process_id = process_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.process_id is not None:
            result['ProcessId'] = self.process_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ProcessId') is not None:
            self.process_id = m.get('ProcessId')

        return self

