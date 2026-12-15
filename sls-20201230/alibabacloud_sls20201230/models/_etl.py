# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class ETL(DaraModel):
    def __init__(
        self,
        configuration: main_models.ETLConfiguration = None,
        create_time: int = None,
        description: str = None,
        display_name: str = None,
        last_modified_time: int = None,
        name: str = None,
        schedule_id: str = None,
        status: str = None,
    ):
        # The data transformation configuration.
        # 
        # This parameter is required.
        self.configuration = configuration
        # The time when the data transformation job was created.
        self.create_time = create_time
        # job description
        self.description = description
        # job displayName
        # 
        # This parameter is required.
        self.display_name = display_name
        # The time when the data transformation job was last modified.
        self.last_modified_time = last_modified_time
        # job name
        # 
        # This parameter is required.
        self.name = name
        # The schedule ID.
        self.schedule_id = schedule_id
        # The status of the data transformation job. Valid values:
        # 1. RUNNING: Running.
        # 2. STOPPING: Stopping.
        # 3. STOPPED: Stopped.
        # 4. SUCCEEDED: Succeeded.
        # 5. FAILED: Failed.
        # 6. STARTING: Starting.
        # 7. RESTARTING: Restarting.
        self.status = status

    def validate(self):
        if self.configuration:
            self.configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.configuration is not None:
            result['configuration'] = self.configuration.to_map()

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.last_modified_time is not None:
            result['lastModifiedTime'] = self.last_modified_time

        if self.name is not None:
            result['name'] = self.name

        if self.schedule_id is not None:
            result['scheduleId'] = self.schedule_id

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('configuration') is not None:
            temp_model = main_models.ETLConfiguration()
            self.configuration = temp_model.from_map(m.get('configuration'))

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('lastModifiedTime') is not None:
            self.last_modified_time = m.get('lastModifiedTime')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('scheduleId') is not None:
            self.schedule_id = m.get('scheduleId')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

