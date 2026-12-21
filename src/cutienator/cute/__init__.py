"""
The 'cutienator.cute' package provides the necessary functionality to make
cute Python representations out of the ugly and occult cpp items.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ._door_number import DoorNumber
from ._bytes_like import BytesLike
from ._unsupported_meta import UnsupportedMeta
from ._short_name_meta import ShortNameMeta
from ._read_space import ReadSpace
from ._cute_flags_hook import CuteFlagsHook
from ._cute_flags_space import CuteFlagsSpace
from ._meta_cute_flags import MetaCuteFlags
from ._cute_flags import CuteFlags
from ._cute_join import CuteJoin
from ._cute_num_space import CuteNumSpace
from ._cute import Cute
from ._cute_num import CuteNum
from ._cute_load_hook import CuteLoadHook
from ._cute_number import CuteNumber
from ._sized_numbers import (
    qint8, quint8, qint16, quint16, qint32, quint32, qint64, quint64)
from ._slot import Slot
from ._property import Property
from ._cute_value import CuteValue
from ._class_info import ClassInfo
from ._signal import Signal
from ._cute_space import CuteSpace
from ._named_call import NamedCall
from ._eldritch_error import EldritchError
from ._abstract_cute import AbstractCute
from ._meta_cute import MetaCute

#  worktoy's 'WAIT' read through 'MetaCute': 'WAIT['QThread']' stands in
#  a signature for the cute class 'QThread' until it is made; see
#  'MetaCute'.
WAIT = MetaCute.WAIT

from ._event_classes import EventClasses
from ._posted_events import PostedEvents
from ._cute_mixin import CuteMixin
from ._gl_memory import GlMemory
from ._cute_container import CuteContainer
from ._cute_map import CuteMap
from ._cute_multi_map import CuteMultiMap

__all__ = (
    'DoorNumber',
    'BytesLike',
    'UnsupportedMeta',
    'ShortNameMeta',
    'ReadSpace',
    'CuteFlagsHook',
    'CuteFlagsSpace',
    'MetaCuteFlags',
    'CuteFlags',
    'CuteJoin',
    'CuteNumSpace',
    'Cute',
    'CuteNum',
    'CuteLoadHook',
    'CuteNumber',
    'qint8',
    'quint8',
    'qint16',
    'quint16',
    'qint32',
    'quint32',
    'qint64',
    'quint64',
    'Slot',
    'Property',
    'CuteValue',
    'ClassInfo',
    'Signal',
    'CuteSpace',
    'NamedCall',
    'EldritchError',
    'AbstractCute',
    'EventClasses',
    'PostedEvents',
    'MetaCute',
    'WAIT',
    'CuteMixin',
    'GlMemory',
    'CuteContainer',
    'CuteMap',
    'CuteMultiMap',
)
