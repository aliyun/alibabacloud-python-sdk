# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WebFetchShrinkRequest(DaraModel):
    def __init__(
        self,
        agent_name: str = None,
        include_screenshot: bool = None,
        output_format: str = None,
        region_id: str = None,
        reserved_shrink: str = None,
        url: str = None,
    ):
        # The name of the agent.
        self.agent_name = agent_name
        # Specifies whether to return a screenshot of the web page. Default value: false. If you set this parameter to true to obtain a web page screenshot, you can read the screenshot by using ScreenshotBase64.
        self.include_screenshot = include_screenshot
        # The output format. Valid values:
        # 
        # - **markdown**: Markdown format
        # 
        # - **html**: HTML format
        # 
        # - **text**: plain text format
        self.output_format = output_format
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # Reserved. You do not need to specify this parameter.
        self.reserved_shrink = reserved_shrink
        # The URL of the target web page to fetch.
        # 
        # This parameter is required.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_name is not None:
            result['AgentName'] = self.agent_name

        if self.include_screenshot is not None:
            result['IncludeScreenshot'] = self.include_screenshot

        if self.output_format is not None:
            result['OutputFormat'] = self.output_format

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.reserved_shrink is not None:
            result['Reserved'] = self.reserved_shrink

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentName') is not None:
            self.agent_name = m.get('AgentName')

        if m.get('IncludeScreenshot') is not None:
            self.include_screenshot = m.get('IncludeScreenshot')

        if m.get('OutputFormat') is not None:
            self.output_format = m.get('OutputFormat')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Reserved') is not None:
            self.reserved_shrink = m.get('Reserved')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

