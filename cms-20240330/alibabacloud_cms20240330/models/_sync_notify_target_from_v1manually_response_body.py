# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class SyncNotifyTargetFromV1ManuallyResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.SyncNotifyTargetFromV1ManuallyResponseBodyData = None,
        request_id: str = None,
    ):
        # The synchronization results of notification recipients, including the merge results and conflict records for contacts, contact groups, custom webhooks, notification robots, and duty schedules.
        self.data = data
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.SyncNotifyTargetFromV1ManuallyResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class SyncNotifyTargetFromV1ManuallyResponseBodyData(DaraModel):
    def __init__(
        self,
        conflict_contact_groups: Dict[str, List[main_models.MergeContactGroup]] = None,
        conflict_contacts: Dict[str, List[main_models.MergeContact]] = None,
        conflict_duties: Dict[str, List[main_models.MergeOncallSchedule]] = None,
        conflict_robots: Dict[str, List[main_models.MergeRobot]] = None,
        conflict_webhooks: Dict[str, List[main_models.MergeWebhook]] = None,
        merged_contact_groups: List[main_models.MergeContactGroup] = None,
        merged_contacts: List[main_models.MergeContact] = None,
        merged_duties: List[main_models.MergeOncallSchedule] = None,
        merged_robots: List[main_models.MergeRobot] = None,
        merged_webhooks: List[main_models.MergeWebhook] = None,
    ):
        # The contact group conflicts detected during this synchronization. The key is the contact group identifier `identifier`, and the value is the list of conflict records for the identifier.
        self.conflict_contact_groups = conflict_contact_groups
        # The contact conflicts detected during this synchronization. The key is the contact identifier `identifier`, and the value is the list of conflict records for the identifier.
        self.conflict_contacts = conflict_contacts
        # The identifier conflicts of duty schedules. The key is the duty schedule identifier `identifier`, and the value is the list of source schedules that share the same identifier with existing schedules in CloudMonitor 2.0.
        self.conflict_duties = conflict_duties
        # The notification robot conflicts detected during this synchronization. The key is the configuration identifier `identifier`, and the value is the list of conflict-related records for the identifier.
        self.conflict_robots = conflict_robots
        # The custom webhook conflicts detected during this synchronization. The key is the configuration identifier `identifier`, and the value is the list of conflict-related records for the identifier.
        self.conflict_webhooks = conflict_webhooks
        # The list of contact groups merged into CloudMonitor 2.0 during this synchronization.
        self.merged_contact_groups = merged_contact_groups
        # The list of contacts merged into CloudMonitor 2.0 during this synchronization.
        self.merged_contacts = merged_contacts
        # The list of duty schedules generated for CloudMonitor 2.0 during this synchronization.
        self.merged_duties = merged_duties
        # The list of notification robots merged into CloudMonitor 2.0 during this synchronization.
        self.merged_robots = merged_robots
        # The list of custom webhooks merged into CloudMonitor 2.0 during this synchronization.
        self.merged_webhooks = merged_webhooks

    def validate(self):
        if self.conflict_contact_groups:
            for v1 in self.conflict_contact_groups.values():
                for v2 in v1:
                     if v2:
                        v2.validate()
        if self.conflict_contacts:
            for v1 in self.conflict_contacts.values():
                for v2 in v1:
                     if v2:
                        v2.validate()
        if self.conflict_duties:
            for v1 in self.conflict_duties.values():
                for v2 in v1:
                     if v2:
                        v2.validate()
        if self.conflict_robots:
            for v1 in self.conflict_robots.values():
                for v2 in v1:
                     if v2:
                        v2.validate()
        if self.conflict_webhooks:
            for v1 in self.conflict_webhooks.values():
                for v2 in v1:
                     if v2:
                        v2.validate()
        if self.merged_contact_groups:
            for v1 in self.merged_contact_groups:
                 if v1:
                    v1.validate()
        if self.merged_contacts:
            for v1 in self.merged_contacts:
                 if v1:
                    v1.validate()
        if self.merged_duties:
            for v1 in self.merged_duties:
                 if v1:
                    v1.validate()
        if self.merged_robots:
            for v1 in self.merged_robots:
                 if v1:
                    v1.validate()
        if self.merged_webhooks:
            for v1 in self.merged_webhooks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['conflictContactGroups'] = {}
        if self.conflict_contact_groups is not None:
            for k1, v1 in self.conflict_contact_groups.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['conflictContactGroups'][k1] = l1

        result['conflictContacts'] = {}
        if self.conflict_contacts is not None:
            for k1, v1 in self.conflict_contacts.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['conflictContacts'][k1] = l1

        result['conflictDuties'] = {}
        if self.conflict_duties is not None:
            for k1, v1 in self.conflict_duties.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['conflictDuties'][k1] = l1

        result['conflictRobots'] = {}
        if self.conflict_robots is not None:
            for k1, v1 in self.conflict_robots.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['conflictRobots'][k1] = l1

        result['conflictWebhooks'] = {}
        if self.conflict_webhooks is not None:
            for k1, v1 in self.conflict_webhooks.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['conflictWebhooks'][k1] = l1

        result['mergedContactGroups'] = []
        if self.merged_contact_groups is not None:
            for k1 in self.merged_contact_groups:
                result['mergedContactGroups'].append(k1.to_map() if k1 else None)

        result['mergedContacts'] = []
        if self.merged_contacts is not None:
            for k1 in self.merged_contacts:
                result['mergedContacts'].append(k1.to_map() if k1 else None)

        result['mergedDuties'] = []
        if self.merged_duties is not None:
            for k1 in self.merged_duties:
                result['mergedDuties'].append(k1.to_map() if k1 else None)

        result['mergedRobots'] = []
        if self.merged_robots is not None:
            for k1 in self.merged_robots:
                result['mergedRobots'].append(k1.to_map() if k1 else None)

        result['mergedWebhooks'] = []
        if self.merged_webhooks is not None:
            for k1 in self.merged_webhooks:
                result['mergedWebhooks'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.conflict_contact_groups = {}
        if m.get('conflictContactGroups') is not None:
            for k1, v1 in m.get('conflictContactGroups').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.MergeContactGroup()
                    l1.append(temp_model.from_map(k2))
                self.conflict_contact_groups[k1] = l1

        self.conflict_contacts = {}
        if m.get('conflictContacts') is not None:
            for k1, v1 in m.get('conflictContacts').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.MergeContact()
                    l1.append(temp_model.from_map(k2))
                self.conflict_contacts[k1] = l1

        self.conflict_duties = {}
        if m.get('conflictDuties') is not None:
            for k1, v1 in m.get('conflictDuties').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.MergeOncallSchedule()
                    l1.append(temp_model.from_map(k2))
                self.conflict_duties[k1] = l1

        self.conflict_robots = {}
        if m.get('conflictRobots') is not None:
            for k1, v1 in m.get('conflictRobots').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.MergeRobot()
                    l1.append(temp_model.from_map(k2))
                self.conflict_robots[k1] = l1

        self.conflict_webhooks = {}
        if m.get('conflictWebhooks') is not None:
            for k1, v1 in m.get('conflictWebhooks').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.MergeWebhook()
                    l1.append(temp_model.from_map(k2))
                self.conflict_webhooks[k1] = l1

        self.merged_contact_groups = []
        if m.get('mergedContactGroups') is not None:
            for k1 in m.get('mergedContactGroups'):
                temp_model = main_models.MergeContactGroup()
                self.merged_contact_groups.append(temp_model.from_map(k1))

        self.merged_contacts = []
        if m.get('mergedContacts') is not None:
            for k1 in m.get('mergedContacts'):
                temp_model = main_models.MergeContact()
                self.merged_contacts.append(temp_model.from_map(k1))

        self.merged_duties = []
        if m.get('mergedDuties') is not None:
            for k1 in m.get('mergedDuties'):
                temp_model = main_models.MergeOncallSchedule()
                self.merged_duties.append(temp_model.from_map(k1))

        self.merged_robots = []
        if m.get('mergedRobots') is not None:
            for k1 in m.get('mergedRobots'):
                temp_model = main_models.MergeRobot()
                self.merged_robots.append(temp_model.from_map(k1))

        self.merged_webhooks = []
        if m.get('mergedWebhooks') is not None:
            for k1 in m.get('mergedWebhooks'):
                temp_model = main_models.MergeWebhook()
                self.merged_webhooks.append(temp_model.from_map(k1))

        return self

