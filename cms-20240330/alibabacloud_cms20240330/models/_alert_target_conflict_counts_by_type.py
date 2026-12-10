# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AlertTargetConflictCountsByType(DaraModel):
    def __init__(
        self,
        alert_robot: int = None,
        contact: int = None,
        contact_group: int = None,
        webhook: int = None,
    ):
        # The number of conflicting objects of the ALERT_ROBOT type.
        self.alert_robot = alert_robot
        # The number of conflicting objects of the CONTACT type.
        self.contact = contact
        # The number of conflicting objects of the CONTACT_GROUP type.
        self.contact_group = contact_group
        # The number of conflicting objects of the WEBHOOK type.
        self.webhook = webhook

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_robot is not None:
            result['alertRobot'] = self.alert_robot

        if self.contact is not None:
            result['contact'] = self.contact

        if self.contact_group is not None:
            result['contactGroup'] = self.contact_group

        if self.webhook is not None:
            result['webhook'] = self.webhook

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRobot') is not None:
            self.alert_robot = m.get('alertRobot')

        if m.get('contact') is not None:
            self.contact = m.get('contact')

        if m.get('contactGroup') is not None:
            self.contact_group = m.get('contactGroup')

        if m.get('webhook') is not None:
            self.webhook = m.get('webhook')

        return self

