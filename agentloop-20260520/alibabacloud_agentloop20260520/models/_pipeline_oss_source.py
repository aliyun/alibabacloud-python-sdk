# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class PipelineOssSource(DaraModel):
    def __init__(
        self,
        format: str = None,
        format_options: Dict[str, Any] = None,
        region: str = None,
        role_arn: str = None,
        uri: str = None,
    ):
        # The OSS data format. `media` represents audio and video, and `mcap` represents MCAP. Each file generates one record. `lerobot` represents LeRobot. Each episode generates one record. The server identifies v2.1 or v3.0 based on `codebase_version` in `meta/info.json` and supports mixed import of both versions.
        self.format = format
        # Optional. All formats currently use the default import rules. Omit `formatOptions` or pass an empty object `{}`. Passing a non-empty object or other JSON type returns a parameter error. Query pipelines omit empty configurations.
        self.format_options = format_options
        # The region where the OSS bucket resides.
        self.region = region
        # The ARN of the RAM role used to access OSS. The role must belong to the current authenticated account and have the required OSS access permissions for the target data.
        self.role_arn = role_arn
        # The OSS address in the format `oss://<bucket>/<path>`.
        # 
        # - `media` and `mcap` support a single file or a directory ending with `/`. Directories match only files at the current level and do not recursively scan subdirectories. Audio and video addresses must not contain `?` or `#`. File extensions are case-insensitive. MCAP file names must end with lowercase `.mcap`.
        # - `lerobot` supports a single dataset package directory or a parent directory. When a parent directory is specified, only dataset packages in its immediate subdirectories are checked.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.format is not None:
            result['format'] = self.format

        if self.format_options is not None:
            result['formatOptions'] = self.format_options

        if self.region is not None:
            result['region'] = self.region

        if self.role_arn is not None:
            result['roleArn'] = self.role_arn

        if self.uri is not None:
            result['uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('format') is not None:
            self.format = m.get('format')

        if m.get('formatOptions') is not None:
            self.format_options = m.get('formatOptions')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        if m.get('uri') is not None:
            self.uri = m.get('uri')

        return self

