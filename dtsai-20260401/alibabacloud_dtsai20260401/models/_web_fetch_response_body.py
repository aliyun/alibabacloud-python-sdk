# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WebFetchResponseBody(DaraModel):
    def __init__(
        self,
        content: str = None,
        content_format: str = None,
        error_code: str = None,
        error_message: str = None,
        http_status_code: int = None,
        image_base_64: str = None,
        image_content_type: str = None,
        request_id: str = None,
        screenshot_base_64: str = None,
        screenshot_content_type: str = None,
        success: bool = None,
        title: str = None,
        url: str = None,
        url_type: str = None,
    ):
        # The content of the web page.
        self.content = content
        # The actual output format. Valid values:
        # 
        # - **markdown**: Markdown format
        # 
        # - **html**: HTML format
        # 
        # - **text**: plain text format
        self.content_format = content_format
        # The error code.
        self.error_code = error_code
        # The error message.
        self.error_message = error_message
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The Base64-encoded string of the original image. This parameter is returned when the input URL points to an image.
        self.image_base_64 = image_base_64
        # The media type of the original image, such as image/png or image/jpeg.
        self.image_content_type = image_content_type
        # The request ID.
        self.request_id = request_id
        # The Base64-encoded string of the web page screenshot.
        self.screenshot_base_64 = screenshot_base_64
        # The media type of the web page screenshot, such as image/jpeg.
        self.screenshot_content_type = screenshot_content_type
        # Indicates whether the request is successful.
        self.success = success
        # The title of the web page.
        self.title = title
        # The URL of the web page.
        self.url = url
        # The URL classification result. Valid values:
        # - **static_html**: static HTML page
        # - **dynamic_js**: SPA page that requires JavaScript rendering
        # - **audio**: audio file
        # - **video**: video file
        # - **document**: document file, such as PDF, Word, PPT, or Excel
        # - **unknown**: unrecognized
        self.url_type = url_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.content_format is not None:
            result['ContentFormat'] = self.content_format

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.image_base_64 is not None:
            result['ImageBase64'] = self.image_base_64

        if self.image_content_type is not None:
            result['ImageContentType'] = self.image_content_type

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.screenshot_base_64 is not None:
            result['ScreenshotBase64'] = self.screenshot_base_64

        if self.screenshot_content_type is not None:
            result['ScreenshotContentType'] = self.screenshot_content_type

        if self.success is not None:
            result['Success'] = self.success

        if self.title is not None:
            result['Title'] = self.title

        if self.url is not None:
            result['Url'] = self.url

        if self.url_type is not None:
            result['UrlType'] = self.url_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('ContentFormat') is not None:
            self.content_format = m.get('ContentFormat')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('ImageBase64') is not None:
            self.image_base_64 = m.get('ImageBase64')

        if m.get('ImageContentType') is not None:
            self.image_content_type = m.get('ImageContentType')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ScreenshotBase64') is not None:
            self.screenshot_base_64 = m.get('ScreenshotBase64')

        if m.get('ScreenshotContentType') is not None:
            self.screenshot_content_type = m.get('ScreenshotContentType')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        if m.get('UrlType') is not None:
            self.url_type = m.get('UrlType')

        return self

