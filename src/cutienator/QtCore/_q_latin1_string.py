"""
QLatin1String binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qlatin1stringview.h, Qt 6.12.0. Changes made here are lost, save
#  '__reversed__', 'crbegin', 'crend', 'rbegin', 'rend', written by hand on
#  2026-12-05 (the docstrings of the last four again on 2026-12-12),
#  '_findTokenNeedle', 'arg', 'tokenize', written by hand on 2026-12-06, and
#  '__init__', '_latin1Of', 'constBegin', 'constData', 'constEnd', 'data',
#  'latin1', written by hand on 2026-12-14 ('__init__' again on 2026-12-15),
#  and 'at', '__getitem__', '__len__', written by hand on 2026-12-17, and
#  'front', 'back', 'first', 'last', 'sliced', 'slice', 'chopped', 'chop',
#  'truncate', 'left', 'right', 'mid', 'trimmed', '__init__', written by hand
#  on 2026-12-17, and 'toShort', 'toUShort', 'toInt', 'toUInt', 'toLong',
#  'toULong', 'toLongLong', 'toULongLong', written by hand on 2026-12-18, and
#  '__init__', '_ofOwnMemory', written by hand on 2026-12-25, and '__init__',
#  '_ofOwnMemory', written by hand on 2026-12-25, and '__add__', '__radd__',
#  written by hand on 2026-12-26 (the ledger's P325), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QList, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, List, Never, Optional, Tuple

  from . import QByteArray, QByteArrayView, QChar, QLatin1Char
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLatin1String(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLatin1String: a plain Python object standing in
  front of one C++ QLatin1String.

  C++ hands a QLatin1String around as a copy, so every C++ QLatin1String
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLatin1String that has a ritual and that Python can
  call so far, 56 names in all: 'toString', 'toUtf8', 'latin1', 'size',
  'data', 'constData', 'constBegin', 'constEnd', 'first', 'last', 'length',
  'isNull', 'isEmpty', 'empty', 'at', '__getitem__', 'front', 'back',
  'compare', 'startsWith', 'endsWith', 'indexOf', 'contains', 'lastIndexOf',
  'count', 'toShort', 'toUShort', 'toInt', 'toUInt', 'toLong', 'toULong',
  'toLongLong', 'toULongLong', 'toFloat', 'toDouble', 'begin', 'cbegin',
  'end', 'cend', 'max_size', 'maxSize', 'mid', 'left', 'right', 'sliced',
  'chopped', 'slice', 'chop', 'truncate', 'trimmed', '__eq__', '__ne__',
  '__lt__', '__gt__', '__le__', '__ge__'. It can be made from Python, in 7
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'int QLatin1String::compare(QUtf8StringView other,
    Qt::CaseSensitivity cs) const': takes a type Python has no way to hand
    over yet.
  - Qt's 'const_reverse_iterator QLatin1String::rbegin() const': gives an
    iterator of C++, 'QLatin1String::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QLatin1String::crbegin() const': gives an
    iterator of C++, 'QLatin1String::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QLatin1String::rend() const': gives an
    iterator of C++, 'QLatin1String::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QLatin1String::crend() const': gives an
    iterator of C++, 'QLatin1String::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'bool operator==(const QChar &lhs, const QLatin1StringView &rhs)':
    takes in Python what 'bool operator==(const QLatin1StringView &lhs, const
    QChar &rhs)' takes.
  - Qt's 'bool operator!=(const QChar &lhs, const QLatin1StringView &rhs)':
    takes in Python what 'bool operator!=(const QLatin1StringView &lhs, const
    QChar &rhs)' takes.
  - Qt's 'bool operator<(const QChar &lhs, const QLatin1StringView &rhs)':
    takes in Python what 'bool operator>(const QLatin1StringView &lhs, const
    QChar &rhs)' takes.
  - Qt's 'bool operator>(const QChar &lhs, const QLatin1StringView &rhs)':
    takes in Python what 'bool operator<(const QLatin1StringView &lhs, const
    QChar &rhs)' takes.
  - Qt's 'bool operator<=(const QChar &lhs, const QLatin1StringView &rhs)':
    takes in Python what 'bool operator>=(const QLatin1StringView &lhs, const
    QChar &rhs)' takes.
  - Qt's 'bool operator>=(const QChar &lhs, const QLatin1StringView &rhs)':
    takes in Python what 'bool operator<=(const QLatin1StringView &lhs, const
    QChar &rhs)' takes.
  - Qt's 'bool operator==(const QStringView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator==(const QLatin1StringView
    &lhs, const QStringView &rhs)' takes.
  - Qt's 'bool operator!=(const QStringView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator!=(const QLatin1StringView
    &lhs, const QStringView &rhs)' takes.
  - Qt's 'bool operator<(const QStringView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator>(const QLatin1StringView
    &lhs, const QStringView &rhs)' takes.
  - Qt's 'bool operator>(const QStringView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator<(const QLatin1StringView
    &lhs, const QStringView &rhs)' takes.
  - Qt's 'bool operator<=(const QStringView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator>=(const QLatin1StringView
    &lhs, const QStringView &rhs)' takes.
  - Qt's 'bool operator>=(const QStringView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator<=(const QLatin1StringView
    &lhs, const QStringView &rhs)' takes.
  - Qt's 'bool operator==(const QByteArrayView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator==(const QLatin1StringView
    &lhs, const QByteArrayView &rhs)' takes.
  - Qt's 'bool operator!=(const QByteArrayView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator!=(const QLatin1StringView
    &lhs, const QByteArrayView &rhs)' takes.
  - Qt's 'bool operator<(const QByteArrayView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator>(const QLatin1StringView
    &lhs, const QByteArrayView &rhs)' takes.
  - Qt's 'bool operator>(const QByteArrayView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator<(const QLatin1StringView
    &lhs, const QByteArrayView &rhs)' takes.
  - Qt's 'bool operator<=(const QByteArrayView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator>=(const QLatin1StringView
    &lhs, const QByteArrayView &rhs)' takes.
  - Qt's 'bool operator>=(const QByteArrayView &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator<=(const QLatin1StringView
    &lhs, const QByteArrayView &rhs)' takes.
  - Qt's 'bool operator==(const QByteArray &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator==(const QLatin1StringView
    &lhs, const QByteArray &rhs)' takes.
  - Qt's 'bool operator!=(const QByteArray &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator!=(const QLatin1StringView
    &lhs, const QByteArray &rhs)' takes.
  - Qt's 'bool operator<(const QByteArray &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator>(const QLatin1StringView
    &lhs, const QByteArray &rhs)' takes.
  - Qt's 'bool operator>(const QByteArray &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator<(const QLatin1StringView
    &lhs, const QByteArray &rhs)' takes.
  - Qt's 'bool operator<=(const QByteArray &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator>=(const QLatin1StringView
    &lhs, const QByteArray &rhs)' takes.
  - Qt's 'bool operator>=(const QByteArray &lhs, const QLatin1StringView
    &rhs)': takes in Python what 'bool operator<=(const QLatin1StringView
    &lhs, const QByteArray &rhs)' takes.
  - Qt's 'bool operator==(const QLatin1StringView &lhs, const char *const
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator!=(const QLatin1StringView &lhs, const char *const
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator<(const QLatin1StringView &lhs, const char *const
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator>(const QLatin1StringView &lhs, const char *const
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator<=(const QLatin1StringView &lhs, const char *const
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator>=(const QLatin1StringView &lhs, const char *const
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator==(const char *const &lhs, const QLatin1StringView
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator!=(const char *const &lhs, const QLatin1StringView
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator<(const char *const &lhs, const QLatin1StringView
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator>(const char *const &lhs, const QLatin1StringView
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator<=(const char *const &lhs, const QLatin1StringView
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'bool operator>=(const char *const &lhs, const QLatin1StringView
    &rhs)': names 'char *const', which has no cute class yet.
  - Qt's 'QLatin1String::~QLatin1String()': the destructor: Python removes
    its C++ QLatin1String by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 164 functions Qt declares: 3 a template.

  What to expect
  --------------

  - The C++ QLatin1String is created at the first use, not by
    'QLatin1String(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLatin1String back gives a copy the ritual made for
    Python, in a new cute QLatin1String.
  - Each name of Qt's QLatin1String that has no cute function yet,
    'crbegin', 'crend', 'rbegin', 'rend', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's template taking any number of arguments, 'arg', is written by
    hand, on the ritual written by hand for the 'arg' of QAnyStringView:
    each argument is what C++ makes a QAnyStringView of unasked, a str,
    bytes, a text or a letter of Qt, as "view.arg('a', b'b')". A number is
    refused with 'TypeError', as C++ refuses it, and never reaches C++.
  - Qt's template taking a separator of any type, 'tokenize', is written by
    hand, in Python as Qt's own lines, on 'indexOf' and 'sliced': the
    separator is a str, a text or a letter of Qt, the flags come in either
    order, and the range Qt gives is a list of the parts, as
    "view.tokenize(',', Qt.SplitBehavior.SkipEmptyParts)".
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def maxSize() -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::maxSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#maxSize
    """
    #  qsizetype QLatin1String::maxSize()
    return Rituals.callFrom('QtCore', 'ritual_ZN13QLatin1String7maxSizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLatin1String'

  #  Qt's '~QLatin1String()'. Naming it makes this a value class: Python owns
  #  every C++ QLatin1String behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QLatin1StringD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toString(self) -> str:
    """
    Calls Qt's 'QString QLatin1String::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QLatin1String::toString() const
    return self.uglySide.call('ritual_ZNK13QLatin1String8toStringEv')

  def toUtf8(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QLatin1String::toUtf8() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toUtf8

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QLatin1String::toUtf8() const
    address = self.uglySide.call('ritual_ZNK13QLatin1String6toUtf8Ev')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def latin1(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QLatin1String::latin1() const'.

    Written by hand on 2026-12-14 (the ledger's P49): the letters of the
    view, as many as 'size()' says, read as Latin-1. It read on to the
    first zero byte, past the end of a view of a part, and as UTF-8,
    which refused a letter above 127.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#latin1

    Returns
    -------

    Optional[str]
      The text of the view. None when Qt gave back no text.
    """
    #  const char *QLatin1String::latin1() const
    chars = self.uglySide.call('ritual_ZNK13QLatin1String6latin1Ev')
    if not chars:
      return None
    return ctypes.string_at(chars, self.size()).decode('latin-1')

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#size
    """
    #  qsizetype QLatin1String::size() const
    return self.uglySide.call('ritual_ZNK13QLatin1String4sizeEv')

  def data(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QLatin1String::data() const'.

    Written by hand on 2026-12-14 (the ledger's P49): the letters of the
    view, as many as 'size()' says, read as Latin-1. It read on to the
    first zero byte, past the end of a view of a part, and as UTF-8,
    which refused a letter above 127.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#data

    Returns
    -------

    Optional[str]
      The text of the view. None when Qt gave back no text.
    """
    #  const char *QLatin1String::data() const
    chars = self.uglySide.call('ritual_ZNK13QLatin1String4dataEv')
    if not chars:
      return None
    return ctypes.string_at(chars, self.size()).decode('latin-1')

  def constData(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QLatin1String::constData() const'.

    Written by hand on 2026-12-14 (the ledger's P49): the letters of the
    view, as many as 'size()' says, read as Latin-1. It read on to the
    first zero byte, past the end of a view of a part, and as UTF-8,
    which refused a letter above 127.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#constData

    Returns
    -------

    Optional[str]
      The text of the view. None when Qt gave back no text.
    """
    #  const char *QLatin1String::constData() const
    chars = self.uglySide.call('ritual_ZNK13QLatin1String9constDataEv')
    if not chars:
      return None
    return ctypes.string_at(chars, self.size()).decode('latin-1')

  def constBegin(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QLatin1String::constBegin() const'.

    Written by hand on 2026-12-14 (the ledger's P49): the letters of the
    view, as many as 'size()' says, read as Latin-1. It read on to the
    first zero byte, past the end of a view of a part, and as UTF-8,
    which refused a letter above 127.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#constBegin

    Returns
    -------

    Optional[str]
      The text of the view. None when Qt gave back no text.
    """
    #  const char *QLatin1String::constBegin() const
    chars = self.uglySide.call('ritual_ZNK13QLatin1String10constBeginEv')
    if not chars:
      return None
    return ctypes.string_at(chars, self.size()).decode('latin-1')

  def constEnd(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QLatin1String::constEnd() const'.

    Written by hand on 2026-12-14 (the ledger's P49): Qt gives where the
    view ends, where none of its letters is, so the text is empty. It
    read on from there to the first zero byte, memory that is not the
    view's.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#constEnd

    Returns
    -------

    Optional[str]
      The empty text. None when Qt gave back no text.
    """
    #  const char *QLatin1String::constEnd() const
    chars = self.uglySide.call('ritual_ZNK13QLatin1String8constEndEv')
    return None if not chars else ''

  @overload()
  def first(self) -> QLatin1Char:
    """
    Calls Qt's 'QLatin1Char QLatin1String::first() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#first

    Returns
    -------

    QLatin1Char
      A new cute QLatin1Char around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is none, as the text is empty. Qt itself does not look.
    """
    #  QLatin1Char QLatin1String::first() const
    self._placeAt(0, self.size())
    address = self.uglySide.call('ritual_ZNK13QLatin1String5firstEv')
    from . import QLatin1Char
    return QLatin1Char._cuteOwning(address)

  @overload(int)
  def first(self, n: int) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QLatin1String::first(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#first

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QLatin1StringView QLatin1String::first(qsizetype n) const
    self._checkPart(0, n, self.size())
    address = self.uglySide.call('ritual_ZNK13QLatin1String5firstEx', n)
    #  It views what this one does, and holds it.
    piece = QLatin1String._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload()
  def last(self) -> QLatin1Char:
    """
    Calls Qt's 'QLatin1Char QLatin1String::last() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#last

    Returns
    -------

    QLatin1Char
      A new cute QLatin1Char around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is none, as the text is empty. Qt itself does not look.
    """
    #  QLatin1Char QLatin1String::last() const
    self._placeAt(0, self.size())
    address = self.uglySide.call('ritual_ZNK13QLatin1String4lastEv')
    from . import QLatin1Char
    return QLatin1Char._cuteOwning(address)

  @overload(int)
  def last(self, n: int) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QLatin1String::last(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#last

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QLatin1StringView QLatin1String::last(qsizetype n) const
    self._checkPart(0, n, self.size())
    address = self.uglySide.call('ritual_ZNK13QLatin1String4lastEx', n)
    #  It views what this one does, and holds it.
    piece = QLatin1String._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  def length(self) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#length
    """
    #  qsizetype QLatin1String::length() const
    return self.uglySide.call('ritual_ZNK13QLatin1String6lengthEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QLatin1String::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#isNull
    """
    #  bool QLatin1String::isNull() const
    return self.uglySide.call('ritual_ZNK13QLatin1String6isNullEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QLatin1String::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#isEmpty
    """
    #  bool QLatin1String::isEmpty() const
    return self.uglySide.call('ritual_ZNK13QLatin1String7isEmptyEv')

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QLatin1String::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#empty
    """
    #  bool QLatin1String::empty() const
    return self.uglySide.call('ritual_ZNK13QLatin1String5emptyEv')

  @overload(int)
  def at(self, i: int) -> QLatin1Char:
    """
    Calls Qt's 'QLatin1Char QLatin1String::at(qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#at

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QLatin1Char
      A new cute QLatin1Char around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own.
    """
    #  QLatin1Char QLatin1String::at(qsizetype i) const
    i = self._placeAt(i, self.size())
    address = self.uglySide.call('ritual_ZNK13QLatin1String2atEx', i)
    from . import QLatin1Char
    return QLatin1Char._cuteOwning(address)

  def front(self) -> QLatin1Char:
    """
    Calls Qt's 'QLatin1Char QLatin1String::front() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#front

    Returns
    -------

    QLatin1Char
      A new cute QLatin1Char around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is none, as the text is empty. Qt itself does not look.
    """
    #  QLatin1Char QLatin1String::front() const
    self._placeAt(0, self.size())
    address = self.uglySide.call('ritual_ZNK13QLatin1String5frontEv')
    from . import QLatin1Char
    return QLatin1Char._cuteOwning(address)

  def back(self) -> QLatin1Char:
    """
    Calls Qt's 'QLatin1Char QLatin1String::back() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#back

    Returns
    -------

    QLatin1Char
      A new cute QLatin1Char around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is none, as the text is empty. Qt itself does not look.
    """
    #  QLatin1Char QLatin1String::back() const
    self._placeAt(0, self.size())
    address = self.uglySide.call('ritual_ZNK13QLatin1String4backEv')
    from . import QLatin1Char
    return QLatin1Char._cuteOwning(address)

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def compare(
      self,
      other: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QLatin1String::compare(QStringView other,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#compare

    Parameters
    ----------

    other : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QLatin1String::compare(QStringView other, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String7compareE11QStringViewN2Qt15CaseSensitivi'
        'tyE',
        other, cs.value,
    )

  @overload(THIS)
  @overload(THIS, Qt.CaseSensitivity)
  def compare(
      self,
      other: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QLatin1String::compare(QLatin1StringView other,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#compare

    Parameters
    ----------

    other : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QLatin1String::compare(QLatin1StringView other,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String7compareES_N2Qt15CaseSensitivityE',
        self._valueOf(other), cs.value,
    )

  @overload(QChar)
  def compare(self, c: QChar) -> int:
    """
    Calls Qt's 'int QLatin1String::compare(QChar c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#compare

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  int QLatin1String::compare(QChar c) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String7compareE5QChar', self._valueOf(c),
    )

  @overload(QChar, Qt.CaseSensitivity)
  def compare(self, c: QChar, cs: Qt.CaseSensitivity) -> int:
    """
    Calls Qt's 'int QLatin1String::compare(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#compare

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  int QLatin1String::compare(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String7compareE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def startsWith(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QLatin1String::startsWith(QStringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#startsWith

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QLatin1String::startsWith(QStringView s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String10startsWithE11QStringViewN2Qt15CaseSensi'
        'tivityE',
        s, cs.value,
    )

  @overload(THIS)
  @overload(THIS, Qt.CaseSensitivity)
  def startsWith(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QLatin1String::startsWith(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#startsWith

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QLatin1String::startsWith(QLatin1StringView s,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String10startsWithES_N2Qt15CaseSensitivityE',
        self._valueOf(s), cs.value,
    )

  @overload(QChar)
  def startsWith(self, c: QChar) -> bool:
    """
    Calls Qt's 'bool QLatin1String::startsWith(QChar c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#startsWith

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool QLatin1String::startsWith(QChar c) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String10startsWithE5QChar', self._valueOf(c),
    )

  @overload(QChar, Qt.CaseSensitivity)
  def startsWith(self, c: QChar, cs: Qt.CaseSensitivity) -> bool:
    """
    Calls Qt's 'bool QLatin1String::startsWith(QChar c, Qt::CaseSensitivity
    cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#startsWith

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  bool QLatin1String::startsWith(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String10startsWithE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def endsWith(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QLatin1String::endsWith(QStringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#endsWith

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QLatin1String::endsWith(QStringView s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String8endsWithE11QStringViewN2Qt15CaseSensitiv'
        'ityE',
        s, cs.value,
    )

  @overload(THIS)
  @overload(THIS, Qt.CaseSensitivity)
  def endsWith(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QLatin1String::endsWith(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#endsWith

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QLatin1String::endsWith(QLatin1StringView s, Qt::CaseSensitivity
    #      cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String8endsWithES_N2Qt15CaseSensitivityE',
        self._valueOf(s), cs.value,
    )

  @overload(QChar)
  def endsWith(self, c: QChar) -> bool:
    """
    Calls Qt's 'bool QLatin1String::endsWith(QChar c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#endsWith

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool QLatin1String::endsWith(QChar c) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String8endsWithE5QChar', self._valueOf(c),
    )

  @overload(QChar, Qt.CaseSensitivity)
  def endsWith(self, c: QChar, cs: Qt.CaseSensitivity) -> bool:
    """
    Calls Qt's 'bool QLatin1String::endsWith(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#endsWith

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  bool QLatin1String::endsWith(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String8endsWithE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(str)
  @overload(str, int)
  @overload(str, int, Qt.CaseSensitivity)
  def indexOf(
      self,
      s: str,
      from_: int = 0,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::indexOf(QStringView s, qsizetype
    from, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#indexOf

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QLatin1String::indexOf(QStringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String7indexOfE11QStringViewxN2Qt15CaseSensitiv'
        'ityE',
        s, from_, cs.value,
    )

  @overload(THIS)
  @overload(THIS, int)
  @overload(THIS, int, Qt.CaseSensitivity)
  def indexOf(
      self,
      s: QLatin1String,
      from_: int = 0,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::indexOf(QLatin1StringView s,
    qsizetype from, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#indexOf

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QLatin1String::indexOf(QLatin1StringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String7indexOfES_xN2Qt15CaseSensitivityE',
        self._valueOf(s), from_, cs.value,
    )

  @overload(QChar)
  @overload(QChar, int)
  def indexOf(self, c: QChar, from_: int = 0) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::indexOf(QChar c, qsizetype from)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#indexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qsizetype QLatin1String::indexOf(QChar c, qsizetype from) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String7indexOfE5QCharx', self._valueOf(c), from_,
    )

  @overload(QChar, int, Qt.CaseSensitivity)
  def indexOf(self, c: QChar, from_: int, cs: Qt.CaseSensitivity) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::indexOf(QChar c, qsizetype from,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#indexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    from_ : int
      Passed on as it is.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  qsizetype QLatin1String::indexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String7indexOfE5QCharxN2Qt15CaseSensitivityE',
        self._valueOf(c), from_, cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def contains(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QLatin1String::contains(QStringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#contains

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QLatin1String::contains(QStringView s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String8containsE11QStringViewN2Qt15CaseSensitiv'
        'ityE',
        s, cs.value,
    )

  @overload(THIS)
  @overload(THIS, Qt.CaseSensitivity)
  def contains(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QLatin1String::contains(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#contains

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QLatin1String::contains(QLatin1StringView s, Qt::CaseSensitivity
    #      cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String8containsES_N2Qt15CaseSensitivityE',
        self._valueOf(s), cs.value,
    )

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def contains(
      self,
      c: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QLatin1String::contains(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#contains

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QLatin1String::contains(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String8containsE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::lastIndexOf(QStringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#lastIndexOf

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QLatin1String::lastIndexOf(QStringView s,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String11lastIndexOfE11QStringViewN2Qt15CaseSens'
        'itivityE',
        s, cs.value,
    )

  @overload(str, int)
  @overload(str, int, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: str,
      from_: int,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::lastIndexOf(QStringView s, qsizetype
    from, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#lastIndexOf

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    from_ : int
      Passed on as it is.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QLatin1String::lastIndexOf(QStringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String11lastIndexOfE11QStringViewxN2Qt15CaseSen'
        'sitivityE',
        s, from_, cs.value,
    )

  @overload(THIS)
  @overload(THIS, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::lastIndexOf(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#lastIndexOf

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QLatin1String::lastIndexOf(QLatin1StringView s,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String11lastIndexOfES_N2Qt15CaseSensitivityE',
        self._valueOf(s), cs.value,
    )

  @overload(THIS, int)
  @overload(THIS, int, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: QLatin1String,
      from_: int,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::lastIndexOf(QLatin1StringView s,
    qsizetype from, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#lastIndexOf

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    from_ : int
      Passed on as it is.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QLatin1String::lastIndexOf(QLatin1StringView s, qsizetype
    #      from, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String11lastIndexOfES_xN2Qt15CaseSensitivityE',
        self._valueOf(s), from_, cs.value,
    )

  @overload(QChar)
  def lastIndexOf(self, c: QChar) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::lastIndexOf(QChar c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#lastIndexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  qsizetype QLatin1String::lastIndexOf(QChar c) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String11lastIndexOfE5QChar', self._valueOf(c),
    )

  @overload(QChar, Qt.CaseSensitivity)
  def lastIndexOf(self, c: QChar, cs: Qt.CaseSensitivity) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::lastIndexOf(QChar c,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#lastIndexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  qsizetype QLatin1String::lastIndexOf(QChar c, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String11lastIndexOfE5QCharN2Qt15CaseSensitivity'
        'E',
        self._valueOf(c), cs.value,
    )

  @overload(QChar, int)
  def lastIndexOf(self, c: QChar, from_: int) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::lastIndexOf(QChar c, qsizetype from)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#lastIndexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    from_ : int
      Passed on as it is.
    """
    #  qsizetype QLatin1String::lastIndexOf(QChar c, qsizetype from) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String11lastIndexOfE5QCharx',
        self._valueOf(c), from_,
    )

  @overload(QChar, int, Qt.CaseSensitivity)
  def lastIndexOf(self, c: QChar, from_: int, cs: Qt.CaseSensitivity) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::lastIndexOf(QChar c, qsizetype from,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#lastIndexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    from_ : int
      Passed on as it is.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  qsizetype QLatin1String::lastIndexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String11lastIndexOfE5QCharxN2Qt15CaseSensitivit'
        'yE',
        self._valueOf(c), from_, cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def count(
      self,
      str: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::count(QStringView str,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#count

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QLatin1String::count(QStringView str, Qt::CaseSensitivity
    #      cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String5countE11QStringViewN2Qt15CaseSensitivity'
        'E',
        str, cs.value,
    )

  @overload(THIS)
  @overload(THIS, Qt.CaseSensitivity)
  def count(
      self,
      str: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::count(QLatin1StringView str,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#count

    Parameters
    ----------

    str : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QLatin1String::count(QLatin1StringView str,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String5countES_N2Qt15CaseSensitivityE',
        self._valueOf(str), cs.value,
    )

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def count(
      self,
      ch: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::count(QChar ch, Qt::CaseSensitivity
    cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#count

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QLatin1String::count(QChar ch, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK13QLatin1String5countE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(ch), cs.value,
    )

  @overload()
  @overload(int)
  def toShort(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'short QLatin1String::toShort(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toShort

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  short QLatin1String::toShort(bool *ok, int base) const
    self._readBaseOf(base, 'QLatin1String::toShort')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK13QLatin1String7toShortEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toUShort(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'ushort QLatin1String::toUShort(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toUShort

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  ushort QLatin1String::toUShort(bool *ok, int base) const
    self._readBaseOf(base, 'QLatin1String::toUShort')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK13QLatin1String8toUShortEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toInt(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QLatin1String::toInt(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toInt

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  int QLatin1String::toInt(bool *ok, int base) const
    self._readBaseOf(base, 'QLatin1String::toInt')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK13QLatin1String5toIntEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toUInt(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'uint QLatin1String::toUInt(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toUInt

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  uint QLatin1String::toUInt(bool *ok, int base) const
    self._readBaseOf(base, 'QLatin1String::toUInt')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK13QLatin1String6toUIntEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'long QLatin1String::toLong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toLong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  long QLatin1String::toLong(bool *ok, int base) const
    self._readBaseOf(base, 'QLatin1String::toLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK13QLatin1String6toLongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toULong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'ulong QLatin1String::toULong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toULong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  ulong QLatin1String::toULong(bool *ok, int base) const
    self._readBaseOf(base, 'QLatin1String::toULong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK13QLatin1String7toULongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toLongLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'qlonglong QLatin1String::toLongLong(bool *ok, int base)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toLongLong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  qlonglong QLatin1String::toLongLong(bool *ok, int base) const
    self._readBaseOf(base, 'QLatin1String::toLongLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK13QLatin1String10toLongLongEPbi',
        ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toULongLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'qulonglong QLatin1String::toULongLong(bool *ok, int base)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toULongLong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  qulonglong QLatin1String::toULongLong(bool *ok, int base) const
    self._readBaseOf(base, 'QLatin1String::toULongLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK13QLatin1String11toULongLongEPbi',
        ctypes.addressof(ok), base,
    )
    return given, ok.value

  def toFloat(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'float QLatin1String::toFloat(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toFloat

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  float QLatin1String::toFloat(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK13QLatin1String7toFloatEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toDouble(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'double QLatin1String::toDouble(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#toDouble

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  double QLatin1String::toDouble(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK13QLatin1String8toDoubleEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def begin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QLatin1String::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#begin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QLatin1String::const_iterator', as a
      number; None when Qt gave back no address.
    """
    #  const_iterator QLatin1String::begin() const
    return self.uglySide.call('ritual_ZNK13QLatin1String5beginEv')

  def cbegin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QLatin1String::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#cbegin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QLatin1String::const_iterator', as a
      number; None when Qt gave back no address.
    """
    #  const_iterator QLatin1String::cbegin() const
    return self.uglySide.call('ritual_ZNK13QLatin1String6cbeginEv')

  def end(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QLatin1String::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#end

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QLatin1String::const_iterator', as a
      number; None when Qt gave back no address.
    """
    #  const_iterator QLatin1String::end() const
    return self.uglySide.call('ritual_ZNK13QLatin1String3endEv')

  def cend(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QLatin1String::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#cend

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QLatin1String::const_iterator', as a
      number; None when Qt gave back no address.
    """
    #  const_iterator QLatin1String::cend() const
    return self.uglySide.call('ritual_ZNK13QLatin1String4cendEv')

  def max_size(self) -> int:
    """
    Calls Qt's 'qsizetype QLatin1String::max_size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#max_size
    """
    #  qsizetype QLatin1String::max_size() const
    return self.uglySide.call('ritual_ZNK13QLatin1String8max_sizeEv')

  @overload(int)
  @overload(int, int)
  def mid(self, pos: int, n: int = -1) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QLatin1String::mid(qsizetype pos, qsizetype
    n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#mid

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1StringView QLatin1String::mid(qsizetype pos, qsizetype n) const
    address = self.uglySide.call('ritual_ZNK13QLatin1String3midExx', pos, n)
    #  It views what this one does, and holds it.
    piece = QLatin1String._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload(int)
  def left(self, n: int) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QLatin1String::left(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#left

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1StringView QLatin1String::left(qsizetype n) const
    address = self.uglySide.call('ritual_ZNK13QLatin1String4leftEx', n)
    #  It views what this one does, and holds it.
    piece = QLatin1String._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload(int)
  def right(self, n: int) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QLatin1String::right(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#right

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1StringView QLatin1String::right(qsizetype n) const
    address = self.uglySide.call('ritual_ZNK13QLatin1String5rightEx', n)
    #  It views what this one does, and holds it.
    piece = QLatin1String._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload(int)
  def sliced(self, pos: int) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QLatin1String::sliced(qsizetype pos)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QLatin1StringView QLatin1String::sliced(qsizetype pos) const
    self._checkPart(pos, 0, self.size())
    address = self.uglySide.call('ritual_ZNK13QLatin1String6slicedEx', pos)
    #  It views what this one does, and holds it.
    piece = QLatin1String._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload(int, int)
  def sliced(self, pos: int, n: int) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QLatin1String::sliced(qsizetype pos,
    qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QLatin1StringView QLatin1String::sliced(qsizetype pos, qsizetype n)
    #      const
    self._checkPart(pos, n, self.size())
    address = self.uglySide.call(
        'ritual_ZNK13QLatin1String6slicedExx', pos, n,
    )
    #  It views what this one does, and holds it.
    piece = QLatin1String._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload(int)
  def chopped(self, n: int) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QLatin1String::chopped(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#chopped

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QLatin1StringView QLatin1String::chopped(qsizetype n) const
    self._checkPart(0, n, self.size())
    address = self.uglySide.call('ritual_ZNK13QLatin1String7choppedEx', n)
    #  It views what this one does, and holds it.
    piece = QLatin1String._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  def trimmed(self) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QLatin1String::trimmed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#trimmed

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1StringView QLatin1String::trimmed() const
    address = self.uglySide.call('ritual_ZNK13QLatin1String7trimmedEv')
    #  It views what this one does, and holds it.
    piece = QLatin1String._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLatin1String:
    """
    Gives a new QLatin1String made by Qt's copy constructor: a C++
    QLatin1String of its own, which Python owns, holding what this one holds.
    """
    return QLatin1String(self)

  def __deepcopy__(self, memo: dict) -> QLatin1String:
    """As '__copy__': C++ copies a QLatin1String whole."""
    return QLatin1String(self)

  def __iter__(self) -> Iterator[QLatin1Char]:
    """
    Gives each element in turn, as 'at' gives it, from the first up to the
    count 'size' gives. Qt goes through them by 'begin()' and 'end()', whose
    iterators have no cute class: this stands in for them.
    """
    for index in range(self.size()):
      yield self.at(index)

  def __reversed__(self) -> Iterator[QLatin1Char]:
    """
    Gives each element in turn, as 'at' gives it, from the last down to the
    first. Qt goes through them backwards by 'rbegin()' and 'rend()', whose
    iterators have no cute class: this stands in for them.
    """
    for index in range(self.size() - 1, -1, -1):
      yield self.at(index)

  @overload(int)
  def __getitem__(self, i: int) -> QLatin1Char:
    """
    Calls Qt's 'QLatin1Char QLatin1String::operator[](qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator[]

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QLatin1Char
      A new cute QLatin1Char around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own. A
      negative one is counted from the end, as in a list of Python.
    """
    #  QLatin1Char QLatin1String::operator[](qsizetype i) const
    i = self._placeFromEnd(i, self.size())
    address = self.uglySide.call('ritual_ZNK13QLatin1StringixEx', i)
    from . import QLatin1Char
    return QLatin1Char._cuteOwning(address)

  def __len__(self) -> int:
    """Gives how many letters it views, as 'size()'. Written by hand."""
    return self.size()

  @overload(THIS)
  def __eq__(self, rhs: QLatin1String) -> bool:
    """
    Calls Qt's 'bool operator==(const QLatin1StringView &lhs, const
    QLatin1StringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator==

    Parameters
    ----------

    rhs : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  bool operator==(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK13QLatin1StringS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QChar)
  def __eq__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator==(const QLatin1StringView &lhs, const QChar
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator==

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator==(const QLatin1StringView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK13QLatin1StringRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __eq__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator==(const QLatin1StringView &lhs, const
    QStringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator==

    Parameters
    ----------

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator==(const QLatin1StringView &lhs, const QStringView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK13QLatin1StringRK11QStringView',
        CuteMixin._valueOf(self), rhs,
    )

  @overload(QByteArrayView)
  def __eq__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator==(const QLatin1StringView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator==

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator==(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK13QLatin1StringRK14QByteArrayView',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QByteArray)
  def __eq__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator==(const QLatin1StringView &lhs, const
    QByteArray &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator==

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator==(const QLatin1StringView &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK13QLatin1StringRK10QByteArray',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QLatin1String) -> bool:
    """
    Calls Qt's 'bool operator!=(const QLatin1StringView &lhs, const
    QLatin1StringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator!=

    Parameters
    ----------

    rhs : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  bool operator!=(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK13QLatin1StringS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QChar)
  def __ne__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator!=(const QLatin1StringView &lhs, const QChar
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator!=

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator!=(const QLatin1StringView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK13QLatin1StringRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __ne__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator!=(const QLatin1StringView &lhs, const
    QStringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator!=

    Parameters
    ----------

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator!=(const QLatin1StringView &lhs, const QStringView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK13QLatin1StringRK11QStringView',
        CuteMixin._valueOf(self), rhs,
    )

  @overload(QByteArrayView)
  def __ne__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator!=(const QLatin1StringView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator!=

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator!=(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK13QLatin1StringRK14QByteArrayView',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QByteArray)
  def __ne__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator!=(const QLatin1StringView &lhs, const
    QByteArray &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator!=

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator!=(const QLatin1StringView &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK13QLatin1StringRK10QByteArray',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, rhs: QLatin1String) -> bool:
    """
    Calls Qt's 'bool operator<(const QLatin1StringView &lhs, const
    QLatin1StringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator<

    Parameters
    ----------

    rhs : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  bool operator<(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK13QLatin1StringS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QChar)
  def __lt__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator<(const QLatin1StringView &lhs, const QChar
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator<

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator<(const QLatin1StringView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK13QLatin1StringRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __lt__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator<(const QLatin1StringView &lhs, const
    QStringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator<

    Parameters
    ----------

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator<(const QLatin1StringView &lhs, const QStringView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK13QLatin1StringRK11QStringView',
        CuteMixin._valueOf(self), rhs,
    )

  @overload(QByteArrayView)
  def __lt__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator<(const QLatin1StringView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator<

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator<(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK13QLatin1StringRK14QByteArrayView',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QByteArray)
  def __lt__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator<(const QLatin1StringView &lhs, const QByteArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator<

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator<(const QLatin1StringView &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK13QLatin1StringRK10QByteArray',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QLatin1String) -> bool:
    """
    Calls Qt's 'bool operator>(const QLatin1StringView &lhs, const
    QLatin1StringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator>

    Parameters
    ----------

    rhs : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  bool operator>(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK13QLatin1StringS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QChar)
  def __gt__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator>(const QLatin1StringView &lhs, const QChar
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator>

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator>(const QLatin1StringView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK13QLatin1StringRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __gt__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator>(const QLatin1StringView &lhs, const
    QStringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator>

    Parameters
    ----------

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator>(const QLatin1StringView &lhs, const QStringView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK13QLatin1StringRK11QStringView',
        CuteMixin._valueOf(self), rhs,
    )

  @overload(QByteArrayView)
  def __gt__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator>(const QLatin1StringView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator>

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator>(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK13QLatin1StringRK14QByteArrayView',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QByteArray)
  def __gt__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator>(const QLatin1StringView &lhs, const QByteArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator>

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator>(const QLatin1StringView &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK13QLatin1StringRK10QByteArray',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QLatin1String) -> bool:
    """
    Calls Qt's 'bool operator<=(const QLatin1StringView &lhs, const
    QLatin1StringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator<=

    Parameters
    ----------

    rhs : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  bool operator<=(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK13QLatin1StringS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QChar)
  def __le__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator<=(const QLatin1StringView &lhs, const QChar
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator<=

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator<=(const QLatin1StringView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK13QLatin1StringRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __le__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator<=(const QLatin1StringView &lhs, const
    QStringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator<=

    Parameters
    ----------

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator<=(const QLatin1StringView &lhs, const QStringView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK13QLatin1StringRK11QStringView',
        CuteMixin._valueOf(self), rhs,
    )

  @overload(QByteArrayView)
  def __le__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator<=(const QLatin1StringView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator<=

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator<=(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK13QLatin1StringRK14QByteArrayView',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QByteArray)
  def __le__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator<=(const QLatin1StringView &lhs, const
    QByteArray &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator<=

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator<=(const QLatin1StringView &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK13QLatin1StringRK10QByteArray',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QLatin1String) -> bool:
    """
    Calls Qt's 'bool operator>=(const QLatin1StringView &lhs, const
    QLatin1StringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator>=

    Parameters
    ----------

    rhs : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  bool operator>=(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK13QLatin1StringS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QChar)
  def __ge__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator>=(const QLatin1StringView &lhs, const QChar
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator>=

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator>=(const QLatin1StringView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK13QLatin1StringRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __ge__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator>=(const QLatin1StringView &lhs, const
    QStringView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator>=

    Parameters
    ----------

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator>=(const QLatin1StringView &lhs, const QStringView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK13QLatin1StringRK11QStringView',
        CuteMixin._valueOf(self), rhs,
    )

  @overload(QByteArrayView)
  def __ge__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator>=(const QLatin1StringView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator>=

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator>=(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK13QLatin1StringRK14QByteArrayView',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QByteArray)
  def __ge__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator>=(const QLatin1StringView &lhs, const
    QByteArray &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#operator>=

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator>=(const QLatin1StringView &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK13QLatin1StringRK10QByteArray',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @staticmethod
  def _latin1Of(text: Optional[str]) -> Optional[bytes]:
    """Gives a text as its bytes in Latin-1, or None for None. Written
    by hand, for '__init__'.

    Raises
    ------

    ValueError
      The text has a letter Latin-1 has not."""
    if text is None:
      return None
    try:
      return text.encode('latin-1')
    except UnicodeEncodeError as error:
      infoSpec = """A QLatin1String holds letters of Latin-1 alone, one
      byte each, and '%s' has the letter '%s', which Latin-1 has not."""
      info = infoSpec % (text, text[error.start])
      raise ValueError(' '.join(info.split())) from error

  def __add__(self, other: object) -> Any:
    """
    The text of both, 'one + other', which is a QString in C++, by the
    operators beside QString. Written by hand on 2026-12-26 (the ledger's
    P325).
    """
    if isinstance(other, QLatin1String):
      return QLatin1String.toString(self) + QLatin1String.toString(other)
    if isinstance(other, str):
      return QLatin1String.toString(self) + other
    return NotImplemented

  def __radd__(self, other: object) -> Any:
    """As '__add__', behind a text of Python."""
    if isinstance(other, str):
      return other + QLatin1String.toString(self)
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLatin1String::QLatin1String()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#QLatin1String
    """
    #  QLatin1String::QLatin1String()
    self._noteCreation(QLatin1String, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QLatin1StringC1Ev',
    ))

  @overload(str)
  @overload(NoneType)
  def __init__(self, s: Optional[str]) -> None:
    """
    Notes what was given, for Qt's 'QLatin1String::QLatin1String(const char
    *s)', which is called at the first use.

    Written by hand on 2026-12-14 (the ledger's P49): the text is handed
    as its bytes in Latin-1, one a letter, as the class reads them. It
    was handed in UTF-8, so a letter above 127 came back as two.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#QLatin1String

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text in Latin-1. None is passed on as
      no text.

    Raises
    ------

    ValueError
      The text has a letter Latin-1 has not.
    """
    held = QLatin1String._latin1Of(s)
    #  QLatin1String::QLatin1String(const char *s)
    self._noteCreation(QLatin1String, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QLatin1StringC1EPKc', held,
    ))

  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def __init__(self, f: Optional[str], l: Optional[str]) -> None:
    """
    Qt's 'QLatin1String::QLatin1String(const char *f, const char *l)',
    which Python does not call: Qt takes where the text begins and where
    it ends in one piece of memory, and two texts of Python are two
    pieces. Written by hand on 2026-12-14 (the ledger's P49): it handed
    Qt the two as one, and the view read whatever lay between them.
    Python says the same with 'QLatin1String(text)' or
    'QLatin1String(text, size)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#QLatin1String

    Raises
    ------

    NotImplementedError
      Always.
    """
    infoSpec = """'QLatin1String(f, l)' is not offered: Qt's
    'QLatin1String(const char *f, const char *l)' takes where a text
    begins and where it ends in one piece of memory, which two texts of
    Python are not. 'QLatin1String(text)' or 'QLatin1String(text, size)'
    says the same."""
    raise NotImplementedError(' '.join(infoSpec.split()))

  @overload(str, int)
  @overload(NoneType, int)
  def __init__(self, s: Optional[str], sz: int) -> None:
    """
    Notes what was given, for Qt's 'QLatin1String::QLatin1String(const char
    *s, qsizetype sz)', which is called at the first use.

    Written by hand on 2026-12-14 (the ledger's P49): the text is handed
    as its bytes in Latin-1, one a letter, so 'sz' counts letters, and a
    count the text has not is refused. It was handed in UTF-8, where a
    letter above 127 is two bytes, and any count was passed on.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#QLatin1String

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text in Latin-1. None is passed on as
      no text.

    sz : int
      How many letters of the text the view is of.

    Raises
    ------

    ValueError
      The text has a letter Latin-1 has not; or 'sz' is below 0, or
      above the number of letters of the text.
    """
    held = QLatin1String._latin1Of(s)
    if sz < 0 or sz > (0 if held is None else len(held)):
      infoSpec = """'sz' is the number of letters of the text the view
      is of, from 0 to %d here, but received %d."""
      info = infoSpec % (0 if held is None else len(held), sz)
      raise ValueError(' '.join(info.split()))
    #  QLatin1String::QLatin1String(const char *s, qsizetype sz)
    self._noteCreation(QLatin1String, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QLatin1StringC1EPKcx', held, sz,
    ))

  @overload(QByteArray)
  def __init__(self, s: QByteArray) -> None:
    """
    Calls Qt's 'QLatin1String::QLatin1String(const QByteArray &s)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#QLatin1String

    Parameters
    ----------

    s : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    from . import QByteArray
    #  The C++ object has the address of the bytes alone, so what they are
    #  in lives as long as this one: a copy, which shares the memory until
    #  the QByteArray is changed.
    held = QByteArray(s)
    #  QLatin1String::QLatin1String(const QByteArray &s)
    self._noteCreation(QLatin1String, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QLatin1StringC1ERK10QByteArray',
        self._valueOf(held),
    ))
    self._getUglySide()
    self.__kept_bytes__ = (held, s)

  @overload(QByteArrayView)
  def __init__(self, s: QByteArrayView) -> None:
    """
    Calls Qt's 'QLatin1String::QLatin1String(QByteArrayView s)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#QLatin1String

    Parameters
    ----------

    s : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  QLatin1String::QLatin1String(QByteArrayView s)
    self._noteCreation(QLatin1String, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QLatin1StringC1E14QByteArrayView',
        self._valueOf(s),
    ))
    self._getUglySide()
    #  The C++ object has the address of the bytes alone, so what they are
    #  in lives as long as this one.
    self.__kept_bytes__ = (s,)

  @overload(THIS)
  def __init__(self, other: QLatin1String) -> None:
    """
    Calls Qt's 'QLatin1String::QLatin1String(const QLatin1String &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#QLatin1String

    Parameters
    ----------

    other : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  QLatin1String::QLatin1String(const QLatin1String &other)
    self._noteCreation(QLatin1String, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QLatin1StringC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()
    #  It views what the other one does, and holds it.
    self.__kept_bytes__ = (other,)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _ofOwnMemory(self) -> QLatin1String:
    """Gives a view of a copy of the letters, which it keeps; see the same
    of QByteArrayView."""
    if not QLatin1String.size(self):
      return self
    return QLatin1String(QLatin1String.toString(self))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def slice(self, pos: int) -> Optional[QLatin1String]:
    """
    Calls Qt's 'QLatin1StringView &QLatin1String::slice(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    Optional[QLatin1String]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QLatin1StringView &QLatin1String::slice(qsizetype pos)
    self._checkPart(pos, 0, self.size())
    address = self.uglySide.call('ritual_ZN13QLatin1String5sliceEx', pos)
    return QLatin1String._cuteAt(address)

  @overload(int, int)
  def slice(self, pos: int, n: int) -> Optional[QLatin1String]:
    """
    Calls Qt's 'QLatin1StringView &QLatin1String::slice(qsizetype pos,
    qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    Optional[QLatin1String]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QLatin1StringView &QLatin1String::slice(qsizetype pos, qsizetype n)
    self._checkPart(pos, n, self.size())
    address = self.uglySide.call('ritual_ZN13QLatin1String5sliceExx', pos, n)
    return QLatin1String._cuteAt(address)

  @overload(int)
  def chop(self, n: int) -> None:
    """
    Calls Qt's 'void QLatin1String::chop(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#chop

    Parameters
    ----------

    n : int
      Passed on as it is.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  void QLatin1String::chop(qsizetype n)
    self._checkPart(0, n, self.size())
    self.uglySide.call('ritual_ZN13QLatin1String4chopEx', n)

  @overload(int)
  def truncate(self, n: int) -> None:
    """
    Calls Qt's 'void QLatin1String::truncate(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#truncate

    Parameters
    ----------

    n : int
      Passed on as it is.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  void QLatin1String::truncate(qsizetype n)
    self._checkPart(0, n, self.size())
    self.uglySide.call('ritual_ZN13QLatin1String8truncateEx', n)

  def arg(self, *args: object) -> str:
    """
    Gives the text of this view with its place markers, as '%1' and '%2',
    replaced by the texts given, as Qt's template 'QString
    QLatin1String::arg<Args...>(Args &&...args) const'. Written by hand:
    any number of arguments is taken, and a QAnyStringView is made of this
    view and of each of them, as Qt's template makes them unasked. The
    ritual written by hand for the 'arg' of QAnyStringView hands them to
    the function Qt's templates of 'arg' all hand them to,
    'QtPrivate::argToQString'.

    The arguments do not go by their place in the call: the first one
    replaces every marker of the lowest number in the text, the second
    one every marker of the next lowest, and so on. A marker no argument
    is left for stays as it is. Where more arguments are given than the
    text has numbers, Qt says so in a warning and uses the first ones.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#arg

    Parameters
    ----------

    *args : object
      The texts, each one of these:

      - a str, which is Qt's QString, or a QString, a QStringView or a
        QAnyStringView;
      - bytes or a bytearray, which are Qt's QByteArray, or a QByteArray
        or a QByteArrayView: read as UTF-8;
      - a QLatin1String, read as Latin-1;
      - one letter: a QChar, a QLatin1Char, a member of
        'QChar.SpecialCharacter', or one of cutienator's sized numbers
        'quint16', 'qint16' and 'quint8', which are C++'s 'ushort',
        'short' and 'uchar';
      - None, which is C++'s 'nullptr': the view of nothing, which puts
        nothing in the place of its markers.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    TypeError
      An argument is none of those, as an int or a float: C++ makes no
      QAnyStringView of a number, so give its text, as 'str(5)'. Nothing
      reaches C++ then.
    """
    from . import QAnyStringView
    return QAnyStringView._argToQStringDispatch(
        'QLatin1String::arg', self, args)

  @staticmethod
  def crbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QLatin1String::crbegin() const': gives
    'QLatin1String::const_reverse_iterator', which is
    'std::reverse_iterator<const char *>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QLatin1String.const_reverse_iterator', written inside QLatin1String as
    QCborArray.ConstIterator is inside QCborArray, reading by 'it[n]' and
    stepping by 'it += n', on rituals written by hand for 'operator[]',
    'operator+=', 'operator==' and 'base()' of std::reverse_iterator, in this
    class's ritual file; and its line in the table '__late_names__' of
    QtCore/__init__.py, which PackageGenerator writes, without which the
    class cannot be made. The ritual of this function,
    'ritual_ZNK13QLatin1String7crbeginEv', and the one removing what it
    gives, 'ritual_drop_QLatin1String__QLatin1String_const_reverse_iterator',
    are built already.
    """
    raise NotImplementedError(
        "'QLatin1String.crbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QLatin1String::crbegin() const' gives "
        "'std::reverse_iterator<const char *>', which has no cute class: "
        "Python goes through it backwards with reversed(x). A cute class "
        "'QLatin1String.const_reverse_iterator' would cover it, with its "
        "line in '__late_names__' of QtCore/__init__.py; see the docstring.")

  @staticmethod
  def crend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QLatin1String::crend() const': gives
    'QLatin1String::const_reverse_iterator', which is
    'std::reverse_iterator<const char *>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QLatin1String.const_reverse_iterator', written inside QLatin1String as
    QCborArray.ConstIterator is inside QCborArray, reading by 'it[n]' and
    stepping by 'it += n', on rituals written by hand for 'operator[]',
    'operator+=', 'operator==' and 'base()' of std::reverse_iterator, in this
    class's ritual file; and its line in the table '__late_names__' of
    QtCore/__init__.py, which PackageGenerator writes, without which the
    class cannot be made. The ritual of this function,
    'ritual_ZNK13QLatin1String5crendEv', and the one removing what it gives,
    'ritual_drop_QLatin1String__QLatin1String_const_reverse_iterator', are
    built already.
    """
    raise NotImplementedError(
        "'QLatin1String.crend' has no cute function yet. Qt's "
        "'const_reverse_iterator QLatin1String::crend() const' gives "
        "'std::reverse_iterator<const char *>', which has no cute class: "
        "Python goes through it backwards with reversed(x). A cute class "
        "'QLatin1String.const_reverse_iterator' would cover it, with its "
        "line in '__late_names__' of QtCore/__init__.py; see the docstring.")

  @staticmethod
  def rbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QLatin1String::rbegin() const': gives
    'QLatin1String::const_reverse_iterator', which is
    'std::reverse_iterator<const char *>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QLatin1String.const_reverse_iterator', written inside QLatin1String as
    QCborArray.ConstIterator is inside QCborArray, reading by 'it[n]' and
    stepping by 'it += n', on rituals written by hand for 'operator[]',
    'operator+=', 'operator==' and 'base()' of std::reverse_iterator, in this
    class's ritual file; and its line in the table '__late_names__' of
    QtCore/__init__.py, which PackageGenerator writes, without which the
    class cannot be made. The ritual of this function,
    'ritual_ZNK13QLatin1String6rbeginEv', and the one removing what it gives,
    'ritual_drop_QLatin1String__QLatin1String_const_reverse_iterator', are
    built already.
    """
    raise NotImplementedError(
        "'QLatin1String.rbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QLatin1String::rbegin() const' gives "
        "'std::reverse_iterator<const char *>', which has no cute class: "
        "Python goes through it backwards with reversed(x). A cute class "
        "'QLatin1String.const_reverse_iterator' would cover it, with its "
        "line in '__late_names__' of QtCore/__init__.py; see the docstring.")

  @staticmethod
  def rend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QLatin1String::rend() const': gives
    'QLatin1String::const_reverse_iterator', which is
    'std::reverse_iterator<const char *>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QLatin1String.const_reverse_iterator', written inside QLatin1String as
    QCborArray.ConstIterator is inside QCborArray, reading by 'it[n]' and
    stepping by 'it += n', on rituals written by hand for 'operator[]',
    'operator+=', 'operator==' and 'base()' of std::reverse_iterator, in this
    class's ritual file; and its line in the table '__late_names__' of
    QtCore/__init__.py, which PackageGenerator writes, without which the
    class cannot be made. The ritual of this function,
    'ritual_ZNK13QLatin1String4rendEv', and the one removing what it gives,
    'ritual_drop_QLatin1String__QLatin1String_const_reverse_iterator', are
    built already.
    """
    raise NotImplementedError(
        "'QLatin1String.rend' has no cute function yet. Qt's "
        "'const_reverse_iterator QLatin1String::rend() const' gives "
        "'std::reverse_iterator<const char *>', which has no cute class: "
        "Python goes through it backwards with reversed(x). A cute class "
        "'QLatin1String.const_reverse_iterator' would cover it, with its "
        "line in '__late_names__' of QtCore/__init__.py; see the docstring.")

  @overload(object)
  @overload(object, Qt.SplitBehavior)
  @overload(object, Qt.SplitBehavior, Qt.CaseSensitivity)
  def tokenize(
      self,
      needle: object,
      sb: Qt.SplitBehavior = Qt.SplitBehavior.KeepEmptyParts,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> List[QLatin1String]:
    """
    Splits this text at every place a separator stands, and gives the
    parts, as Qt's template 'auto QLatin1String::tokenize<Needle,
    Flags...>(Needle &&needle, Flags...flags) const'. Written by hand, in
    Python as Qt's own lines, on the cute functions 'indexOf' and 'sliced'
    of this class: the type of the separator is that of the value given,
    as C++ takes it from the argument, and the flags are those Qt's
    template takes, in either order.

    Qt's template gives a QStringTokenizer, a range of C++ that finds the
    next part when it is asked for it. That is a class template, which has
    no cute class, and what Python has for a range is a list: every part
    is found at this call, by the lines Qt's QStringTokenizer finds them
    one at a time by, and the list of them is given.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#tokenize

    Parameters
    ----------

    needle : object
      The separator: a str, which is Qt's QString, a QString, a QStringView
      or a QLatin1String, or one letter, a QChar or a QLatin1Char. An
      empty one splits the text into its letters, with an empty part
      before and after them.

    sb : Qt.SplitBehavior
      Whether empty parts are given as well. May be left out, as in Qt: it
      is then Qt.SplitBehavior.KeepEmptyParts.

    cs : Qt.CaseSensitivity
      Whether the separator is found only in the case it is written in.
      May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    List[QLatin1String]
      The parts in their order, each a new cute QLatin1String around the
      copy Qt gave back, which Python owns. Each reads the letters of this
      one, and keeps it while it is held.

    Raises
    ------

    TypeError
      'needle' is none of those, as bytes or a number: Qt's template has
      no view for it, and C++ refuses it.
    """
    #  The signature takes any object for the separator, and its type is
    #  read in '_findTokenNeedle': with one signature for a str, worktoy
    #  makes a str of bytes to fit the call, and Qt's template refuses
    #  bytes.
    needle, needleSize = QLatin1String._findTokenNeedle(needle)
    skips = bool(sb.value & Qt.SplitBehavior.SkipEmptyParts.value)
    tokens = []
    #  From here on as Qt's 'QStringTokenizerBase::next', with the names
    #  of its 'tokenizer_state'.
    start, extra = 0, 0
    while True:
      end = self.indexOf(needle, start + extra, cs)
      if end >= 0:
        #  A separator is found: the part before it.
        token = self.sliced(start, end - start)
        start = end + needleSize
        extra = 0 if needleSize else 1
      else:
        #  No separator is left: the last part.
        token = self.sliced(start)
      if not (skips and token.isEmpty()):
        token.__kept_bytes__ = (self,)
        tokens.append(token)
      if end < 0:
        return tokens

  @overload(object, Qt.CaseSensitivity)
  @overload(object, Qt.CaseSensitivity, Qt.SplitBehavior)
  def tokenize(
      self,
      needle: object,
      cs: Qt.CaseSensitivity,
      sb: Qt.SplitBehavior = Qt.SplitBehavior.KeepEmptyParts,
  ) -> List[QLatin1String]:
    """
    Splits this text at every place a separator stands, with the two flags
    in the other order, which Qt's template 'auto
    QLatin1String::tokenize<Needle, Flags...>(Needle &&needle,
    Flags...flags) const' takes as well. Written by hand, on the form with
    'sb' first; see there.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1string.html#tokenize

    Parameters
    ----------

    needle : object
      The separator, as the form with 'sb' first takes it.

    cs : Qt.CaseSensitivity
      Whether the separator is found only in the case it is written in.

    sb : Qt.SplitBehavior
      Whether empty parts are given as well. May be left out, as in Qt: it
      is then Qt.SplitBehavior.KeepEmptyParts.

    Returns
    -------

    List[QLatin1String]
      The parts in their order, as the form with 'sb' first gives them.
    """
    return self.tokenize(needle, sb, cs)

  @staticmethod
  def _findTokenNeedle(needle: object) -> Tuple[Any, int]:
    """Gives the separator 'tokenize' was handed as the view Qt's
    QStringTokenizer makes of it ('QtPrivate::Tok::ViewFor'), in the form
    the cute 'indexOf' of this class takes that view in, and its size in
    letters, as Qt's 'QtPrivate::Tok::tokenSize' gives it: a str for a
    QStringView, which Qt makes of a QString too; a QLatin1String; or a
    QChar, of the size 1, which Qt makes of a QLatin1Char too. Written by
    hand.

    Raises
    ------

    TypeError
      Qt's template has no view for the type of 'needle'.
    """
    from . import QChar, QLatin1Char, QString, QStringView
    if isinstance(needle, QStringView):
      needle = needle.toString()
    elif isinstance(needle, QString):
      needle = needle.sliced(0)
    if isinstance(needle, str):
      #  The size is in letters of two bytes, as a QString counts them.
      letters = needle.encode(Rituals.__text_encoding__, 'surrogatepass')
      return needle, len(letters) // 2
    if isinstance(needle, QLatin1String):
      return needle, needle.size()
    if isinstance(needle, QChar):
      return needle, 1
    if isinstance(needle, QLatin1Char):
      return QChar(needle.unicode(), 0), 1
    infoSpec = """Qt's 'QLatin1String::tokenize' takes a separator that is
    a text of two bytes a letter or of Latin-1, or one letter: a str, a
    QString, a QStringView, a QLatin1String, a QChar or a QLatin1Char;
    not a '%s'."""
    raise TypeError(' '.join((infoSpec % type(needle).__name__).split()))
