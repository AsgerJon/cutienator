"""
QByteArrayView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbytearrayview.h, Qt 6.12.0. Changes made here are lost, save
#  '__reversed__', 'crbegin', 'crend', 'rbegin', 'rend', written by hand on
#  2026-12-05 (the docstrings of the last four again on 2026-12-12),
#  'fromArray', written by hand on 2026-12-06, '__bytes__', '__init__',
#  written by hand on 2026-12-07, and '_viewOf', written by hand on
#  2026-12-15, and '__eq__', '__ne__', '__lt__', '__gt__', '__le__',
#  '__ge__', written by hand on 2026-12-17, and 'at', '__getitem__',
#  '__len__', '__iter__', '__reversed__', written by hand on 2026-12-17, and
#  'front', 'back', 'first', 'last', 'sliced', 'slice', 'chopped', 'chop',
#  'truncate', '__getitem__', 'left', 'right', 'mid', 'trimmed', written by
#  hand on 2026-12-17, and 'toShort', 'toUShort', 'toInt', 'toUInt',
#  'toLong', 'toULong', 'toLongLong', 'toULongLong', written by hand on
#  2026-12-18, and 'startsWith', 'endsWith', 'indexOf', 'contains',
#  'lastIndexOf', 'count', written by hand on 2026-12-22, and '__init__',
#  '_ofOwnMemory', '_viewOf', written by hand on 2026-12-25, and '__init__',
#  '_ofOwnMemory', '_viewOf', written by hand on 2026-12-25, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT, char
from ..occult import Rituals
from . import QList, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Never, Optional, Tuple, Union

  from . import QByteArray, QChar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']


class QByteArrayView(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QByteArrayView: a plain Python object standing in
  front of one C++ QByteArrayView.

  C++ hands a QByteArrayView around as a copy, so every C++ QByteArrayView
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QByteArrayView that has a ritual and that Python can
  call so far, 54 names in all: 'toByteArray', 'maxSize', 'size', 'data',
  'constData', '__getitem__', 'at', 'first', 'last', 'sliced', 'slice',
  'chopped', 'left', 'right', 'mid', 'truncate', 'chop', 'trimmed',
  'toShort', 'toUShort', 'toInt', 'toUInt', 'toLong', 'toULong',
  'toLongLong', 'toULongLong', 'toFloat', 'toDouble', 'startsWith',
  'endsWith', 'indexOf', 'contains', 'lastIndexOf', 'count', 'compare',
  'isValidUtf8', 'begin', 'end', 'cbegin', 'cend', 'empty', 'front', 'back',
  'max_size', 'isNull', 'isEmpty', 'length', '__eq__', '__ne__', '__lt__',
  '__gt__', '__le__', '__ge__', '__bytes__'. It can be made from Python, in 3
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QByteArrayView::QByteArrayView(std::nullptr_t a0)': takes in Python
    what 'QByteArrayView::QByteArrayView()' takes.
  - Qt's 'const_reverse_iterator QByteArrayView::rbegin() const': gives an
    iterator of C++, 'QByteArrayView::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QByteArrayView::rend() const': gives an
    iterator of C++, 'QByteArrayView::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QByteArrayView::crbegin() const': gives an
    iterator of C++, 'QByteArrayView::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QByteArrayView::crend() const': gives an
    iterator of C++, 'QByteArrayView::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'bool operator==(const char &lhs, const QByteArrayView &rhs)': takes
    in Python what 'bool operator==(const QByteArrayView &lhs, const char
    &rhs)' takes.
  - Qt's 'bool operator!=(const char &lhs, const QByteArrayView &rhs)': takes
    in Python what 'bool operator!=(const QByteArrayView &lhs, const char
    &rhs)' takes.
  - Qt's 'bool operator<(const char &lhs, const QByteArrayView &rhs)': takes
    in Python what 'bool operator>(const QByteArrayView &lhs, const char
    &rhs)' takes.
  - Qt's 'bool operator>(const char &lhs, const QByteArrayView &rhs)': takes
    in Python what 'bool operator<(const QByteArrayView &lhs, const char
    &rhs)' takes.
  - Qt's 'bool operator<=(const char &lhs, const QByteArrayView &rhs)': takes
    in Python what 'bool operator>=(const QByteArrayView &lhs, const char
    &rhs)' takes.
  - Qt's 'bool operator>=(const char &lhs, const QByteArrayView &rhs)': takes
    in Python what 'bool operator<=(const QByteArrayView &lhs, const char
    &rhs)' takes.
  - Qt's 'bool operator==(const QChar &lhs, const QByteArrayView &rhs)':
    takes in Python what 'bool operator==(const QByteArrayView &lhs, const
    QChar &rhs)' takes.
  - Qt's 'bool operator!=(const QChar &lhs, const QByteArrayView &rhs)':
    takes in Python what 'bool operator!=(const QByteArrayView &lhs, const
    QChar &rhs)' takes.
  - Qt's 'bool operator<(const QChar &lhs, const QByteArrayView &rhs)': takes
    in Python what 'bool operator>(const QByteArrayView &lhs, const QChar
    &rhs)' takes.
  - Qt's 'bool operator>(const QChar &lhs, const QByteArrayView &rhs)': takes
    in Python what 'bool operator<(const QByteArrayView &lhs, const QChar
    &rhs)' takes.
  - Qt's 'bool operator<=(const QChar &lhs, const QByteArrayView &rhs)':
    takes in Python what 'bool operator>=(const QByteArrayView &lhs, const
    QChar &rhs)' takes.
  - Qt's 'bool operator>=(const QChar &lhs, const QByteArrayView &rhs)':
    takes in Python what 'bool operator<=(const QByteArrayView &lhs, const
    QChar &rhs)' takes.
  - Qt's 'bool operator==(const char16_t &lhs, const QByteArrayView &rhs)':
    takes in Python what 'bool operator==(const QByteArrayView &lhs, const
    char16_t &rhs)' takes.
  - Qt's 'bool operator!=(const char16_t &lhs, const QByteArrayView &rhs)':
    takes in Python what 'bool operator!=(const QByteArrayView &lhs, const
    char16_t &rhs)' takes.
  - Qt's 'bool operator<(const char16_t &lhs, const QByteArrayView &rhs)':
    takes in Python what 'bool operator>(const QByteArrayView &lhs, const
    char16_t &rhs)' takes.
  - Qt's 'bool operator>(const char16_t &lhs, const QByteArrayView &rhs)':
    takes in Python what 'bool operator<(const QByteArrayView &lhs, const
    char16_t &rhs)' takes.
  - Qt's 'bool operator<=(const char16_t &lhs, const QByteArrayView &rhs)':
    takes in Python what 'bool operator>=(const QByteArrayView &lhs, const
    char16_t &rhs)' takes.
  - Qt's 'bool operator>=(const char16_t &lhs, const QByteArrayView &rhs)':
    takes in Python what 'bool operator<=(const QByteArrayView &lhs, const
    char16_t &rhs)' takes.
  - Qt's 'QByteArrayView::~QByteArrayView()': the destructor: Python removes
    its C++ QByteArrayView by it, and has no other use for it.

  What has no ritual
  ------------------

  10 of the 123 functions Qt declares: 10 a template.

  What to expect
  --------------

  - The C++ QByteArrayView is created at the first use, not by
    'QByteArrayView(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QByteArrayView back gives a copy the ritual made for
    Python, in a new cute QByteArrayView.
  - Each name of Qt's QByteArrayView that has no cute function yet,
    'crbegin', 'crend', 'rbegin', 'rend', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's template taking an array of a size C++ knows as it compiles,
    'fromArray', is written by hand: the array is memory of Python holding
    single bytes, and the size its length, as 'fromArray(b"abc")'. It is
    Qt's own line in Python, on the ritual of Qt's template constructor
    taking an address and a length, and has no ritual of its own. The view
    holds the memory for as long as it lives.
  - Qt's conversion operator 'operator std::string_view()', which C++
    calls by itself wherever a std::string_view is taken, is '__bytes__',
    written by hand: 'bytes(view)' gives a copy of every byte the view
    reads, zero bytes too.
  - 'QByteArrayView(id128)' makes a view of the 16 bytes of a
    QUuid.Id128Bytes, by Qt's 'QUuid::Id128Bytes::operator
    QByteArrayView()', written by hand. Qt declares that operator
    'explicit', so a cute function taking a QByteArrayView takes no
    Id128Bytes, as in C++. The view keeps the Id128Bytes as long as it
    lives.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def maxSize() -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::maxSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#maxSize
    """
    #  qsizetype QByteArrayView::maxSize()
    return Rituals.callFrom('QtCore', 'ritual_ZN14QByteArrayView7maxSizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QByteArrayView'

  #  Qt's '~QByteArrayView()'. Naming it makes this a value class: Python
  #  owns every C++ QByteArrayView behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QByteArrayViewD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toByteArray(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArrayView::toByteArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toByteArray

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArrayView::toByteArray() const
    address = self.uglySide.call('ritual_ZNK14QByteArrayView11toByteArrayEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#size
    """
    #  qsizetype QByteArrayView::size() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView4sizeEv')

  def data(self) -> Optional[int]:
    """
    Calls Qt's 'const_pointer QByteArrayView::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#data

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QByteArrayView::const_pointer', as a
      number; None when Qt gave back no address.
    """
    #  const_pointer QByteArrayView::data() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView4dataEv')

  def constData(self) -> Optional[int]:
    """
    Calls Qt's 'const_pointer QByteArrayView::constData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#constData

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QByteArrayView::const_pointer', as a
      number; None when Qt gave back no address.
    """
    #  const_pointer QByteArrayView::constData() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView9constDataEv')

  @overload(int)
  def at(self, n: int) -> str:
    """
    Calls Qt's 'char QByteArrayView::at(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#at

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own.
    """
    #  char QByteArrayView::at(qsizetype n) const
    n = self._placeAt(n, self.size())
    letter = self.uglySide.call('ritual_ZNK14QByteArrayView2atEx', n)
    return letter.decode('latin-1')

  @overload(int)
  def first(self, n: int) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QByteArrayView::first(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#first

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The view has no such piece. Qt itself does not look.
    """
    #  QByteArrayView QByteArrayView::first(qsizetype n) const
    self._checkPart(0, n, self.size())
    address = self.uglySide.call('ritual_ZNK14QByteArrayView5firstEx', n)
    #  It views what this one does, and holds it.
    piece = QByteArrayView._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload()
  def first(self) -> str:
    """
    Calls Qt's 'char QByteArrayView::first() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#first

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.

    Raises
    ------

    IndexError
      There is none, as the view is empty. Qt itself does not look.
    """
    #  char QByteArrayView::first() const
    self._placeAt(0, self.size())
    letter = self.uglySide.call('ritual_ZNK14QByteArrayView5firstEv')
    return letter.decode('latin-1')

  @overload(int)
  def last(self, n: int) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QByteArrayView::last(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#last

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The view has no such piece. Qt itself does not look.
    """
    #  QByteArrayView QByteArrayView::last(qsizetype n) const
    self._checkPart(0, n, self.size())
    address = self.uglySide.call('ritual_ZNK14QByteArrayView4lastEx', n)
    #  It views what this one does, and holds it.
    piece = QByteArrayView._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload()
  def last(self) -> str:
    """
    Calls Qt's 'char QByteArrayView::last() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#last

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.

    Raises
    ------

    IndexError
      There is none, as the view is empty. Qt itself does not look.
    """
    #  char QByteArrayView::last() const
    self._placeAt(0, self.size())
    letter = self.uglySide.call('ritual_ZNK14QByteArrayView4lastEv')
    return letter.decode('latin-1')

  @overload(int)
  def sliced(self, pos: int) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QByteArrayView::sliced(qsizetype pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The view has no such piece. Qt itself does not look.
    """
    #  QByteArrayView QByteArrayView::sliced(qsizetype pos) const
    self._checkPart(pos, 0, self.size())
    address = self.uglySide.call('ritual_ZNK14QByteArrayView6slicedEx', pos)
    #  It views what this one does, and holds it.
    piece = QByteArrayView._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload(int, int)
  def sliced(self, pos: int, n: int) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QByteArrayView::sliced(qsizetype pos,
    qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The view has no such piece. Qt itself does not look.
    """
    #  QByteArrayView QByteArrayView::sliced(qsizetype pos, qsizetype n)
    #      const
    self._checkPart(pos, n, self.size())
    address = self.uglySide.call(
        'ritual_ZNK14QByteArrayView6slicedExx', pos, n,
    )
    #  It views what this one does, and holds it.
    piece = QByteArrayView._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload(int)
  def chopped(self, len: int) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QByteArrayView::chopped(qsizetype len) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#chopped

    Parameters
    ----------

    len : int
      Passed on as it is.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The view has no such piece. Qt itself does not look.
    """
    #  QByteArrayView QByteArrayView::chopped(qsizetype len) const
    self._checkPart(0, len, self.size())
    address = self.uglySide.call('ritual_ZNK14QByteArrayView7choppedEx', len)
    #  It views what this one does, and holds it.
    piece = QByteArrayView._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload(int)
  def left(self, n: int) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QByteArrayView::left(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#left

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayView QByteArrayView::left(qsizetype n) const
    address = self.uglySide.call('ritual_ZNK14QByteArrayView4leftEx', n)
    #  It views what this one does, and holds it.
    piece = QByteArrayView._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload(int)
  def right(self, n: int) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QByteArrayView::right(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#right

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayView QByteArrayView::right(qsizetype n) const
    address = self.uglySide.call('ritual_ZNK14QByteArrayView5rightEx', n)
    #  It views what this one does, and holds it.
    piece = QByteArrayView._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload(int)
  @overload(int, int)
  def mid(self, pos: int, n: int = -1) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QByteArrayView::mid(qsizetype pos, qsizetype
    n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#mid

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayView QByteArrayView::mid(qsizetype pos, qsizetype n) const
    address = self.uglySide.call('ritual_ZNK14QByteArrayView3midExx', pos, n)
    #  It views what this one does, and holds it.
    piece = QByteArrayView._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  def trimmed(self) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QByteArrayView::trimmed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#trimmed

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayView QByteArrayView::trimmed() const
    address = self.uglySide.call('ritual_ZNK14QByteArrayView7trimmedEv')
    #  It views what this one does, and holds it.
    piece = QByteArrayView._cuteOwning(address)
    piece.__kept_bytes__ = (self,)
    return piece

  @overload()
  @overload(int)
  def toShort(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'short QByteArrayView::toShort(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toShort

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
    #  short QByteArrayView::toShort(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArrayView::toShort')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK14QByteArrayView7toShortEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toUShort(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'ushort QByteArrayView::toUShort(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toUShort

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
    #  ushort QByteArrayView::toUShort(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArrayView::toUShort')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK14QByteArrayView8toUShortEPbi',
        ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toInt(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QByteArrayView::toInt(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toInt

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
    #  int QByteArrayView::toInt(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArrayView::toInt')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK14QByteArrayView5toIntEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toUInt(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'uint QByteArrayView::toUInt(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toUInt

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
    #  uint QByteArrayView::toUInt(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArrayView::toUInt')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK14QByteArrayView6toUIntEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'long QByteArrayView::toLong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toLong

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
    #  long QByteArrayView::toLong(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArrayView::toLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK14QByteArrayView6toLongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toULong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'ulong QByteArrayView::toULong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toULong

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
    #  ulong QByteArrayView::toULong(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArrayView::toULong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK14QByteArrayView7toULongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toLongLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'qlonglong QByteArrayView::toLongLong(bool *ok, int base)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toLongLong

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
    #  qlonglong QByteArrayView::toLongLong(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArrayView::toLongLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK14QByteArrayView10toLongLongEPbi',
        ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toULongLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'qulonglong QByteArrayView::toULongLong(bool *ok, int base)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toULongLong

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
    #  qulonglong QByteArrayView::toULongLong(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArrayView::toULongLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK14QByteArrayView11toULongLongEPbi',
        ctypes.addressof(ok), base,
    )
    return given, ok.value

  def toFloat(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'float QByteArrayView::toFloat(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toFloat

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  float QByteArrayView::toFloat(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK14QByteArrayView7toFloatEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toDouble(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'double QByteArrayView::toDouble(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#toDouble

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  double QByteArrayView::toDouble(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK14QByteArrayView8toDoubleEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  @overload(THIS)
  def startsWith(self, other: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QByteArrayView::startsWith(QByteArrayView other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#startsWith

    Parameters
    ----------

    other : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QByteArrayView::startsWith(QByteArrayView other) const
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView10startsWithES_', self._valueOf(other),
    )

  @overload(char)
  def startsWith(self, c: Union[str, int, bytes]) -> bool:
    """
    Calls Qt's 'bool QByteArrayView::startsWith(char c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#startsWith

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.
    """
    #  bool QByteArrayView::startsWith(char c) const
    c = char.byteOf('c', c)
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView10startsWithEc', c,
    )

  @overload(THIS)
  def endsWith(self, other: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QByteArrayView::endsWith(QByteArrayView other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#endsWith

    Parameters
    ----------

    other : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QByteArrayView::endsWith(QByteArrayView other) const
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView8endsWithES_', self._valueOf(other),
    )

  @overload(char)
  def endsWith(self, c: Union[str, int, bytes]) -> bool:
    """
    Calls Qt's 'bool QByteArrayView::endsWith(char c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#endsWith

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.
    """
    #  bool QByteArrayView::endsWith(char c) const
    c = char.byteOf('c', c)
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView8endsWithEc', c,
    )

  @overload(THIS)
  @overload(THIS, int)
  def indexOf(self, a: QByteArrayView, from_: int = 0) -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::indexOf(QByteArrayView a, qsizetype
    from) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#indexOf

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qsizetype QByteArrayView::indexOf(QByteArrayView a, qsizetype from)
    #      const
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView7indexOfES_x', self._valueOf(a), from_,
    )

  @overload(char)
  @overload(char, int)
  def indexOf(self, ch: Union[str, int, bytes], from_: int = 0) -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::indexOf(char ch, qsizetype from)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#indexOf

    Parameters
    ----------

    ch : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qsizetype QByteArrayView::indexOf(char ch, qsizetype from) const
    ch = char.byteOf('ch', ch)
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView7indexOfEcx', ch, from_,
    )

  @overload(THIS)
  def contains(self, a: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QByteArrayView::contains(QByteArrayView a) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#contains

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QByteArrayView::contains(QByteArrayView a) const
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView8containsES_', self._valueOf(a),
    )

  @overload(char)
  def contains(self, c: Union[str, int, bytes]) -> bool:
    """
    Calls Qt's 'bool QByteArrayView::contains(char c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#contains

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.
    """
    #  bool QByteArrayView::contains(char c) const
    c = char.byteOf('c', c)
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView8containsEc', c,
    )

  @overload(THIS)
  def lastIndexOf(self, a: QByteArrayView) -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::lastIndexOf(QByteArrayView a)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#lastIndexOf

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  qsizetype QByteArrayView::lastIndexOf(QByteArrayView a) const
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView11lastIndexOfES_', self._valueOf(a),
    )

  @overload(THIS, int)
  def lastIndexOf(self, a: QByteArrayView, from_: int) -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::lastIndexOf(QByteArrayView a,
    qsizetype from) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#lastIndexOf

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    from_ : int
      Passed on as it is.
    """
    #  qsizetype QByteArrayView::lastIndexOf(QByteArrayView a, qsizetype
    #      from) const
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView11lastIndexOfES_x',
        self._valueOf(a), from_,
    )

  @overload(char)
  @overload(char, int)
  def lastIndexOf(self, ch: Union[str, int, bytes], from_: int = -1) -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::lastIndexOf(char ch, qsizetype
    from) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#lastIndexOf

    Parameters
    ----------

    ch : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  qsizetype QByteArrayView::lastIndexOf(char ch, qsizetype from) const
    ch = char.byteOf('ch', ch)
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView11lastIndexOfEcx',
        ch, from_,
    )

  @overload(THIS)
  def count(self, a: QByteArrayView) -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::count(QByteArrayView a) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#count

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  qsizetype QByteArrayView::count(QByteArrayView a) const
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView5countES_', self._valueOf(a),
    )

  @overload(char)
  def count(self, ch: Union[str, int, bytes]) -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::count(char ch) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#count

    Parameters
    ----------

    ch : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.
    """
    #  qsizetype QByteArrayView::count(char ch) const
    ch = char.byteOf('ch', ch)
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView5countEc', ch,
    )

  @overload(THIS)
  def compare(self, a: QByteArrayView) -> int:
    """
    Calls Qt's 'int QByteArrayView::compare(QByteArrayView a) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#compare

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  int QByteArrayView::compare(QByteArrayView a) const
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView7compareES_', self._valueOf(a),
    )

  @overload(THIS, Qt.CaseSensitivity)
  def compare(self, a: QByteArrayView, a1: Qt.CaseSensitivity) -> int:
    """
    Calls Qt's 'int QByteArrayView::compare(QByteArrayView a,
    Qt::CaseSensitivity a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#compare

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    a1 : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  int QByteArrayView::compare(QByteArrayView a, Qt::CaseSensitivity a1)
    #      const
    return self.uglySide.call(
        'ritual_ZNK14QByteArrayView7compareES_N2Qt15CaseSensitivityE',
        self._valueOf(a), a1.value,
    )

  def isValidUtf8(self) -> bool:
    """
    Calls Qt's 'bool QByteArrayView::isValidUtf8() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#isValidUtf8
    """
    #  bool QByteArrayView::isValidUtf8() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView11isValidUtf8Ev')

  def begin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QByteArrayView::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#begin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QByteArrayView::const_iterator', as a
      number; None when Qt gave back no address.
    """
    #  const_iterator QByteArrayView::begin() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView5beginEv')

  def end(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QByteArrayView::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#end

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QByteArrayView::const_iterator', as a
      number; None when Qt gave back no address.
    """
    #  const_iterator QByteArrayView::end() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView3endEv')

  def cbegin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QByteArrayView::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#cbegin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QByteArrayView::const_iterator', as a
      number; None when Qt gave back no address.
    """
    #  const_iterator QByteArrayView::cbegin() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView6cbeginEv')

  def cend(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QByteArrayView::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#cend

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QByteArrayView::const_iterator', as a
      number; None when Qt gave back no address.
    """
    #  const_iterator QByteArrayView::cend() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView4cendEv')

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QByteArrayView::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#empty
    """
    #  bool QByteArrayView::empty() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView5emptyEv')

  def front(self) -> str:
    """
    Calls Qt's 'char QByteArrayView::front() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#front

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.

    Raises
    ------

    IndexError
      There is none, as the view is empty. Qt itself does not look.
    """
    #  char QByteArrayView::front() const
    self._placeAt(0, self.size())
    letter = self.uglySide.call('ritual_ZNK14QByteArrayView5frontEv')
    return letter.decode('latin-1')

  def back(self) -> str:
    """
    Calls Qt's 'char QByteArrayView::back() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#back

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.

    Raises
    ------

    IndexError
      There is none, as the view is empty. Qt itself does not look.
    """
    #  char QByteArrayView::back() const
    self._placeAt(0, self.size())
    letter = self.uglySide.call('ritual_ZNK14QByteArrayView4backEv')
    return letter.decode('latin-1')

  def max_size(self) -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::max_size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#max_size
    """
    #  qsizetype QByteArrayView::max_size() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView8max_sizeEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QByteArrayView::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#isNull
    """
    #  bool QByteArrayView::isNull() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView6isNullEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QByteArrayView::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#isEmpty
    """
    #  bool QByteArrayView::isEmpty() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView7isEmptyEv')

  def length(self) -> int:
    """
    Calls Qt's 'qsizetype QByteArrayView::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#length
    """
    #  qsizetype QByteArrayView::length() const
    return self.uglySide.call('ritual_ZNK14QByteArrayView6lengthEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QByteArrayView:
    """
    Gives a new QByteArrayView made by Qt's copy constructor: a C++
    QByteArrayView of its own, which Python owns, holding what this one
    holds.
    """
    return QByteArrayView(self)

  def __deepcopy__(self, memo: dict) -> QByteArrayView:
    """As '__copy__': C++ copies a QByteArrayView whole."""
    return QByteArrayView(self)

  def __bytes__(self) -> bytes:
    """
    Gives a copy of every byte the view reads, zero bytes too, as Python's
    'bytes', as 'bytes(QByteArrayView.fromArray(b"a\\0b"))' gives b'a\\0b':
    Qt's 'std::string_view QByteArrayView::operator basic_string_view()
    const', which C++ calls by itself wherever a std::string_view is
    taken. Written by hand: the ritual of the operator gives the C++
    std::string_view, two rituals written by hand say where its bytes
    begin and how many there are, Python copies them, and the
    std::string_view is removed again.

    Qt's own words:
    https://doc.qt.io/qt-6/qbytearrayview.html#operator-std-string_view

    Returns
    -------

    bytes
      The bytes, b'' for an empty or a null view.
    """
    #  std::string_view QByteArrayView::operator basic_string_view() const
    view = self.uglySide.call(
        'ritual_ZNK14QByteArrayViewcvSt17basic_string_viewIcSt11char_'
        'traitsIcEEEv')
    try:
      size = Rituals.callFrom(
          'QtCore', 'ritual_cute_byte_array_view_std_string_view_size', view)
      if not size:
        return b''
      data = Rituals.callFrom(
          'QtCore', 'ritual_cute_byte_array_view_std_string_view_data', view)
      #  Not 'ctypes.string_at', which takes the size as a C 'int' and
      #  cuts a size of 2 GiB and more without a word.
      return (ctypes.c_char * size).from_address(data).raw
    finally:
      Rituals.callFrom(
          'QtCore', 'ritual_drop_QByteArrayView__std_string_view', view)

  def __iter__(self) -> Iterator[str]:
    """
    Gives each element in turn, as 'at' gives it, from the first up to the
    count 'size' gives. Qt goes through them by 'begin()' and 'end()', whose
    iterators have no cute class: this stands in for them. The bytes are read
    at once, as the loop begins. Written by hand.
    """
    return iter(bytes(self).decode('latin-1'))

  def __reversed__(self) -> Iterator[str]:
    """
    Gives each element in turn, as 'at' gives it, from the last down to the
    first. Qt goes through them backwards by 'rbegin()' and 'rend()', whose
    iterators have no cute class: this stands in for them.
    """
    return reversed(bytes(self).decode('latin-1'))

  @overload(int)
  def __getitem__(self, n: int) -> str:
    """
    Calls Qt's 'char QByteArrayView::operator[](qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator[]

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own. A
      negative one is counted from the end, as in a list of Python.
    """
    #  char QByteArrayView::operator[](qsizetype n) const
    n = self._placeFromEnd(n, self.size())
    letter = self.uglySide.call('ritual_ZNK14QByteArrayViewixEx', n)
    return letter.decode('latin-1')

  @overload(slice)
  def __getitem__(self, index: slice) -> QByteArrayView:
    """
    Gives a piece, as 'view[1:3]': a view of it, as 'sliced' does.
    By hand.

    Raises
    ------

    ValueError
      A step other than one, as in 'view[::2]': a view is one piece of
      what it views.
    """
    places = range(*index.indices(self.size()))
    if places.step != 1:
      infoSpec = """A 'QByteArrayView' is one piece of what it views, and
      gives none with a step of %d."""
      raise ValueError(' '.join((infoSpec % places.step).split()))
    return self.sliced(places.start, len(places))

  def __len__(self) -> int:
    """Gives how many bytes it views, as 'size()'. Written by hand."""
    return self.size()

  @overload(THIS)
  def __eq__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator==(const QByteArrayView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator==

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator==(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __eq__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator==(const
    QByteArrayView &lhs, const char *const &rhs)'. Written by hand on
    2026-12-17: a str of one letter alone was taken, any other raised
    ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator==

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    from . import QByteArray
    held = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    other = QByteArrayView(held)
    # bool operator==(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __eq__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator==(const QByteArrayView &lhs, const QChar
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator==

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator==(const QByteArrayView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK14QByteArrayViewRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __eq__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator==(const QByteArrayView &lhs, const char16_t
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator==

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator==(const QByteArrayView &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK14QByteArrayViewRKDs',
        CuteMixin._valueOf(self), rhs,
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
  def __ne__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator!=(const QByteArrayView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator!=

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator!=(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __ne__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator!=(const
    QByteArrayView &lhs, const char *const &rhs)'. Written by hand on
    2026-12-17: a str of one letter alone was taken, any other raised
    ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator!=

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    from . import QByteArray
    held = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    other = QByteArrayView(held)
    # bool operator!=(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __ne__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator!=(const QByteArrayView &lhs, const QChar
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator!=

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator!=(const QByteArrayView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK14QByteArrayViewRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __ne__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator!=(const QByteArrayView &lhs, const char16_t
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator!=

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator!=(const QByteArrayView &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK14QByteArrayViewRKDs',
        CuteMixin._valueOf(self), rhs,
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
  def __lt__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator<(const QByteArrayView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator<

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator<(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __lt__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator<(const
    QByteArrayView &lhs, const char *const &rhs)'. Written by hand on
    2026-12-17: a str of one letter alone was taken, any other raised
    ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator<

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    from . import QByteArray
    held = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    other = QByteArrayView(held)
    # bool operator<(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __lt__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator<(const QByteArrayView &lhs, const QChar &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator<

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator<(const QByteArrayView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK14QByteArrayViewRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __lt__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator<(const QByteArrayView &lhs, const char16_t
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator<

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator<(const QByteArrayView &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK14QByteArrayViewRKDs',
        CuteMixin._valueOf(self), rhs,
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
  def __gt__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator>(const QByteArrayView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator>

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator>(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __gt__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator>(const
    QByteArrayView &lhs, const char *const &rhs)'. Written by hand on
    2026-12-17: a str of one letter alone was taken, any other raised
    ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator>

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    from . import QByteArray
    held = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    other = QByteArrayView(held)
    # bool operator>(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __gt__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator>(const QByteArrayView &lhs, const QChar &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator>

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator>(const QByteArrayView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK14QByteArrayViewRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __gt__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator>(const QByteArrayView &lhs, const char16_t
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator>

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator>(const QByteArrayView &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK14QByteArrayViewRKDs',
        CuteMixin._valueOf(self), rhs,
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
  def __le__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator<=(const QByteArrayView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator<=

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator<=(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __le__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator<=(const
    QByteArrayView &lhs, const char *const &rhs)'. Written by hand on
    2026-12-17: a str of one letter alone was taken, any other raised
    ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator<=

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    from . import QByteArray
    held = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    other = QByteArrayView(held)
    # bool operator<=(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __le__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator<=(const QByteArrayView &lhs, const QChar
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator<=

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator<=(const QByteArrayView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK14QByteArrayViewRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __le__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator<=(const QByteArrayView &lhs, const char16_t
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator<=

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator<=(const QByteArrayView &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK14QByteArrayViewRKDs',
        CuteMixin._valueOf(self), rhs,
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
  def __ge__(self, rhs: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool operator>=(const QByteArrayView &lhs, const
    QByteArrayView &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator>=

    Parameters
    ----------

    rhs : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool operator>=(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __ge__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator>=(const
    QByteArrayView &lhs, const char *const &rhs)'. Written by hand on
    2026-12-17: a str of one letter alone was taken, any other raised
    ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator>=

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    from . import QByteArray
    held = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    other = QByteArrayView(held)
    # bool operator>=(const QByteArrayView &lhs, const QByteArrayView &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK14QByteArrayViewS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __ge__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator>=(const QByteArrayView &lhs, const QChar
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator>=

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator>=(const QByteArrayView &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK14QByteArrayViewRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __ge__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator>=(const QByteArrayView &lhs, const char16_t
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#operator>=

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator>=(const QByteArrayView &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK14QByteArrayViewRKDs',
        CuteMixin._valueOf(self), rhs,
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QByteArrayView::QByteArrayView()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#QByteArrayView
    """
    #  QByteArrayView::QByteArrayView()
    self._noteCreation(QByteArrayView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QByteArrayViewC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QByteArrayView) -> None:
    """
    Calls Qt's 'QByteArrayView::QByteArrayView(const QByteArrayView &other)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#QByteArrayView

    Parameters
    ----------

    other : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  QByteArrayView::QByteArrayView(const QByteArrayView &other)
    self._noteCreation(QByteArrayView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QByteArrayViewC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()
    #  It views what the other one does, and holds it.
    self.__kept_bytes__ = (other, *(other.__kept_bytes__ or ()))

  @overload(WAIT['QUuid.Id128Bytes'])
  def __init__(self, id128: object) -> None:
    """
    Notes what was given, for Qt's 'QByteArrayView
    QUuid::Id128Bytes::operator QByteArrayView() const', which is called
    at the first use: a view of the 16 bytes of the QUuid.Id128Bytes,
    read where they are, as C++ makes it of 'QByteArrayView(id128)'.
    Written by hand, on the ritual written by hand
    'ritual_cute_uuid_id128_bytes_byte_array_view'. Qt declares the
    operator 'explicit': C++ makes no view of an Id128Bytes where a
    QByteArrayView is taken unasked, and neither does Python.

    Qt's own words: https://doc.qt.io/qt-6/quuid-id128bytes.html

    Parameters
    ----------

    id128 : QUuid.Id128Bytes
      The bytes, which the view keeps for as long as it lives. A change of
      them shows in the view, as in C++.
    """
    #  QByteArrayView QUuid::Id128Bytes::operator QByteArrayView() const
    self._noteCreation(QByteArrayView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_cute_uuid_id128_bytes_byte_array_view',
        self._valueOf(id128),
    ))
    self.__kept_bytes__ = (id128,)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _ofOwnMemory(self) -> QByteArrayView:
    """
    Gives a view of a copy of the bytes, which it keeps: for one Qt gave of
    memory inside of another object, as a header of a QHttpHeaders, which
    goes with that or as it is changed. A view of nothing is given as it is.
    """
    if not QByteArrayView.size(self):
      return self
    return QByteArrayView.fromArray(bytes(self))

  @staticmethod
  def _viewOf(value: object) -> QByteArrayView:
    """
    Gives the view C++ makes by itself where a QByteArrayView is taken and
    something else is handed over; see 'BytesLike'. The view reads the bytes
    where they are and holds what they are in: for a QByteArray a copy of it,
    which shares its memory until the QByteArray is changed, and keeps it for
    the view from then on.

    Parameters
    ----------

    value : object
      A QByteArray, bytes, a bytearray, or a memoryview, whose bytes are
      copied for the view.
    """
    from . import QByteArray
    source = value
    if not isinstance(value, QByteArray):
      if isinstance(value, memoryview):
        value = bytes(value)
      return QByteArrayView.fromArray(value)
    value = QByteArray(value)
    #  QByteArrayView::QByteArrayView<QByteArray, true>(const QByteArray &ba)
    view = QByteArrayView._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_ZN14QByteArrayViewC1I10QByteArrayLb1EEERKT_',
        CuteMixin._valueOf(value),
    ))
    view.__kept_bytes__ = (value, source)
    return view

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
  def slice(self, pos: int) -> Optional[QByteArrayView]:
    """
    Calls Qt's 'QByteArrayView &QByteArrayView::slice(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    Optional[QByteArrayView]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    IndexError
      The view has no such piece. Qt itself does not look.
    """
    #  QByteArrayView &QByteArrayView::slice(qsizetype pos)
    self._checkPart(pos, 0, self.size())
    address = self.uglySide.call('ritual_ZN14QByteArrayView5sliceEx', pos)
    return QByteArrayView._cuteAt(address)

  @overload(int, int)
  def slice(self, pos: int, n: int) -> Optional[QByteArrayView]:
    """
    Calls Qt's 'QByteArrayView &QByteArrayView::slice(qsizetype pos,
    qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    Optional[QByteArrayView]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    IndexError
      The view has no such piece. Qt itself does not look.
    """
    #  QByteArrayView &QByteArrayView::slice(qsizetype pos, qsizetype n)
    self._checkPart(pos, n, self.size())
    address = self.uglySide.call(
        'ritual_ZN14QByteArrayView5sliceExx', pos, n,
    )
    return QByteArrayView._cuteAt(address)

  @overload(int)
  def truncate(self, n: int) -> None:
    """
    Calls Qt's 'void QByteArrayView::truncate(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#truncate

    Parameters
    ----------

    n : int
      Passed on as it is.

    Raises
    ------

    IndexError
      The view has no such piece. Qt itself does not look.
    """
    #  void QByteArrayView::truncate(qsizetype n)
    self._checkPart(0, n, self.size())
    self.uglySide.call('ritual_ZN14QByteArrayView8truncateEx', n)

  @overload(int)
  def chop(self, n: int) -> None:
    """
    Calls Qt's 'void QByteArrayView::chop(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#chop

    Parameters
    ----------

    n : int
      Passed on as it is.

    Raises
    ------

    IndexError
      The view has no such piece. Qt itself does not look.
    """
    #  void QByteArrayView::chop(qsizetype n)
    self._checkPart(0, n, self.size())
    self.uglySide.call('ritual_ZN14QByteArrayView4chopEx', n)

  @staticmethod
  def crbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QByteArrayView::crbegin() const': gives
    'QByteArrayView::const_reverse_iterator', which is
    'std::reverse_iterator<const char *>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QByteArrayView.const_reverse_iterator', written inside QByteArrayView as
    QCborArray.ConstIterator is inside QCborArray, reading by 'it[n]' and
    stepping by 'it += n', on rituals written by hand for 'operator[]',
    'operator+=', 'operator==' and 'base()' of std::reverse_iterator, in this
    class's ritual file; and its line in the table '__late_names__' of
    QtCore/__init__.py, which PackageGenerator writes, without which the
    class cannot be made. The ritual of this function,
    'ritual_ZNK14QByteArrayView7crbeginEv', and the one removing what it
    gives,
    'ritual_drop_QByteArrayView__QByteArrayView_const_reverse_iterator', are
    built already.
    """
    raise NotImplementedError(
        "'QByteArrayView.crbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QByteArrayView::crbegin() const' gives "
        "'std::reverse_iterator<const char *>', which has no cute class: "
        "Python goes through it backwards with reversed(x). A cute class "
        "'QByteArrayView.const_reverse_iterator' would cover it, with its "
        "line in '__late_names__' of QtCore/__init__.py; see the docstring.")

  @staticmethod
  def crend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QByteArrayView::crend() const': gives
    'QByteArrayView::const_reverse_iterator', which is
    'std::reverse_iterator<const char *>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QByteArrayView.const_reverse_iterator', written inside QByteArrayView as
    QCborArray.ConstIterator is inside QCborArray, reading by 'it[n]' and
    stepping by 'it += n', on rituals written by hand for 'operator[]',
    'operator+=', 'operator==' and 'base()' of std::reverse_iterator, in this
    class's ritual file; and its line in the table '__late_names__' of
    QtCore/__init__.py, which PackageGenerator writes, without which the
    class cannot be made. The ritual of this function,
    'ritual_ZNK14QByteArrayView5crendEv', and the one removing what it gives,
    'ritual_drop_QByteArrayView__QByteArrayView_const_reverse_iterator', are
    built already.
    """
    raise NotImplementedError(
        "'QByteArrayView.crend' has no cute function yet. Qt's "
        "'const_reverse_iterator QByteArrayView::crend() const' gives "
        "'std::reverse_iterator<const char *>', which has no cute class: "
        "Python goes through it backwards with reversed(x). A cute class "
        "'QByteArrayView.const_reverse_iterator' would cover it, with its "
        "line in '__late_names__' of QtCore/__init__.py; see the docstring.")

  @staticmethod
  def fromArray(data: object) -> QByteArrayView:
    """
    Gives a view of every byte of an array, as Qt's template
    'QByteArrayView QByteArrayView::fromArray<Byte, Size>(const Byte
    (&data)[Size])': 'QByteArrayView.fromArray(b"abc")'. The array of C++
    is memory of Python holding single bytes, and its size, which C++
    knows as it compiles, is the length of what is given: every byte,
    zero bytes too. Written by hand, as Qt's own line: on the ritual of
    Qt's template 'QByteArrayView::QByteArrayView<Byte>(const Byte *data,
    qsizetype len)' for 'char', written by hand on 2026-11-25.

    Qt's own words: https://doc.qt.io/qt-6/qbytearrayview.html#fromArray

    Parameters
    ----------

    data : object
      The array: bytes, a bytearray, or any other object with the buffer
      protocol holding one row of single bytes in one piece, as an
      array.array of 'b' or 'B', a memoryview of one, or an array of
      'ctypes.c_char'. Bytes are read where Python keeps them. Memory that
      can be written is not copied either: a change of a bytearray shows
      in the view, and the bytearray cannot change its length while the
      view lives. Other memory that cannot be written, as a read-only
      memoryview, is copied for the view. An empty one gives an empty
      view that is not null.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView. Python owns it, and it holds the memory
      it shows for as long as it lives. A view made of it, as 'sliced'
      gives, does not: keep this one, as C++ keeps the array.

    Raises
    ------

    TypeError
      'data' is no such memory: a str, which is text and no array of
      bytes, a list, a number, None, or memory whose elements are no
      single bytes, as an array.array of 'i' or a row of rows. Qt's
      template refuses these as it is compiled.

    ValueError
      The memory is not one piece, as a memoryview of every other byte.
    """
    try:
      shape = memoryview(data)
    except TypeError:
      shape = None
    if shape is not None:
      sort = shape.format.lstrip('@=<>!')
      if sort not in ('c', 'b', 'B') or shape.ndim != 1:
        shape = None
    if shape is None:
      infoSpec = """Qt's 'QByteArrayView::fromArray' takes an array of
      single bytes: bytes, a bytearray or other memory holding one row of
      single bytes, not a '%s'."""
      raise TypeError(' '.join((infoSpec % type(data).__name__).split()))
    size = shape.nbytes
    #  Where the bytes begin, and what holds them: the bytes themselves,
    #  the memory of a writable object, or a copy of memory that cannot be
    #  written and is no bytes.
    held = CuteMixin._memoryOf(data, None, False)[1]
    #  QByteArrayView::QByteArrayView<char, true>(const char *data,
    #      qsizetype len)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QByteArrayViewC1IcLb1EEEPKT_x', held, size,
    )
    view = QByteArrayView._cuteOwning(address)
    #  The view has the address of the bytes alone, as a QLatin1String has
    #  that of its text: what holds them lives as long as the cute object.
    view.__kept_bytes__ = (held,)
    return view

  @staticmethod
  def rbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QByteArrayView::rbegin() const': gives
    'QByteArrayView::const_reverse_iterator', which is
    'std::reverse_iterator<const char *>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QByteArrayView.const_reverse_iterator', written inside QByteArrayView as
    QCborArray.ConstIterator is inside QCborArray, reading by 'it[n]' and
    stepping by 'it += n', on rituals written by hand for 'operator[]',
    'operator+=', 'operator==' and 'base()' of std::reverse_iterator, in this
    class's ritual file; and its line in the table '__late_names__' of
    QtCore/__init__.py, which PackageGenerator writes, without which the
    class cannot be made. The ritual of this function,
    'ritual_ZNK14QByteArrayView6rbeginEv', and the one removing what it
    gives,
    'ritual_drop_QByteArrayView__QByteArrayView_const_reverse_iterator', are
    built already.
    """
    raise NotImplementedError(
        "'QByteArrayView.rbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QByteArrayView::rbegin() const' gives "
        "'std::reverse_iterator<const char *>', which has no cute class: "
        "Python goes through it backwards with reversed(x). A cute class "
        "'QByteArrayView.const_reverse_iterator' would cover it, with its "
        "line in '__late_names__' of QtCore/__init__.py; see the docstring.")

  @staticmethod
  def rend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QByteArrayView::rend() const': gives
    'QByteArrayView::const_reverse_iterator', which is
    'std::reverse_iterator<const char *>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QByteArrayView.const_reverse_iterator', written inside QByteArrayView as
    QCborArray.ConstIterator is inside QCborArray, reading by 'it[n]' and
    stepping by 'it += n', on rituals written by hand for 'operator[]',
    'operator+=', 'operator==' and 'base()' of std::reverse_iterator, in this
    class's ritual file; and its line in the table '__late_names__' of
    QtCore/__init__.py, which PackageGenerator writes, without which the
    class cannot be made. The ritual of this function,
    'ritual_ZNK14QByteArrayView4rendEv', and the one removing what it gives,
    'ritual_drop_QByteArrayView__QByteArrayView_const_reverse_iterator', are
    built already.
    """
    raise NotImplementedError(
        "'QByteArrayView.rend' has no cute function yet. Qt's "
        "'const_reverse_iterator QByteArrayView::rend() const' gives "
        "'std::reverse_iterator<const char *>', which has no cute class: "
        "Python goes through it backwards with reversed(x). A cute class "
        "'QByteArrayView.const_reverse_iterator' would cover it, with its "
        "line in '__late_names__' of QtCore/__init__.py; see the docstring.")
