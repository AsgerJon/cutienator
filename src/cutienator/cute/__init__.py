"""
The 'cutienator.cute' package provides the necessary functionality to make
cute Python representations out of the ugly and occult cpp items.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ._making_guard import MakingGuard

MakingGuard.begin()

from ._door_number import DoorNumber
from ._plain_value import PlainValue
from ._bytes_like import BytesLike
from ._char_like import CharLike, char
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
from ._checked_properties import CheckedProperties
from ._cute_space import CuteSpace
from ._named_call import NamedCall
from ._eldritch_error import EldritchError
from ._abstract_cute import AbstractCute
from ._index_objects import IndexObjects
from ._program_tr import ProgramTr
from ._yielding_dispatcher import YieldingDispatcher
from ._cute_halves import CuteHalves
from ._put_on_object import PutOnObject
from ._meta_cute import MetaCute

#  worktoy's 'WAIT' read through 'MetaCute': 'WAIT['QThread']' stands in
#  a signature for the cute class 'QThread' until it is made; see
#  'MetaCute'.
WAIT = MetaCute.WAIT

from ._event_classes import EventClasses
from ._posted_events import PostedEvents
from ._cute_mixin import CuteMixin
from ._cute_union import CuteUnion
from ._gl_memory import GlMemory
from ._lent_memory import LentMemory
from ._cute_array import CuteArray
from ._cute_container import CuteContainer
from ._cute_map import CuteMap
from ._cute_multi_map import CuteMultiMap

__all__ = (
    'MakingGuard',
    'DoorNumber',
    'PlainValue',
    'BytesLike',
    'CharLike',
    'char',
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
    'CheckedProperties',
    'CuteSpace',
    'NamedCall',
    'EldritchError',
    'AbstractCute',
    'IndexObjects',
    'ProgramTr',
    'YieldingDispatcher',
    'CuteHalves',
    'PutOnObject',
    'EventClasses',
    'PostedEvents',
    'MetaCute',
    'WAIT',
    'CuteMixin',
    'CuteUnion',
    'GlMemory',
    'LentMemory',
    'CuteArray',
    'CuteContainer',
    'CuteMap',
    'CuteMultiMap',
)
