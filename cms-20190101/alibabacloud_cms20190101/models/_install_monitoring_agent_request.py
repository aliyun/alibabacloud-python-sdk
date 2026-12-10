# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class InstallMonitoringAgentRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        force: bool = None,
        install_command: str = None,
        instance_ids: List[str] = None,
        region_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request and prevent duplicate requests. You can use the client to generate the value, but you must make sure that the value is unique among different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # Specifies whether to perform a dry run on the request. A dry run checks whether your permissions are valid, the instance status, and other items. Valid values:
        # 
        # - **false** (default): sends a normal request. After the request passes the dry run, the name and description of the route table are modified.
        # - **true**: sends a dry run request. Only a check is performed, and the name and description of the route table are not modified. The system checks whether required parameters are specified and whether the request format is valid. If the request fails the dry run, an error message is returned. If the request passes the dry run, the `DryRunOperation` error code is returned.
        self.dry_run = dry_run
        # Specifies whether to forcibly install the CloudMonitor agent. Valid values:
        # - true (default): forcibly installs the agent.
        # - false: does not forcibly install the agent.
        self.force = force
        # Installs the CloudMonitor agent on all Alibaba Cloud hosts within the current Alibaba Cloud account. Valid values:
        # 
        # - `onlyInstallNotHasAgent`: installs the latest version of the agent only on Alibaba Cloud hosts on which the CloudMonitor agent is not installed.
        # 
        # - `onlyUpgradeAgent`: upgrades the agent only on Alibaba Cloud hosts on which a non-latest version of the CloudMonitor agent is installed.
        # 
        # - `installAndUpgrade`: installs the latest version of the agent on Alibaba Cloud hosts on which the CloudMonitor agent is not installed, and upgrades the agent on Alibaba Cloud hosts on which a non-latest version of the CloudMonitor agent is installed.
        # 
        # > If you specify this parameter, the `InstanceIds` parameter is ignored.
        self.install_command = install_command
        # The ID of the Alibaba Cloud host.
        # 
        # Valid values of N: 1 to 10.
        # 
        # > You must specify either `InstallCommand` or `InstanceIds`.
        self.instance_ids = instance_ids
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.force is not None:
            result['Force'] = self.force

        if self.install_command is not None:
            result['InstallCommand'] = self.install_command

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('Force') is not None:
            self.force = m.get('Force')

        if m.get('InstallCommand') is not None:
            self.install_command = m.get('InstallCommand')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

