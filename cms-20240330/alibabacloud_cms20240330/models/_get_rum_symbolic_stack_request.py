# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetRumSymbolicStackRequest(DaraModel):
    def __init__(
        self,
        file_info: str = None,
        images: str = None,
        pid: str = None,
        service_id: str = None,
        stack: str = None,
        stack_type: str = None,
        thread_id: str = None,
        workspace: str = None,
    ):
        # The matching information of the symbol file, which varies based on stackType. For js, jvm, and android-native, it is a JSON string (js and jvm must contain both version and fileName, and optionally uuid or debugId; android-native supports a single module, a modules array, and il2cppMapping). For cocoa, it is a non-JSON format (module:objectKey;...) for historical compatibility only, and it is recommended to pass this information through images in the new version. If matching information is missing, the symbol is not found, or parsing fails for js, an empty result is returned. If fileInfo is missing or the symbol is not found for jvm, an empty result is returned, and it falls back to the original stack trace only when downstream symbolication fails.
        self.file_info = file_info
        # The binary image information associated with Native or Cocoa crashes. The format varies based on stackType (only electron-native uses a JSON array). For cocoa, it is a line-by-line string (each line is module:arch;uuid;loadAddress). For electron-native, it is a JSON array string (elements contain name, debug_id/debugId, or code_id/codeId, and optionally load_address/loadAddress and arch). For windows-native, it is a semicolon-separated string of debugId and debugFile (the .pdb file name). For macos-native, it is a semicolon-separated string of uuid and name. If matching information is missing, the symbol file is not found, or symbolication fails, Native and Cocoa types fall back to returning the original stack trace lines. The following example applies only to scenarios where stackType is electron-native and cannot be directly combined with stackType=jvm in a request.
        self.images = images
        # The application PID. **[Deprecated]** The server automatically resolves this value based on the workspace and serviceId.
        self.pid = pid
        # The service ID of the RUM application. This parameter is required and cannot be an empty string. It must be used together with workspace to locate the application.
        # 
        # This parameter is required.
        self.service_id = service_id
        # The content of the original exception stack trace to be symbolicated. This parameter is required and cannot be an empty string. If stackType is set to js, the format is "line,column,rows". For other types, pass the original stack trace text of the corresponding platform.
        # 
        # This parameter is required.
        self.stack = stack
        # The type of the stack trace. This parameter is required and cannot be an empty string. Valid values: js, jvm, android-native, cocoa, electron-native, windows-native, and macos-native.
        # 
        # This parameter is required.
        self.stack_type = stack_type
        # The ID of the exception thread.
        self.thread_id = thread_id
        # The name of the workspace to which the RUM application belongs. This parameter is required and cannot be an empty string. It must be used together with serviceId to locate the application.
        # 
        # This parameter is required.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_info is not None:
            result['fileInfo'] = self.file_info

        if self.images is not None:
            result['images'] = self.images

        if self.pid is not None:
            result['pid'] = self.pid

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        if self.stack is not None:
            result['stack'] = self.stack

        if self.stack_type is not None:
            result['stackType'] = self.stack_type

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileInfo') is not None:
            self.file_info = m.get('fileInfo')

        if m.get('images') is not None:
            self.images = m.get('images')

        if m.get('pid') is not None:
            self.pid = m.get('pid')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        if m.get('stack') is not None:
            self.stack = m.get('stack')

        if m.get('stackType') is not None:
            self.stack_type = m.get('stackType')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

