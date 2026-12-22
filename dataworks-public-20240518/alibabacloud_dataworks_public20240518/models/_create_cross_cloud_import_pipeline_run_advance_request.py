# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import BinaryIO

from darabonba.model import DaraModel

class CreateCrossCloudImportPipelineRunAdvanceRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        package_source_object: BinaryIO = None,
        project_id: int = None,
    ):
        # The release notes.
        self.description = description
        # The name of the release package.
        # 
        # This parameter is required.
        self.name = name
        # The HTTP or HTTPS OSS download URL of the release package that can be read by the destination workspace. The URL can contain up to 4,096 characters, including signature parameters. You can also pass a local release package file stream by using the file upload method of the SDK.
        # 
        # This parameter is required.
        self.package_source_object = package_source_object
        # The ID of the destination workspace.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.package_source_object is not None:
            result['PackageSource'] = self.package_source_object

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PackageSource') is not None:
            self.package_source_object = m.get('PackageSource')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

