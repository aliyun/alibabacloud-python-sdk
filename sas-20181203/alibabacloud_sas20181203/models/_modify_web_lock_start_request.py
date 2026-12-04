# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyWebLockStartRequest(DaraModel):
    def __init__(
        self,
        defence_mode: str = None,
        dir: str = None,
        exclusive_dir: str = None,
        exclusive_file: str = None,
        exclusive_file_type: str = None,
        inclusive_file_type: str = None,
        local_backup_dir: str = None,
        mode: str = None,
        uuid: str = None,
    ):
        # The protection mode. Valid values:
        # 
        # - **block**: block
        # - **audit**: alerting
        # 
        # This parameter is required.
        self.defence_mode = defence_mode
        # Specifies the protected directory. Separate multiple directories with commas (,).
        # 
        # When the server stores the directory, a slash (/) is automatically appended to the end of the directory path. Use a path format with a trailing slash to avoid matching inconsistencies.
        # 
        # This parameter is required.
        self.dir = dir
        # Specifies the directory addresses for which web tamper-proofing protection is not required, which are excluded directories.
        # > If the protection mode **Mode** is set to **blacklist**, you must configure this parameter.
        self.exclusive_dir = exclusive_dir
        # Specifies the files for which web tamper-proofing protection is not required, which are excluded files.
        # > If the protection mode **Mode** is set to **blacklist**, you must configure this parameter.
        self.exclusive_file = exclusive_file
        # Specifies the file types for which web tamper-proofing protection is not required, which are excluded file types. Separate multiple file types with semicolons. Valid values:
        # - php
        # - jsp
        # - asp
        # - aspx
        # - js
        # - cgi
        # - html
        # - htm
        # - xml
        # - shtml
        # - shtm
        # - jpg
        # - gif
        # - png
        # 
        # > If the protection mode **Mode** is set to **blacklist**, you must configure this parameter.
        self.exclusive_file_type = exclusive_file_type
        # Specifies the file types that require web tamper-proofing protection. Separate multiple file types with semicolons. Valid values:
        # - php
        # - jsp
        # - asp
        # - aspx
        # - js
        # - cgi
        # - html
        # - htm
        # - xml
        # - shtml
        # - shtm
        # - jpg
        # - gif
        # - png
        # 
        # > If the protection mode **Mode** is set to **whitelist**, you must configure this parameter.
        self.inclusive_file_type = inclusive_file_type
        # Configures the local backup path to securely back up the protected directory.  
        # The format of the protected directory address may differ between Linux and Windows servers. Make sure that you enter the correct format. You can refer to the following directory formats:
        #  - Linux server: /usr/local/aegis/bak
        #  - Windows server: C:\Program Files (x86)\Alibaba\Aegis\bak
        # 
        # This parameter is required.
        self.local_backup_dir = local_backup_dir
        # Specifies the protection type. Valid values:
        # - **whitelist**: whitelist mode. Protects the added protected directories and file types.
        # - **blacklist**: blacklist mode. Protects all non-excluded subdirectories, file types, and specified files under the added protected directory.
        # 
        # This parameter is required.
        self.mode = mode
        # Specifies the UUID of the server to be protected.
        # 
        # This parameter is required.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.defence_mode is not None:
            result['DefenceMode'] = self.defence_mode

        if self.dir is not None:
            result['Dir'] = self.dir

        if self.exclusive_dir is not None:
            result['ExclusiveDir'] = self.exclusive_dir

        if self.exclusive_file is not None:
            result['ExclusiveFile'] = self.exclusive_file

        if self.exclusive_file_type is not None:
            result['ExclusiveFileType'] = self.exclusive_file_type

        if self.inclusive_file_type is not None:
            result['InclusiveFileType'] = self.inclusive_file_type

        if self.local_backup_dir is not None:
            result['LocalBackupDir'] = self.local_backup_dir

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefenceMode') is not None:
            self.defence_mode = m.get('DefenceMode')

        if m.get('Dir') is not None:
            self.dir = m.get('Dir')

        if m.get('ExclusiveDir') is not None:
            self.exclusive_dir = m.get('ExclusiveDir')

        if m.get('ExclusiveFile') is not None:
            self.exclusive_file = m.get('ExclusiveFile')

        if m.get('ExclusiveFileType') is not None:
            self.exclusive_file_type = m.get('ExclusiveFileType')

        if m.get('InclusiveFileType') is not None:
            self.inclusive_file_type = m.get('InclusiveFileType')

        if m.get('LocalBackupDir') is not None:
            self.local_backup_dir = m.get('LocalBackupDir')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

