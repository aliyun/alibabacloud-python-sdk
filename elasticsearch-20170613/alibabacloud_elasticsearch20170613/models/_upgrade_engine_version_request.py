# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_elasticsearch20170613 import models as main_models
from darabonba.model import DaraModel

class UpgradeEngineVersionRequest(DaraModel):
    def __init__(
        self,
        plugins: List[main_models.UpgradeEngineVersionRequestPlugins] = None,
        skip_snapshot_check: bool = None,
        type: str = None,
        version: str = None,
        client_token: str = None,
        dry_run: bool = None,
        update_strategy: str = None,
    ):
        # The list of plug-in configurations to be installed or uninstalled during the version upgrade.
        self.plugins = plugins
        # Specifies whether to skip the snapshot backup check. This parameter takes effect only for the current upgrade.
        self.skip_snapshot_check = skip_snapshot_check
        # The upgrade type. Valid values:
        # 
        # - engineVersion: major engine version upgrade. This is the default value.
        # - aliVersion: kernel version upgrade.
        self.type = type
        # The version after the upgrade. If type is set to engineVersion, the value is the instance version, such as 6.7. If type is set to aliVersion, the value is the kernel version, such as ali1.2.0.
        self.version = version
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must ensure that it is unique among different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # Specifies whether to perform a pre-upgrade check. Valid values:
        # 
        # - true: performs a check.
        # - false: does not perform a check. This is the default value.
        # 
        # >Warning:  A version upgrade check involves the cluster YML file, plug-in configurations, cluster status, indexes, and resources. Perform a pre-upgrade check before the upgrade to avoid upgrade issues.
        self.dry_run = dry_run
        # The update strategy. Valid values:
        # 
        # - blue_green: blue-green deployment.
        # - normal: in-place update.
        # - intelligent: intelligent update.
        self.update_strategy = update_strategy

    def validate(self):
        if self.plugins:
            for v1 in self.plugins:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['plugins'] = []
        if self.plugins is not None:
            for k1 in self.plugins:
                result['plugins'].append(k1.to_map() if k1 else None)

        if self.skip_snapshot_check is not None:
            result['skipSnapshotCheck'] = self.skip_snapshot_check

        if self.type is not None:
            result['type'] = self.type

        if self.version is not None:
            result['version'] = self.version

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.dry_run is not None:
            result['dryRun'] = self.dry_run

        if self.update_strategy is not None:
            result['updateStrategy'] = self.update_strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.plugins = []
        if m.get('plugins') is not None:
            for k1 in m.get('plugins'):
                temp_model = main_models.UpgradeEngineVersionRequestPlugins()
                self.plugins.append(temp_model.from_map(k1))

        if m.get('skipSnapshotCheck') is not None:
            self.skip_snapshot_check = m.get('skipSnapshotCheck')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('dryRun') is not None:
            self.dry_run = m.get('dryRun')

        if m.get('updateStrategy') is not None:
            self.update_strategy = m.get('updateStrategy')

        return self

class UpgradeEngineVersionRequestPlugins(DaraModel):
    def __init__(
        self,
        enable: str = None,
        file_version: str = None,
        name: str = None,
        version: str = None,
    ):
        # Specifies whether to install the plug-in. Valid values:
        # 
        # - true: installs the plug-in.
        # - false: uninstalls the plug-in.
        self.enable = enable
        # The file version of the plug-in. For more information, see the response of ListUserPlugin.
        self.file_version = file_version
        # The name of the plug-in.
        self.name = name
        # The Elasticsearch version corresponding to the plug-in, such as 7.16.2.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable is not None:
            result['enable'] = self.enable

        if self.file_version is not None:
            result['fileVersion'] = self.file_version

        if self.name is not None:
            result['name'] = self.name

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('fileVersion') is not None:
            self.file_version = m.get('fileVersion')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

