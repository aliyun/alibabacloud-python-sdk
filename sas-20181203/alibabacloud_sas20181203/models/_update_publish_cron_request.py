# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdatePublishCronRequest(DaraModel):
    def __init__(
        self,
        cron: str = None,
        cron_day: str = None,
        cron_time: int = None,
        cron_type: str = None,
        duration: int = None,
        resource_directory_account_id: int = None,
    ):
        # The cron expression for the upgrade start time.
        # 
        # This parameter is required.
        self.cron = cron
        # The day of the week for the upgrade time. Valid values:
        # - **MON**: Monday.
        # - **TUE**: Tuesday.
        # - **WED**: Wednesday.
        # - **THU**: Thursday.
        # - **FRI**: Friday.
        # - **SAT**: Saturday.
        # - **SUN**: Sunday.
        self.cron_day = cron_day
        # The start timestamp of the release, in milliseconds.
        self.cron_time = cron_time
        # The cycle type for the upgrade start time. Valid values:
        # - **day**: Daily.
        # - **week**: Weekly.
        self.cron_type = cron_type
        # The duration of the upgrade, in hours.
        # 
        # This parameter is required.
        self.duration = duration
        # The ID of the member account in the resource folder. This is an Alibaba Cloud account.
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cron is not None:
            result['Cron'] = self.cron

        if self.cron_day is not None:
            result['CronDay'] = self.cron_day

        if self.cron_time is not None:
            result['CronTime'] = self.cron_time

        if self.cron_type is not None:
            result['CronType'] = self.cron_type

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cron') is not None:
            self.cron = m.get('Cron')

        if m.get('CronDay') is not None:
            self.cron_day = m.get('CronDay')

        if m.get('CronTime') is not None:
            self.cron_time = m.get('CronTime')

        if m.get('CronType') is not None:
            self.cron_type = m.get('CronType')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

