# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddOrUpdateAutoFixConfigRequest(DaraModel):
    def __init__(
        self,
        all_uuid: int = None,
        client_token: str = None,
        config_id: str = None,
        enable: int = None,
        necessity: str = None,
        need_snapshot: int = None,
        period_unit: str = None,
        rules: str = None,
        snapshot_name: str = None,
        snapshot_time: int = None,
        start_time: int = None,
        target_end_time: int = None,
        target_start_time: int = None,
        type: str = None,
    ):
        # Specifies whether the configuration applies to all assets. Valid values:
        # - **0**: No. The configuration applies only to the assets specified by Uuids.
        # - **1**: Yes.
        # 
        # This parameter is required.
        self.all_uuid = all_uuid
        # The idempotency parameter.
        self.client_token = client_token
        # The ID of the automatic fix configuration.
        self.config_id = config_id
        # Specifies whether the automatic fix configuration is enabled. Valid values:
        # - **0**: Disabled.
        # - **1**: Enabled.
        # 
        # This parameter is required.
        self.enable = enable
        # The priority levels of the vulnerabilities to be fixed. Separate multiple levels with commas (,). Valid values:
        # - **asap**: High priority.
        # - **later**: Medium priority.
        # - **nntf**: Low priority.
        self.necessity = necessity
        # Specifies whether to create a snapshot before the fix. Valid values:
        # - **0**: Do not create a snapshot.
        # - **1**: Create a snapshot.
        # 
        # This parameter is required.
        self.need_snapshot = need_snapshot
        # The unit of the fix cycle. Valid values:
        # - **day**: Day.
        # - **week**: Week. Default value: day.
        self.period_unit = period_unit
        # The list of vulnerability rules for automatic fixes. The value is a JSON string. Array elements include type (vulnerability type) and name (vulnerability name).
        self.rules = rules
        # The name of the snapshot to be created when the fix operation is executed.
        self.snapshot_name = snapshot_name
        # The retention period of the snapshot created before the fix. Unit: days.
        self.snapshot_time = snapshot_time
        # The start time of the automatic fix task. The value is a UNIX timestamp in milliseconds.
        self.start_time = start_time
        # The end hour of the daily execution window for the fix task. Valid values: 0 to 24. Default value: 24. Unit: hours.
        self.target_end_time = target_end_time
        # The start hour of the daily execution window for the fix task. Valid values: 0 to 24. Default value: 0.
        self.target_start_time = target_start_time
        # The type of the automatic fix task. Valid values:
        # - **cron**: Periodic task.
        # - **once**: One-time task.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.all_uuid is not None:
            result['AllUuid'] = self.all_uuid

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.config_id is not None:
            result['ConfigId'] = self.config_id

        if self.enable is not None:
            result['Enable'] = self.enable

        if self.necessity is not None:
            result['Necessity'] = self.necessity

        if self.need_snapshot is not None:
            result['NeedSnapshot'] = self.need_snapshot

        if self.period_unit is not None:
            result['PeriodUnit'] = self.period_unit

        if self.rules is not None:
            result['Rules'] = self.rules

        if self.snapshot_name is not None:
            result['SnapshotName'] = self.snapshot_name

        if self.snapshot_time is not None:
            result['SnapshotTime'] = self.snapshot_time

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.target_end_time is not None:
            result['TargetEndTime'] = self.target_end_time

        if self.target_start_time is not None:
            result['TargetStartTime'] = self.target_start_time

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllUuid') is not None:
            self.all_uuid = m.get('AllUuid')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ConfigId') is not None:
            self.config_id = m.get('ConfigId')

        if m.get('Enable') is not None:
            self.enable = m.get('Enable')

        if m.get('Necessity') is not None:
            self.necessity = m.get('Necessity')

        if m.get('NeedSnapshot') is not None:
            self.need_snapshot = m.get('NeedSnapshot')

        if m.get('PeriodUnit') is not None:
            self.period_unit = m.get('PeriodUnit')

        if m.get('Rules') is not None:
            self.rules = m.get('Rules')

        if m.get('SnapshotName') is not None:
            self.snapshot_name = m.get('SnapshotName')

        if m.get('SnapshotTime') is not None:
            self.snapshot_time = m.get('SnapshotTime')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TargetEndTime') is not None:
            self.target_end_time = m.get('TargetEndTime')

        if m.get('TargetStartTime') is not None:
            self.target_start_time = m.get('TargetStartTime')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

