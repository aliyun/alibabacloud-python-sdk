# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class DescribeNotificationTargetsResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        targets: List[main_models.DescribeNotificationTargetsResponseBodyTargets] = None,
        total_count: int = None,
    ):
        # Id of the request
        self.request_id = request_id
        # The list of notification targets returned in this query. Each target includes an identifier, a display name, and a list of channels.
        self.targets = targets
        # The number of notification targets returned in this request, which is equal to the number of elements in `targets`.
        self.total_count = total_count

    def validate(self):
        if self.targets:
            for v1 in self.targets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['targets'] = []
        if self.targets is not None:
            for k1 in self.targets:
                result['targets'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.targets = []
        if m.get('targets') is not None:
            for k1 in m.get('targets'):
                temp_model = main_models.DescribeNotificationTargetsResponseBodyTargets()
                self.targets.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class DescribeNotificationTargetsResponseBodyTargets(DaraModel):
    def __init__(
        self,
        channels: List[main_models.DescribeNotificationTargetsResponseBodyTargetsChannels] = None,
        identifier: str = None,
        name: str = None,
    ):
        # The list of notification channels returned in this query. If `channelType` is specified, only channels of that type are returned for each target.
        self.channels = channels
        # The identifier of the notification target. You can use this value to specify the receiving target when sending notifications.
        self.identifier = identifier
        # The display name of the notification target.
        self.name = name

    def validate(self):
        if self.channels:
            for v1 in self.channels:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['channels'] = []
        if self.channels is not None:
            for k1 in self.channels:
                result['channels'].append(k1.to_map() if k1 else None)

        if self.identifier is not None:
            result['identifier'] = self.identifier

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.channels = []
        if m.get('channels') is not None:
            for k1 in m.get('channels'):
                temp_model = main_models.DescribeNotificationTargetsResponseBodyTargetsChannels()
                self.channels.append(temp_model.from_map(k1))

        if m.get('identifier') is not None:
            self.identifier = m.get('identifier')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class DescribeNotificationTargetsResponseBodyTargetsChannels(DaraModel):
    def __init__(
        self,
        address: str = None,
        channel_type: str = None,
        verified: bool = None,
    ):
        # The notification address of the channel. Email channels return email addresses, SMS and call channels return phone numbers, and webhook channels return webhook URLs.
        self.address = address
        # The type of the channel. The valid values are the same as the enum values of the `channelType` request parameter.
        self.channel_type = channel_type
        # Indicates whether the channel address is verified. This field is returned only for email, SMS, and call channels. A value of `true` indicates that the address is verified. A value of `false` indicates that the address is not verified.
        self.verified = verified

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['address'] = self.address

        if self.channel_type is not None:
            result['channelType'] = self.channel_type

        if self.verified is not None:
            result['verified'] = self.verified

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('address') is not None:
            self.address = m.get('address')

        if m.get('channelType') is not None:
            self.channel_type = m.get('channelType')

        if m.get('verified') is not None:
            self.verified = m.get('verified')

        return self

