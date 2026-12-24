# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_imm20200930 import models as main_models
from darabonba.model import DaraModel

class TargetImage(DaraModel):
    def __init__(
        self,
        animations: List[main_models.TargetImageAnimations] = None,
        snapshots: List[main_models.TargetImageSnapshots] = None,
        sprites: List[main_models.TargetImageSprites] = None,
    ):
        # The list of animated image processing configurations.
        self.animations = animations
        # The list of snapshot processing configurations.
        self.snapshots = snapshots
        # The sprite processing list.
        self.sprites = sprites

    def validate(self):
        if self.animations:
            for v1 in self.animations:
                 if v1:
                    v1.validate()
        if self.snapshots:
            for v1 in self.snapshots:
                 if v1:
                    v1.validate()
        if self.sprites:
            for v1 in self.sprites:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Animations'] = []
        if self.animations is not None:
            for k1 in self.animations:
                result['Animations'].append(k1.to_map() if k1 else None)

        result['Snapshots'] = []
        if self.snapshots is not None:
            for k1 in self.snapshots:
                result['Snapshots'].append(k1.to_map() if k1 else None)

        result['Sprites'] = []
        if self.sprites is not None:
            for k1 in self.sprites:
                result['Sprites'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.animations = []
        if m.get('Animations') is not None:
            for k1 in m.get('Animations'):
                temp_model = main_models.TargetImageAnimations()
                self.animations.append(temp_model.from_map(k1))

        self.snapshots = []
        if m.get('Snapshots') is not None:
            for k1 in m.get('Snapshots'):
                temp_model = main_models.TargetImageSnapshots()
                self.snapshots.append(temp_model.from_map(k1))

        self.sprites = []
        if m.get('Sprites') is not None:
            for k1 in m.get('Sprites'):
                temp_model = main_models.TargetImageSprites()
                self.sprites.append(temp_model.from_map(k1))

        return self

class TargetImageSprites(DaraModel):
    def __init__(
        self,
        format: str = None,
        interval: float = None,
        margin: int = None,
        mode: str = None,
        number: int = None,
        pad: int = None,
        scale_height: float = None,
        scale_type: str = None,
        scale_width: float = None,
        start_time: float = None,
        threshold: int = None,
        tile_height: int = None,
        tile_width: int = None,
        uri: str = None,
    ):
        # The format of the sprite. Valid values:
        # 
        # - jpg
        # 
        # - png
        # 
        # This parameter is required.
        self.format = format
        # The time interval for extracting video snapshots, in seconds.
        self.interval = interval
        # The margin between the sub-images and the edge of the sprite. Default value: 2.
        self.margin = margin
        # The snapshot extraction mode for sprite sub-images. Valid values:
        # - interval (default): the fixed time interval mode. The snapshot interval is determined by the Interval parameter.
        # - keyframe: the keyframe mode. Only IDR frames in the source video are extracted. In this mode, the Interval parameter is invalid.
        # - average: the average mode. Snapshots are extracted at uniform time intervals based on the Number parameter. In this mode, the Interval parameter is invalid.
        # - dhash: the dhash mode. Based on the Number parameter, this mode extracts the top N frames whose content changes exceed the Threshold parameter on the basis of fixed time interval snapshot extraction.
        #    > If the Number parameter is set to 0, all frames whose content changes exceed the Threshold parameter are extracted.
        self.mode = mode
        # The number of sub-images. Default value: 0, which indicates that snapshots are extracted until the end of the video.
        self.number = number
        # The spacing between sub-images. Default value: 2.
        self.pad = pad
        # The height of a single image. Default value: 1. The meaning varies based on whether the value is an integer or a decimal:
        # 
        # - Integer: the pixel value, in pixels (px). Valid values: (1,4096).
        # 
        # - Decimal: the ratio relative to the height of the output video resolution. Valid values: (0,1].
        self.scale_height = scale_height
        # The scaling mode. Valid values:
        # 
        # - stretch (default): stretches the image to fill the area.
        # 
        # - crop: scales and crops the image.
        # 
        # - fill: scales the image and retains black borders.
        # 
        # - fit: scales the image without retaining black borders.
        self.scale_type = scale_type
        # The width of a single image. Default value: 1. The meaning varies based on whether the value is an integer or a decimal:
        # 
        # - Integer: the pixel value, in pixels (px). Valid values: (1,4096).
        # 
        # - Decimal: the ratio relative to the width of the output video resolution. Valid values: (0,1].
        self.scale_width = scale_width
        # The start time for extracting video snapshots, in seconds. Default value: 0, which indicates that the extraction starts from the beginning of the video.
        self.start_time = start_time
        # The snapshot extraction threshold. A larger value results in fewer extracted snapshots. Valid values: 0 to 100. Default value: 0.
        # > - This parameter is valid only when the dhash snapshot extraction mode is used.
        # > - The dhash mode is sensitive to the threshold. Set this parameter to 25 or less and adjust it based on the specific scenario.
        self.threshold = threshold
        # The number of images contained in each column. Default value: 6.
        self.tile_height = tile_height
        # The number of images contained in each row. Default value: 6.
        self.tile_width = tile_width
        # The OSS URL where the sprite is saved.
        # 
        # The URL format is oss://bucket/object, where bucket is the name of the OSS bucket that resides in the same region as the current project, and object is the full path of the file including the file name extension.
        # 
        # This parameter is required.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.format is not None:
            result['Format'] = self.format

        if self.interval is not None:
            result['Interval'] = self.interval

        if self.margin is not None:
            result['Margin'] = self.margin

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.number is not None:
            result['Number'] = self.number

        if self.pad is not None:
            result['Pad'] = self.pad

        if self.scale_height is not None:
            result['ScaleHeight'] = self.scale_height

        if self.scale_type is not None:
            result['ScaleType'] = self.scale_type

        if self.scale_width is not None:
            result['ScaleWidth'] = self.scale_width

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.threshold is not None:
            result['Threshold'] = self.threshold

        if self.tile_height is not None:
            result['TileHeight'] = self.tile_height

        if self.tile_width is not None:
            result['TileWidth'] = self.tile_width

        if self.uri is not None:
            result['URI'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Format') is not None:
            self.format = m.get('Format')

        if m.get('Interval') is not None:
            self.interval = m.get('Interval')

        if m.get('Margin') is not None:
            self.margin = m.get('Margin')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Number') is not None:
            self.number = m.get('Number')

        if m.get('Pad') is not None:
            self.pad = m.get('Pad')

        if m.get('ScaleHeight') is not None:
            self.scale_height = m.get('ScaleHeight')

        if m.get('ScaleType') is not None:
            self.scale_type = m.get('ScaleType')

        if m.get('ScaleWidth') is not None:
            self.scale_width = m.get('ScaleWidth')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Threshold') is not None:
            self.threshold = m.get('Threshold')

        if m.get('TileHeight') is not None:
            self.tile_height = m.get('TileHeight')

        if m.get('TileWidth') is not None:
            self.tile_width = m.get('TileWidth')

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        return self

class TargetImageSnapshots(DaraModel):
    def __init__(
        self,
        format: str = None,
        height: float = None,
        interval: float = None,
        mode: str = None,
        number: int = None,
        scale_type: str = None,
        start_time: float = None,
        threshold: int = None,
        uri: str = None,
        width: float = None,
    ):
        # The format of the snapshots. Valid values:
        # 
        # - jpg
        # 
        # - png
        # 
        # This parameter is required.
        self.format = format
        # The height of the image. By default, the height of the source video is retained. The meaning varies based on whether the value is an integer or a decimal:
        # 
        # - Integer: the pixel value, in pixels (px). Valid values: [1,4096].
        # 
        # - Decimal: the ratio relative to the height of the output image resolution. Valid values: (0,1).
        self.height = height
        # The time interval for extracting video snapshots, in seconds.
        self.interval = interval
        # The snapshot extraction mode for sprite sub-images. Valid values:
        # - interval (default): the fixed time interval mode. The snapshot interval is determined by the Interval parameter.
        # - keyframe: the keyframe mode. Only IDR frames in the source video are extracted. In this mode, the Interval parameter is invalid.
        # - average: the average mode. Snapshots are extracted at uniform time intervals based on the Number parameter. In this mode, the Interval parameter is invalid.
        # - dhash: the dhash mode. Based on the Number parameter, this mode extracts the top N frames whose content changes exceed the Threshold parameter on the basis of fixed time interval snapshot extraction.
        #     > If the Number parameter is set to 0, all frames whose content changes exceed the Threshold parameter are extracted.
        self.mode = mode
        # The number of snapshots to extract. Default value: 0, which indicates that snapshots are extracted until the end of the video.
        self.number = number
        # The scaling mode. Valid values:
        # 
        # - stretch (default): stretches the image to fill the area.
        # 
        # - crop: scales and crops the image.
        # 
        # - fill: scales the image and retains black borders.
        # 
        # - fit: scales the image without retaining black borders.
        self.scale_type = scale_type
        # The start time for extracting video snapshots, in seconds. Default value: 0, which indicates that the extraction starts from the beginning of the video.
        self.start_time = start_time
        # The snapshot extraction threshold. A larger value results in fewer extracted snapshots. Valid values: 0 to 100. Default value: 0.
        # > - This parameter is valid only when the dhash snapshot extraction mode is used.
        # > - The dhash mode is sensitive to the threshold. Set this parameter to 25 or less and adjust it based on the specific scenario.
        self.threshold = threshold
        # The OSS URL where the snapshots are saved.
        # 
        # The URL format is oss://bucket/object, where bucket is the name of the OSS bucket that resides in the same region as the current project, and object is the full path of the file including the file name extension.
        # 
        # This parameter is required.
        self.uri = uri
        # The width of the image. By default, the width of the source video is retained. The meaning varies based on whether the value is an integer or a decimal:
        # 
        # - Integer: the pixel value, in pixels (px). Valid values: [1,4096].
        # 
        # - Decimal: the ratio relative to the width of the output image resolution. Valid values: (0,1).
        self.width = width

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.format is not None:
            result['Format'] = self.format

        if self.height is not None:
            result['Height'] = self.height

        if self.interval is not None:
            result['Interval'] = self.interval

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.number is not None:
            result['Number'] = self.number

        if self.scale_type is not None:
            result['ScaleType'] = self.scale_type

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.threshold is not None:
            result['Threshold'] = self.threshold

        if self.uri is not None:
            result['URI'] = self.uri

        if self.width is not None:
            result['Width'] = self.width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Format') is not None:
            self.format = m.get('Format')

        if m.get('Height') is not None:
            self.height = m.get('Height')

        if m.get('Interval') is not None:
            self.interval = m.get('Interval')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Number') is not None:
            self.number = m.get('Number')

        if m.get('ScaleType') is not None:
            self.scale_type = m.get('ScaleType')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Threshold') is not None:
            self.threshold = m.get('Threshold')

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        if m.get('Width') is not None:
            self.width = m.get('Width')

        return self

class TargetImageAnimations(DaraModel):
    def __init__(
        self,
        format: str = None,
        frame_rate: float = None,
        height: float = None,
        interval: float = None,
        number: int = None,
        scale_type: str = None,
        start_time: float = None,
        uri: str = None,
        width: float = None,
    ):
        # The format of the output animated image. Valid values:
        # 
        # - gif
        # - webp
        # 
        # This parameter is required.
        self.format = format
        # The frame rate of the animated image. You can use this parameter together with the Interval parameter to speed up or slow down the animated image.
        self.frame_rate = frame_rate
        # The height of the animated image. By default, the original height is retained. The meaning varies based on whether the value is an integer or a decimal:
        # 
        # 
        # - Integer: the pixel value, in pixels (px). Valid values: [1,4096].
        # - Decimal: the ratio relative to the height of the output image resolution. Valid values: (0,1).
        self.height = height
        # The frame extraction interval, in seconds.
        self.interval = interval
        # The number of frames to extract. A value of 0 indicates that frames are extracted until the end of the video. Default value: 0.
        self.number = number
        # The scaling mode. Valid values:
        # 
        # - stretch (default): stretches the image to fill the area.
        # 
        # - crop: scales and crops the image.
        # 
        # - fill: scales the image and retains black borders.
        # 
        # - fit: scales the image without retaining black borders.
        self.scale_type = scale_type
        # The start time for extracting frames for the animated image, in seconds. Default value: 0.
        self.start_time = start_time
        # The OSS URL where the animated image is saved.
        # 
        # The URL format is oss://bucket/object, where bucket is the name of the OSS bucket that resides in the same region as the current project, and object is the full path of the file including the file name extension.
        # 
        # This parameter is required.
        self.uri = uri
        # The width of the animated image. By default, the original width is retained. The meaning varies based on whether the value is an integer or a decimal:
        # 
        # - Integer: the pixel value, in pixels (px). Valid values: [1,4096].
        # - Decimal: the ratio relative to the width of the output image resolution. Valid values: (0,1).
        self.width = width

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.format is not None:
            result['Format'] = self.format

        if self.frame_rate is not None:
            result['FrameRate'] = self.frame_rate

        if self.height is not None:
            result['Height'] = self.height

        if self.interval is not None:
            result['Interval'] = self.interval

        if self.number is not None:
            result['Number'] = self.number

        if self.scale_type is not None:
            result['ScaleType'] = self.scale_type

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.uri is not None:
            result['URI'] = self.uri

        if self.width is not None:
            result['Width'] = self.width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Format') is not None:
            self.format = m.get('Format')

        if m.get('FrameRate') is not None:
            self.frame_rate = m.get('FrameRate')

        if m.get('Height') is not None:
            self.height = m.get('Height')

        if m.get('Interval') is not None:
            self.interval = m.get('Interval')

        if m.get('Number') is not None:
            self.number = m.get('Number')

        if m.get('ScaleType') is not None:
            self.scale_type = m.get('ScaleType')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        if m.get('Width') is not None:
            self.width = m.get('Width')

        return self

