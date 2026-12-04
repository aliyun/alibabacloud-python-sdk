# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListLivyServerRequest(DaraModel):
    def __init__(
        self,
        image_type: str = None,
        livy_config: str = None,
        project_name: str = None,
        quota_nick_name: str = None,
        status: str = None,
    ):
        # The image type used to filter Livy servers. Valid values: 7u and 8u.
        self.image_type = image_type
        # The configuration used to filter Livy servers. Pass a JSON object string where both keys and values are strings. The system performs an exact match based on the complete configuration. The order of keys does not affect the result.
        self.livy_config = livy_config
        # The name of the MaxCompute project used to filter Livy servers. The system performs an exact match based on the project name.
        self.project_name = project_name
        # The name of the MaxCompute compute quota used to filter Livy servers. The system performs an exact match based on the quota name.
        self.quota_nick_name = quota_nick_name
        # The status used to filter Livy servers. Valid values: Waiting, Starting, Running, Restarting, Terminating, Terminated, and Failed. If you do not specify this parameter, the results are not filtered by status.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image_type is not None:
            result['imageType'] = self.image_type

        if self.livy_config is not None:
            result['livyConfig'] = self.livy_config

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.quota_nick_name is not None:
            result['quotaNickName'] = self.quota_nick_name

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('imageType') is not None:
            self.image_type = m.get('imageType')

        if m.get('livyConfig') is not None:
            self.livy_config = m.get('livyConfig')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('quotaNickName') is not None:
            self.quota_nick_name = m.get('quotaNickName')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

