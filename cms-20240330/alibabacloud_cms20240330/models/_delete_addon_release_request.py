# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteAddonReleaseRequest(DaraModel):
    def __init__(
        self,
        addon_name: str = None,
        dry_run: bool = None,
        force: bool = None,
        release_name: str = None,
    ):
        # The Addon name. When AddonName is specified, the ReleaseName parameter is ignored, and all AddonReleases belonging to the same Addon are uninstalled in bulk.
        self.addon_name = addon_name
        # Specifies whether to perform only pre-checks. Default value: false. If set to true, parameter, permission, and resource read checks are performed, but the Release or associated resources are not deleted, no data is written to the business database, and no uninstallation task is delivered. Deletion is not executed even if force is set to true. If this parameter is not specified or is set to false, the normal process is executed.
        self.dry_run = dry_run
        # Specifies whether to force delete the addon release. Default value: false.
        self.force = force
        # The name of the AddonRelease.
        self.release_name = release_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.addon_name is not None:
            result['addonName'] = self.addon_name

        if self.dry_run is not None:
            result['dryRun'] = self.dry_run

        if self.force is not None:
            result['force'] = self.force

        if self.release_name is not None:
            result['releaseName'] = self.release_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('addonName') is not None:
            self.addon_name = m.get('addonName')

        if m.get('dryRun') is not None:
            self.dry_run = m.get('dryRun')

        if m.get('force') is not None:
            self.force = m.get('force')

        if m.get('releaseName') is not None:
            self.release_name = m.get('releaseName')

        return self

