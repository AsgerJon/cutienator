"""The tables the cute classes are written by: what is the same for
every class, kept apart from the generators that read it, as
'ClassGenerator' and 'EnumGenerator'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Tuple


def readNeverNone(neverNoneFile: str) -> Dict[str, Tuple[int, ...]]:
  """
  Gives which arguments of which functions of Qt are never None, by the name
  of the function: 'never_none.txt' beside this file says how it is written
  and where it comes from (the ledger's P244).

  Parameters
  ----------

  neverNoneFile : str
    Where such a file is.
  """
  out = dict()  # type: Dict[str, Tuple[int, ...]]
  with open(neverNoneFile, 'r', encoding='utf-8') as file:
    for line in file:
      if line.startswith('#') or not line.strip():
        continue
      name, places = line.split()
      out[name] = (*(int(place) for place in places.split(',')),)
  return out


NEVER_NONE = readNeverNone(
    os.path.join(os.path.dirname(__file__), 'never_none.txt'))

#  The functions that take an event or a QPainter, and are handed None by Qt
#  itself, or do nothing with it: a class of a program that writes one hands
#  it on with 'super()'.
TAKES_NO_EVENT = frozenset((
    'edit', 'grabChanged', 'textRectangle', 'seatFor', 'isOwner', 'onEntry',
    'onExit', 'onTransition', 'beginSelectTransitions',
    'endSelectTransitions', 'beginMicrostep', 'endMicrostep',
    'beginMacrostep', 'endMacrostep'))

#  The functions for an event most classes of Qt have nothing to do in:
#  'self.resizeEvent(None)' lays out what a widget has. None is taken there,
#  and a class whose function of Qt reads the event, as 'never_none.txt'
#  says, refuses it by 'CuteMixin._needEvent'.
QUIET_EVENTS = frozenset((
    'resizeEvent', 'moveEvent', 'showEvent', 'hideEvent', 'enterEvent',
    'leaveEvent', 'actionEvent', 'customEvent', 'childEvent', 'paintEvent',
    'timerEvent', 'focusInEvent', 'focusOutEvent'))

#  The name Python has for each operator of C++ that takes two: the one
#  asked of what stands on the left, and the one asked of what stands on
#  the right when the left has said it cannot. For a comparison the
#  second is the comparison turned round.
BINARY_OPERATORS = {
    '+': ('__add__', '__radd__'), '-': ('__sub__', '__rsub__'),
    '*': ('__mul__', '__rmul__'), '/': ('__truediv__', '__rtruediv__'),
    '%': ('__mod__', '__rmod__'), '&': ('__and__', '__rand__'),
    '|': ('__or__', '__ror__'), '^': ('__xor__', '__rxor__'),
    '<<': ('__lshift__', '__rlshift__'),
    '>>': ('__rshift__', '__rrshift__'),
    '==': ('__eq__', '__eq__'), '!=': ('__ne__', '__ne__'),
    '<': ('__lt__', '__gt__'), '<=': ('__le__', '__ge__'),
    '>': ('__gt__', '__lt__'), '>=': ('__ge__', '__le__'),
}

#  The same for an operator that takes one, and for one that changes the
#  object it is called on.
UNARY_OPERATORS = {'-': '__neg__', '+': '__pos__', '~': '__invert__'}
IN_PLACE_OPERATORS = {
    '+=': '__iadd__', '-=': '__isub__', '*=': '__imul__',
    '/=': '__itruediv__', '%=': '__imod__', '&=': '__iand__',
    '|=': '__ior__', '^=': '__ixor__', '<<=': '__ilshift__',
    '>>=': '__irshift__',
}

#  What a number type built into C++ is in Python.
PYTHON_NUMBERS = dict(
    bool='bool', float='float', double='float',
)

#  The 'ctypes' number of each word a number goes by in a sigil: a number
#  Qt changes where it is lives in one of these for the call.
CTYPES_NUMBERS = {
    'bool': 'c_bool', 'signed char': 'c_byte', 'unsigned char': 'c_ubyte',
    'short': 'c_short', 'unsigned short': 'c_ushort', 'int': 'c_int',
    'unsigned int': 'c_uint', 'long': 'c_long', 'unsigned long': 'c_ulong',
    'long long': 'c_longlong', 'unsigned long long': 'c_ulonglong',
    'size_t': 'c_size_t', 'float': 'c_float', 'double': 'c_double',
}

#  The names Python has for the specializations of lists of a number that
#  Python has a class for: Qt's 'QList<int>' is 'QList[int]' and its
#  'QList<qreal>' 'QList[float]'. Every other number is named by
#  the number as Qt writes it, as "QList['quint32']"; see
#  'ListExpert.getNumberSpecializations'.
NUMBER_LISTS = {'int': 'QList[int]', 'qreal': 'QList[float]'}
#  How a side of a map of numbers is named, as the list of the number
#  is: Qt's 'int' and 'qreal' are Python's 'int' and 'float'; every
#  other number is named as Qt writes it, as "'quint32'".
NUMBER_SIDES = {'int': 'int', 'qreal': 'float'}

#  The words Python has for the names of Qt that are words of Python in
#  an enum.
PYTHON_WORDS = {'None': 'NULL', 'True': 'TRUE', 'False': 'FALSE'}

#  The sections of a class body, in order, each with its banner.
SECTION_NAMES = (
    'STATIC METHODS', 'NAMESPACE', 'GETTERS', 'SETTERS', 'NOTIFIERS',
    'Python API', 'CONSTRUCTORS', 'DOMAIN SPECIFIC', 'OPTIONAL METHODS',
    'REQUIRED METHODS', 'PARENT METHODS', 'PUBLIC METHODS',
)

#  The class of Qt whose objects Qt can watch, and tell the removal of.
#  Its cute class says so, and every class built on it inherits that.
WATCHED_NAME = 'QObject'

#  The classes C++ cannot copy whose every object Qt takes over as it is
#  made, and removes itself: never left to Python, see
#  'ClassGenerator.isLeftToPython'. A 'QTextCodec' adds itself to Qt's
#  list of codecs, which Qt removes as the program ends.
TAKEN_AT_BIRTH = ('QTextCodec',)

#  The class of Qt that everything else of Qt needs to be there first.
#  It, and every class built on it, is made at once.
APPLICATION_NAME = 'QCoreApplication'

#  The names the package of a part lists before its cute classes, each
#  with the stem of its file: what no generator of classes writes. In
#  QtCore the lists and maps of Qt, which cutienator has by hand; in
#  QtDBus the replies of its calls.
LISTED_FIRST = dict(
    QtCore=(
        ('QList', '_q_list'), ('QStringList', '_q_string_list'),
        ('QSet', '_q_set'),
        ('QMap', '_q_map'), ('QHash', '_q_hash'),
    ),
    QtDBus=(
        ('QDBusReply', '_q_d_bus_reply'),
    ),
)

#  The rituals each specialization of a list and of a map has, by their role;
#  a specialization lacking one is not made.
LIST_ROLES = ('make', 'add', 'size', 'at', 'drop')
MAP_ROLES = ('make', 'put', 'size', 'key', 'value', 'has', 'get', 'drop')
