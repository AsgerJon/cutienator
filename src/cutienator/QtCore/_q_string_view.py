"""
QStringView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringview.h, Qt 6.12.0. Changes made here are lost, save
#  '__reversed__', 'crbegin', 'crend', 'rbegin', 'rend', written by hand on
#  2026-12-05, '_findTokenNeedle', 'arg', 'fromArray', 'tokenize', written by
#  hand on 2026-12-06, and '__init__', '__str__', '__implicit_from__',
#  written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, List, Never, Optional, Tuple

  from . import QByteArray, QChar, QLatin1String, QRegularExpression
  from . import QRegularExpressionMatch
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']
  QLatin1String = WAIT['QLatin1String']
  QRegularExpression = WAIT['QRegularExpression']
  QRegularExpressionMatch = WAIT['QRegularExpressionMatch']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStringView(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStringView: a plain Python object standing in front
  of one C++ QStringView.

  C++ hands a QStringView around as a copy, so every C++ QStringView behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QStringView that has a ritual and that Python can
  call so far, 67 names in all: 'lengthHelperPointer', 'castHelper',
  'toString', 'maxSize', 'size', 'data', 'constData', 'utf16', '__getitem__',
  'toLatin1', 'toUtf8', 'toLocal8Bit', 'toUcs4', 'at', 'mid', 'left',
  'right', 'first', 'last', 'sliced', 'chopped', 'truncate', 'chop',
  'trimmed', 'slice', 'compare', 'localeAwareCompare', 'startsWith',
  'endsWith', 'indexOf', 'contains', 'count', 'lastIndexOf', 'isRightToLeft',
  'isValidUtf16', 'isUpper', 'isLower', 'toShort', 'toUShort', 'toInt',
  'toUInt', 'toLong', 'toULong', 'toLongLong', 'toULongLong', 'toFloat',
  'toDouble', 'toWCharArray', 'split', 'begin', 'end', 'cbegin', 'cend',
  'empty', 'front', 'back', 'max_size', 'constBegin', 'constEnd', 'isNull',
  'isEmpty', 'length', 'verify', 'compare_single_char_helper',
  'equal_helper', 'compare_helper', '__str__'. It can be made from
  Python, in 4 ways; see '__init__'. The data members of Qt's QStringView
  that Python can read are attributes, 2 in all: 'm_size', 'm_data'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStringView::QStringView(std::nullptr_t a0)': takes in Python what
    'QStringView::QStringView()' takes.
  - Qt's 'int QStringView::compare(QUtf8StringView other, Qt::CaseSensitivity
    cs) const': takes a type Python has no way to hand over yet.
  - Qt's 'bool operator==(const QStringView &lhs, const QStringView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const QStringView &lhs, const QStringView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator<(const QStringView &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>(const QStringView &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<=(const QStringView &lhs, const QStringView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator>=(const QStringView &lhs, const QStringView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator==(const QStringView &lhs, const QChar &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const QStringView &lhs, const QChar &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<(const QStringView &lhs, const QChar &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>(const QStringView &lhs, const QChar &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<=(const QStringView &lhs, const QChar &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>=(const QStringView &lhs, const QChar &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator==(const QChar &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const QChar &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<(const QChar &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>(const QChar &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<=(const QChar &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>=(const QChar &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'const_reverse_iterator QStringView::rbegin() const': gives an
    iterator of C++, 'QStringView::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QStringView::rend() const': gives an
    iterator of C++, 'QStringView::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QStringView::crbegin() const': gives an
    iterator of C++, 'QStringView::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QStringView::crend() const': gives an
    iterator of C++, 'QStringView::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
  - Qt's 'bool operator==(const QStringView &lhs, const QByteArrayView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const QStringView &lhs, const QByteArrayView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator<(const QStringView &lhs, const QByteArrayView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator>(const QStringView &lhs, const QByteArrayView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator<=(const QStringView &lhs, const QByteArrayView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator>=(const QStringView &lhs, const QByteArrayView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator==(const QByteArrayView &lhs, const QStringView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const QByteArrayView &lhs, const QStringView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator<(const QByteArrayView &lhs, const QStringView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator>(const QByteArrayView &lhs, const QStringView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator<=(const QByteArrayView &lhs, const QStringView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator>=(const QByteArrayView &lhs, const QStringView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator==(const QStringView &lhs, const QByteArray &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const QStringView &lhs, const QByteArray &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<(const QStringView &lhs, const QByteArray &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>(const QStringView &lhs, const QByteArray &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<=(const QStringView &lhs, const QByteArray &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>=(const QStringView &lhs, const QByteArray &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator==(const QByteArray &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const QByteArray &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<(const QByteArray &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>(const QByteArray &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<=(const QByteArray &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>=(const QByteArray &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator==(const QStringView &lhs, const char *const &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const QStringView &lhs, const char *const &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator<(const QStringView &lhs, const char *const &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>(const QStringView &lhs, const char *const &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<=(const QStringView &lhs, const char *const &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator>=(const QStringView &lhs, const char *const &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator==(const char *const &lhs, const QStringView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const char *const &lhs, const QStringView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator<(const char *const &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator>(const char *const &lhs, const QStringView &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator<=(const char *const &lhs, const QStringView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'bool operator>=(const char *const &lhs, const QStringView &rhs)':
    an operator between other classes, written inside this one.
  - Qt's 'QStringView::~QStringView()': the destructor: Python removes its
    C++ QStringView by it, and has no other use for it.
  - Qt's 'writes the data member const storage_type * QStringView::m_data': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  12 of the 172 functions Qt declares: 12 a template.

  What to expect
  --------------

  - The C++ QStringView is created at the first use, not by
    'QStringView(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStringView back gives a copy the ritual made for
    Python, in a new cute QStringView.
  - Each name of Qt's QStringView that has no cute function yet, 'crbegin',
    'crend', 'rbegin', 'rend', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's template taking any number of arguments, 'arg', is written by
    hand, on the ritual written by hand for the 'arg' of QAnyStringView:
    each argument is what C++ makes a QAnyStringView of unasked, a str,
    bytes, a text or a letter of Qt, as "view.arg('a', b'b')". A number is
    refused with 'TypeError', as C++ refuses it, and never reaches C++.
  - Qt's template taking an array of letters, 'fromArray', is written by
    hand, on the ritual of Qt's constructor from letters and their count:
    the size of the array is the length of what is given, a str or a row
    of letters of two bytes, as "QStringView.fromArray('abc')". The view
    given keeps what it reads.
  - Qt's template taking a separator of any type, 'tokenize', is written by
    hand, in Python as Qt's own lines, on 'indexOf' and 'sliced': the
    separator is a str, a text or a letter of Qt, the flags come in either
    order, and the range Qt gives is a list of the parts, as
    "view.tokenize(',', Qt.SplitBehavior.SkipEmptyParts)".
  - Qt's conversion operator 'operator std::u16string_view()', which C++
    calls by itself wherever a std::u16string_view is taken, is '__str__',
    written by hand: "str(QStringView.fromArray('abc'))" gives 'abc'.
  - The conversion operators to QStringView of Qt's QtPrivate::QXmlString
    and of QtCore5Compat's QStringRef are written by hand, as two more
    ways of '__init__': 'QStringView(ref)' makes a view of the letters the
    QStringRef reads. The view keeps the object it was made of for as long
    as it lives. '__implicit_from__' names both, for a cute function
    whose signature names QStringView. Where Qt takes a QStringView, a
    cute function takes a str today and refuses a QXmlString or a
    QStringRef: give it 'str(QStringView(x))' there.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QChar)
  @overload(NoneType)
  def lengthHelperPointer(str: Optional[QChar]) -> int:
    """
    Calls Qt's 'qsizetype QStringView::lengthHelperPointer(const QChar
    *str)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringview.html#lengthHelperPointer

    Parameters
    ----------

    str : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qsizetype QStringView::lengthHelperPointer(const QChar *str)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QStringView19lengthHelperPointerEPK5QChar',
        CuteMixin._addressOf(str),
    )

  @staticmethod
  @overload(object)
  def castHelper(str: object) -> Optional[int]:
    """
    Calls Qt's 'const storage_type *QStringView::castHelper(const
    storage_type *str)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#castHelper

    Parameters
    ----------

    str : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const QStringView::storage_type *', as a
      number; None when Qt gave back no address.
    """
    #  const storage_type *QStringView::castHelper(const storage_type *str)
    str = CuteMixin._memoryOf(str, ctypes.c_ushort, False)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QStringView10castHelperEPKDs', str[0],
    )

  @staticmethod
  def maxSize() -> int:
    """
    Calls Qt's 'qsizetype QStringView::maxSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#maxSize
    """
    #  qsizetype QStringView::maxSize()
    return Rituals.callFrom('QtCore', 'ritual_ZN11QStringView7maxSizeEv')

  @staticmethod
  @overload(str, bytes)
  def equal_helper(sv: str, data: bytes) -> bool:
    """
    Calls Qt's 'bool QStringView::equal_helper(QStringView sv, const char
    *data, qsizetype len)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#equal_helper

    Parameters
    ----------

    sv : str
      Passed on as it is: a QString is made of it for the call.

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  bool QStringView::equal_helper(QStringView sv, const char *data,
    #      qsizetype len)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QStringView12equal_helperES_PKcx',
        sv, data, len(data),
    )

  @staticmethod
  @overload(str, bytes)
  def compare_helper(sv: str, data: bytes) -> int:
    """
    Calls Qt's 'int QStringView::compare_helper(QStringView sv, const char
    *data, qsizetype len)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#compare_helper

    Parameters
    ----------

    sv : str
      Passed on as it is: a QString is made of it for the call.

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  int QStringView::compare_helper(QStringView sv, const char *data,
    #      qsizetype len)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QStringView14compare_helperES_PKcx',
        sv, data, len(data),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStringView'

  #  What C++ makes a QStringView of, unasked, where a QStringView is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QStringView is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('str', 'QtPrivate::QXmlString', 'QStringRef',)

  #  Qt's '~QStringView()'. Naming it makes this a value class: Python owns
  #  every C++ QStringView behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QStringViewD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStringView, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_size = Field()
  m_data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'qsizetype QStringView::m_size'.
    """
    #  reads the data member qsizetype QStringView::m_size
    return self.uglySide.call('ritual_get_11QStringView6m_size')

  @m_data.GET
  def _getM_data(self) -> Optional[int]:
    """
    Reads Qt's data member 'const QStringView::storage_type *
    QStringView::m_data'.
    """
    #  reads the data member const storage_type * QStringView::m_data
    return self.uglySide.call('ritual_get_11QStringView6m_data')

  def toString(self) -> str:
    """
    Calls Qt's 'QString QStringView::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QStringView::toString() const
    return self.uglySide.call('ritual_ZNK11QStringView8toStringEv')

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QStringView::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#size
    """
    #  qsizetype QStringView::size() const
    return self.uglySide.call('ritual_ZNK11QStringView4sizeEv')

  def data(self) -> Optional[int]:
    """
    Calls Qt's 'const_pointer QStringView::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#data

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QStringView::const_pointer', as a number;
      None when Qt gave back no address.
    """
    #  const_pointer QStringView::data() const
    return self.uglySide.call('ritual_ZNK11QStringView4dataEv')

  def constData(self) -> Optional[int]:
    """
    Calls Qt's 'const_pointer QStringView::constData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#constData

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QStringView::const_pointer', as a number;
      None when Qt gave back no address.
    """
    #  const_pointer QStringView::constData() const
    return self.uglySide.call('ritual_ZNK11QStringView9constDataEv')

  def utf16(self) -> Optional[int]:
    """
    Calls Qt's 'const storage_type *QStringView::utf16() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#utf16

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const QStringView::storage_type *', as a
      number; None when Qt gave back no address.
    """
    #  const storage_type *QStringView::utf16() const
    return self.uglySide.call('ritual_ZNK11QStringView5utf16Ev')

  def toLatin1(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QStringView::toLatin1() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toLatin1

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QStringView::toLatin1() const
    address = self.uglySide.call('ritual_ZNK11QStringView8toLatin1Ev')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def toUtf8(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QStringView::toUtf8() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toUtf8

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QStringView::toUtf8() const
    address = self.uglySide.call('ritual_ZNK11QStringView6toUtf8Ev')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def toLocal8Bit(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QStringView::toLocal8Bit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toLocal8Bit

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QStringView::toLocal8Bit() const
    address = self.uglySide.call('ritual_ZNK11QStringView11toLocal8BitEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def toUcs4(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<uint> QStringView::toUcs4() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toUcs4

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<uint> QStringView::toUcs4() const
    address = self.uglySide.call('ritual_ZNK11QStringView6toUcs4Ev')
    return QList['quint32']._cuteOwning(address)

  @overload(int)
  def at(self, n: int) -> QChar:
    """
    Calls Qt's 'QChar QStringView::at(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#at

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QStringView::at(qsizetype n) const
    address = self.uglySide.call('ritual_ZNK11QStringView2atEx', n)
    from . import QChar
    return QChar._cuteOwning(address)

  @overload(int)
  @overload(int, int)
  def mid(self, pos: int, n: int = -1) -> str:
    """
    Calls Qt's 'QStringView QStringView::mid(qsizetype pos, qsizetype n)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#mid

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QStringView::mid(qsizetype pos, qsizetype n) const
    return self.uglySide.call('ritual_ZNK11QStringView3midExx', pos, n)

  @overload(int)
  def left(self, n: int) -> str:
    """
    Calls Qt's 'QStringView QStringView::left(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#left

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QStringView::left(qsizetype n) const
    return self.uglySide.call('ritual_ZNK11QStringView4leftEx', n)

  @overload(int)
  def right(self, n: int) -> str:
    """
    Calls Qt's 'QStringView QStringView::right(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#right

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QStringView::right(qsizetype n) const
    return self.uglySide.call('ritual_ZNK11QStringView5rightEx', n)

  @overload(int)
  def first(self, n: int) -> str:
    """
    Calls Qt's 'QStringView QStringView::first(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#first

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QStringView::first(qsizetype n) const
    return self.uglySide.call('ritual_ZNK11QStringView5firstEx', n)

  @overload()
  def first(self) -> QChar:
    """
    Calls Qt's 'QChar QStringView::first() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#first

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QStringView::first() const
    address = self.uglySide.call('ritual_ZNK11QStringView5firstEv')
    from . import QChar
    return QChar._cuteOwning(address)

  @overload(int)
  def last(self, n: int) -> str:
    """
    Calls Qt's 'QStringView QStringView::last(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#last

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QStringView::last(qsizetype n) const
    return self.uglySide.call('ritual_ZNK11QStringView4lastEx', n)

  @overload()
  def last(self) -> QChar:
    """
    Calls Qt's 'QChar QStringView::last() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#last

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QStringView::last() const
    address = self.uglySide.call('ritual_ZNK11QStringView4lastEv')
    from . import QChar
    return QChar._cuteOwning(address)

  @overload(int)
  def sliced(self, pos: int) -> str:
    """
    Calls Qt's 'QStringView QStringView::sliced(qsizetype pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QStringView::sliced(qsizetype pos) const
    return self.uglySide.call('ritual_ZNK11QStringView6slicedEx', pos)

  @overload(int, int)
  def sliced(self, pos: int, n: int) -> str:
    """
    Calls Qt's 'QStringView QStringView::sliced(qsizetype pos, qsizetype n)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QStringView::sliced(qsizetype pos, qsizetype n) const
    return self.uglySide.call('ritual_ZNK11QStringView6slicedExx', pos, n)

  @overload(int)
  def chopped(self, n: int) -> str:
    """
    Calls Qt's 'QStringView QStringView::chopped(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#chopped

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QStringView::chopped(qsizetype n) const
    return self.uglySide.call('ritual_ZNK11QStringView7choppedEx', n)

  def trimmed(self) -> str:
    """
    Calls Qt's 'QStringView QStringView::trimmed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#trimmed

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QStringView::trimmed() const
    return self.uglySide.call('ritual_ZNK11QStringView7trimmedEv')

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def compare(
      self,
      other: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QStringView::compare(QStringView other,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#compare

    Parameters
    ----------

    other : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QStringView::compare(QStringView other, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK11QStringView7compareES_N2Qt15CaseSensitivityE',
        other, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def compare(
      self,
      other: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QStringView::compare(QLatin1StringView other,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#compare

    Parameters
    ----------

    other : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QStringView::compare(QLatin1StringView other, Qt::CaseSensitivity
    #      cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView7compareE13QLatin1StringN2Qt15CaseSensitivi'
        'tyE',
        self._valueOf(other), cs.value,
    )

  @overload(QChar)
  def compare(self, c: QChar) -> int:
    """
    Calls Qt's 'int QStringView::compare(QChar c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#compare

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  int QStringView::compare(QChar c) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView7compareE5QChar', self._valueOf(c),
    )

  @overload(QChar, Qt.CaseSensitivity)
  def compare(self, c: QChar, cs: Qt.CaseSensitivity) -> int:
    """
    Calls Qt's 'int QStringView::compare(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#compare

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  int QStringView::compare(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView7compareE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(str)
  def localeAwareCompare(self, other: str) -> int:
    """
    Calls Qt's 'int QStringView::localeAwareCompare(QStringView other)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringview.html#localeAwareCompare

    Parameters
    ----------

    other : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QStringView::localeAwareCompare(QStringView other) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView18localeAwareCompareES_', other,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def startsWith(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QStringView::startsWith(QStringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#startsWith

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QStringView::startsWith(QStringView s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK11QStringView10startsWithES_N2Qt15CaseSensitivityE',
        s, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def startsWith(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QStringView::startsWith(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#startsWith

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QStringView::startsWith(QLatin1StringView s, Qt::CaseSensitivity
    #      cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView10startsWithE13QLatin1StringN2Qt15CaseSensi'
        'tivityE',
        self._valueOf(s), cs.value,
    )

  @overload(QChar)
  def startsWith(self, c: QChar) -> bool:
    """
    Calls Qt's 'bool QStringView::startsWith(QChar c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#startsWith

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool QStringView::startsWith(QChar c) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView10startsWithE5QChar', self._valueOf(c),
    )

  @overload(QChar, Qt.CaseSensitivity)
  def startsWith(self, c: QChar, cs: Qt.CaseSensitivity) -> bool:
    """
    Calls Qt's 'bool QStringView::startsWith(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#startsWith

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  bool QStringView::startsWith(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView10startsWithE5QCharN2Qt15CaseSensitivityE',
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
    Calls Qt's 'bool QStringView::endsWith(QStringView s, Qt::CaseSensitivity
    cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#endsWith

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QStringView::endsWith(QStringView s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK11QStringView8endsWithES_N2Qt15CaseSensitivityE',
        s, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def endsWith(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QStringView::endsWith(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#endsWith

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QStringView::endsWith(QLatin1StringView s, Qt::CaseSensitivity
    #      cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView8endsWithE13QLatin1StringN2Qt15CaseSensitiv'
        'ityE',
        self._valueOf(s), cs.value,
    )

  @overload(QChar)
  def endsWith(self, c: QChar) -> bool:
    """
    Calls Qt's 'bool QStringView::endsWith(QChar c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#endsWith

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool QStringView::endsWith(QChar c) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView8endsWithE5QChar', self._valueOf(c),
    )

  @overload(QChar, Qt.CaseSensitivity)
  def endsWith(self, c: QChar, cs: Qt.CaseSensitivity) -> bool:
    """
    Calls Qt's 'bool QStringView::endsWith(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#endsWith

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  bool QStringView::endsWith(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView8endsWithE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(QChar)
  @overload(QChar, int)
  @overload(QChar, int, Qt.CaseSensitivity)
  def indexOf(
      self,
      c: QChar,
      from_: int = 0,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::indexOf(QChar c, qsizetype from,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#indexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QStringView::indexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView7indexOfE5QCharxN2Qt15CaseSensitivityE',
        self._valueOf(c), from_, cs.value,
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
    Calls Qt's 'qsizetype QStringView::indexOf(QStringView s, qsizetype from,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#indexOf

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
    #  qsizetype QStringView::indexOf(QStringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView7indexOfES_xN2Qt15CaseSensitivityE',
        s, from_, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, int)
  @overload(QLatin1String, int, Qt.CaseSensitivity)
  def indexOf(
      self,
      s: QLatin1String,
      from_: int = 0,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::indexOf(QLatin1StringView s, qsizetype
    from, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#indexOf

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
    #  qsizetype QStringView::indexOf(QLatin1StringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView7indexOfE13QLatin1StringxN2Qt15CaseSensitiv'
        'ityE',
        self._valueOf(s), from_, cs.value,
    )

  @overload(QRegularExpression)
  @overload(QRegularExpression, int)
  @overload(QRegularExpression, int, QRegularExpressionMatch)
  @overload(QRegularExpression, int, NoneType)
  def indexOf(
      self,
      re: QRegularExpression,
      from_: int = 0,
      rmatch: Optional[QRegularExpressionMatch] = None,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::indexOf(const QRegularExpression &re,
    qsizetype from, QRegularExpressionMatch *rmatch) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#indexOf

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    rmatch : Optional[QRegularExpressionMatch]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qsizetype QStringView::indexOf(const QRegularExpression &re, qsizetype
    #      from, QRegularExpressionMatch *rmatch) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView7indexOfERK18QRegularExpressionxP23QRegular'
        'ExpressionMatch',
        self._valueOf(re), from_, self._addressOf(rmatch),
    )

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def contains(
      self,
      c: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QStringView::contains(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#contains

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QStringView::contains(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView8containsE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def contains(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QStringView::contains(QStringView s, Qt::CaseSensitivity
    cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#contains

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QStringView::contains(QStringView s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK11QStringView8containsES_N2Qt15CaseSensitivityE',
        s, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def contains(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QStringView::contains(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#contains

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QStringView::contains(QLatin1StringView s, Qt::CaseSensitivity
    #      cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView8containsE13QLatin1StringN2Qt15CaseSensitiv'
        'ityE',
        self._valueOf(s), cs.value,
    )

  @overload(QRegularExpression)
  @overload(QRegularExpression, QRegularExpressionMatch)
  @overload(QRegularExpression, NoneType)
  def contains(
      self,
      re: QRegularExpression,
      rmatch: Optional[QRegularExpressionMatch] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QStringView::contains(const QRegularExpression &re,
    QRegularExpressionMatch *rmatch) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#contains

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    rmatch : Optional[QRegularExpressionMatch]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QStringView::contains(const QRegularExpression &re,
    #      QRegularExpressionMatch *rmatch) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView8containsERK18QRegularExpressionP23QRegular'
        'ExpressionMatch',
        self._valueOf(re), self._addressOf(rmatch),
    )

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def count(
      self,
      c: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::count(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#count

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QStringView::count(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView5countE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def count(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::count(QStringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#count

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QStringView::count(QStringView s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK11QStringView5countES_N2Qt15CaseSensitivityE',
        s, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def count(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::count(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#count

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QStringView::count(QLatin1StringView s, Qt::CaseSensitivity
    #      cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView5countE13QLatin1StringN2Qt15CaseSensitivity'
        'E',
        self._valueOf(s), cs.value,
    )

  @overload(QRegularExpression)
  def count(self, re: QRegularExpression) -> int:
    """
    Calls Qt's 'qsizetype QStringView::count(const QRegularExpression &re)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#count

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.
    """
    #  qsizetype QStringView::count(const QRegularExpression &re) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView5countERK18QRegularExpression',
        self._valueOf(re),
    )

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      c: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::lastIndexOf(QChar c,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#lastIndexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QStringView::lastIndexOf(QChar c, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK11QStringView11lastIndexOfE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(QChar, int)
  @overload(QChar, int, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      c: QChar,
      from_: int,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::lastIndexOf(QChar c, qsizetype from,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#lastIndexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    from_ : int
      Passed on as it is.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QStringView::lastIndexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView11lastIndexOfE5QCharxN2Qt15CaseSensitivityE',
        self._valueOf(c), from_, cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::lastIndexOf(QStringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#lastIndexOf

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QStringView::lastIndexOf(QStringView s, Qt::CaseSensitivity
    #      cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView11lastIndexOfES_N2Qt15CaseSensitivityE',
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
    Calls Qt's 'qsizetype QStringView::lastIndexOf(QStringView s, qsizetype
    from, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#lastIndexOf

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
    #  qsizetype QStringView::lastIndexOf(QStringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView11lastIndexOfES_xN2Qt15CaseSensitivityE',
        s, from_, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::lastIndexOf(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#lastIndexOf

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QStringView::lastIndexOf(QLatin1StringView s,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView11lastIndexOfE13QLatin1StringN2Qt15CaseSens'
        'itivityE',
        self._valueOf(s), cs.value,
    )

  @overload(QLatin1String, int)
  @overload(QLatin1String, int, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: QLatin1String,
      from_: int,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::lastIndexOf(QLatin1StringView s,
    qsizetype from, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#lastIndexOf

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
    #  qsizetype QStringView::lastIndexOf(QLatin1StringView s, qsizetype
    #      from, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView11lastIndexOfE13QLatin1StringxN2Qt15CaseSen'
        'sitivityE',
        self._valueOf(s), from_, cs.value,
    )

  @overload(QRegularExpression, int)
  @overload(QRegularExpression, int, QRegularExpressionMatch)
  @overload(QRegularExpression, int, NoneType)
  def lastIndexOf(
      self,
      re: QRegularExpression,
      from_: int,
      rmatch: Optional[QRegularExpressionMatch] = None,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStringView::lastIndexOf(const QRegularExpression
    &re, qsizetype from, QRegularExpressionMatch *rmatch) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#lastIndexOf

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    from_ : int
      Passed on as it is.

    rmatch : Optional[QRegularExpressionMatch]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qsizetype QStringView::lastIndexOf(const QRegularExpression &re,
    #      qsizetype from, QRegularExpressionMatch *rmatch) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView11lastIndexOfERK18QRegularExpressionxP23QRe'
        'gularExpressionMatch',
        self._valueOf(re), from_, self._addressOf(rmatch),
    )

  def isRightToLeft(self) -> bool:
    """
    Calls Qt's 'bool QStringView::isRightToLeft() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#isRightToLeft
    """
    #  bool QStringView::isRightToLeft() const
    return self.uglySide.call('ritual_ZNK11QStringView13isRightToLeftEv')

  def isValidUtf16(self) -> bool:
    """
    Calls Qt's 'bool QStringView::isValidUtf16() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#isValidUtf16
    """
    #  bool QStringView::isValidUtf16() const
    return self.uglySide.call('ritual_ZNK11QStringView12isValidUtf16Ev')

  def isUpper(self) -> bool:
    """
    Calls Qt's 'bool QStringView::isUpper() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#isUpper
    """
    #  bool QStringView::isUpper() const
    return self.uglySide.call('ritual_ZNK11QStringView7isUpperEv')

  def isLower(self) -> bool:
    """
    Calls Qt's 'bool QStringView::isLower() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#isLower
    """
    #  bool QStringView::isLower() const
    return self.uglySide.call('ritual_ZNK11QStringView7isLowerEv')

  @overload()
  @overload(int)
  def toShort(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'short QStringView::toShort(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toShort

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  short QStringView::toShort(bool *ok, int base) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QStringView7toShortEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toUShort(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'ushort QStringView::toUShort(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toUShort

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  ushort QStringView::toUShort(bool *ok, int base) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QStringView8toUShortEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toInt(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QStringView::toInt(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toInt

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  int QStringView::toInt(bool *ok, int base) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QStringView5toIntEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toUInt(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'uint QStringView::toUInt(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toUInt

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  uint QStringView::toUInt(bool *ok, int base) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QStringView6toUIntEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'long QStringView::toLong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toLong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  long QStringView::toLong(bool *ok, int base) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QStringView6toLongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toULong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'ulong QStringView::toULong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toULong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  ulong QStringView::toULong(bool *ok, int base) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QStringView7toULongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toLongLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'qlonglong QStringView::toLongLong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toLongLong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  qlonglong QStringView::toLongLong(bool *ok, int base) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QStringView10toLongLongEPbi',
        ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toULongLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'qulonglong QStringView::toULongLong(bool *ok, int base)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toULongLong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  qulonglong QStringView::toULongLong(bool *ok, int base) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QStringView11toULongLongEPbi',
        ctypes.addressof(ok), base,
    )
    return given, ok.value

  def toFloat(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'float QStringView::toFloat(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toFloat

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  float QStringView::toFloat(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QStringView7toFloatEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toDouble(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'double QStringView::toDouble(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toDouble

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  double QStringView::toDouble(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QStringView8toDoubleEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  @overload(int)
  @overload(NoneType)
  def toWCharArray(self, array: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QStringView::toWCharArray(wchar_t *array) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#toWCharArray

    Parameters
    ----------

    array : Optional[int]
      The address of a 'wchar_t', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  qsizetype QStringView::toWCharArray(wchar_t *array) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView12toWCharArrayEPw', array,
    )

  @overload(str)
  @overload(str, Qt.SplitBehavior)
  @overload(str, Qt.SplitBehavior, Qt.CaseSensitivity)
  def split(
      self,
      sep: str,
      behavior: Qt.SplitBehavior = Qt.SplitBehavior.KeepEmptyParts,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> QList[QStringView]:
    """
    Calls Qt's 'QList<QStringView> QStringView::split(QStringView sep,
    Qt::SplitBehavior behavior, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#split

    Parameters
    ----------

    sep : str
      Passed on as it is: a QString is made of it for the call.

    behavior : Qt.SplitBehavior
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SplitBehavior.KeepEmptyParts.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    QList[QStringView]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QStringView> QStringView::split(QStringView sep,
    #      Qt::SplitBehavior behavior, Qt::CaseSensitivity cs) const
    address = self.uglySide.call(
        'ritual_ZNK11QStringView5splitES_6QFlagsIN2Qt18SplitBehaviorFlagsEE'
        'NS1_15CaseSensitivityE',
        sep, behavior.value, cs.value,
    )
    return QList[QStringView]._cuteOwning(address)

  @overload(QChar)
  @overload(QChar, Qt.SplitBehavior)
  @overload(QChar, Qt.SplitBehavior, Qt.CaseSensitivity)
  def split(
      self,
      sep: QChar,
      behavior: Qt.SplitBehavior = Qt.SplitBehavior.KeepEmptyParts,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> QList[QStringView]:
    """
    Calls Qt's 'QList<QStringView> QStringView::split(QChar sep,
    Qt::SplitBehavior behavior, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#split

    Parameters
    ----------

    sep : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    behavior : Qt.SplitBehavior
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SplitBehavior.KeepEmptyParts.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    QList[QStringView]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QStringView> QStringView::split(QChar sep, Qt::SplitBehavior
    #      behavior, Qt::CaseSensitivity cs) const
    address = self.uglySide.call(
        'ritual_ZNK11QStringView5splitE5QChar6QFlagsIN2Qt18SplitBehaviorFla'
        'gsEENS2_15CaseSensitivityE',
        self._valueOf(sep), behavior.value, cs.value,
    )
    return QList[QStringView]._cuteOwning(address)

  @overload(QRegularExpression)
  @overload(QRegularExpression, Qt.SplitBehavior)
  def split(
      self,
      sep: QRegularExpression,
      behavior: Qt.SplitBehavior = Qt.SplitBehavior.KeepEmptyParts,
  ) -> QList[QStringView]:
    """
    Calls Qt's 'QList<QStringView> QStringView::split(const
    QRegularExpression &sep, Qt::SplitBehavior behavior) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#split

    Parameters
    ----------

    sep : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    behavior : Qt.SplitBehavior
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SplitBehavior.KeepEmptyParts.

    Returns
    -------

    QList[QStringView]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QStringView> QStringView::split(const QRegularExpression &sep,
    #      Qt::SplitBehavior behavior) const
    address = self.uglySide.call(
        'ritual_ZNK11QStringView5splitERK18QRegularExpression6QFlagsIN2Qt18'
        'SplitBehaviorFlagsEE',
        self._valueOf(sep), behavior.value,
    )
    return QList[QStringView]._cuteOwning(address)

  def begin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QStringView::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#begin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QStringView::const_iterator', as a number;
      None when Qt gave back no address.
    """
    #  const_iterator QStringView::begin() const
    return self.uglySide.call('ritual_ZNK11QStringView5beginEv')

  def end(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QStringView::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#end

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QStringView::const_iterator', as a number;
      None when Qt gave back no address.
    """
    #  const_iterator QStringView::end() const
    return self.uglySide.call('ritual_ZNK11QStringView3endEv')

  def cbegin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QStringView::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#cbegin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QStringView::const_iterator', as a number;
      None when Qt gave back no address.
    """
    #  const_iterator QStringView::cbegin() const
    return self.uglySide.call('ritual_ZNK11QStringView6cbeginEv')

  def cend(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QStringView::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#cend

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QStringView::const_iterator', as a number;
      None when Qt gave back no address.
    """
    #  const_iterator QStringView::cend() const
    return self.uglySide.call('ritual_ZNK11QStringView4cendEv')

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QStringView::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#empty
    """
    #  bool QStringView::empty() const
    return self.uglySide.call('ritual_ZNK11QStringView5emptyEv')

  def front(self) -> QChar:
    """
    Calls Qt's 'QChar QStringView::front() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#front

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QStringView::front() const
    address = self.uglySide.call('ritual_ZNK11QStringView5frontEv')
    from . import QChar
    return QChar._cuteOwning(address)

  def back(self) -> QChar:
    """
    Calls Qt's 'QChar QStringView::back() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#back

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QStringView::back() const
    address = self.uglySide.call('ritual_ZNK11QStringView4backEv')
    from . import QChar
    return QChar._cuteOwning(address)

  def max_size(self) -> int:
    """
    Calls Qt's 'qsizetype QStringView::max_size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#max_size
    """
    #  qsizetype QStringView::max_size() const
    return self.uglySide.call('ritual_ZNK11QStringView8max_sizeEv')

  def constBegin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QStringView::constBegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#constBegin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QStringView::const_iterator', as a number;
      None when Qt gave back no address.
    """
    #  const_iterator QStringView::constBegin() const
    return self.uglySide.call('ritual_ZNK11QStringView10constBeginEv')

  def constEnd(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QStringView::constEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#constEnd

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QStringView::const_iterator', as a number;
      None when Qt gave back no address.
    """
    #  const_iterator QStringView::constEnd() const
    return self.uglySide.call('ritual_ZNK11QStringView8constEndEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QStringView::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#isNull
    """
    #  bool QStringView::isNull() const
    return self.uglySide.call('ritual_ZNK11QStringView6isNullEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QStringView::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#isEmpty
    """
    #  bool QStringView::isEmpty() const
    return self.uglySide.call('ritual_ZNK11QStringView7isEmptyEv')

  def length(self) -> int:
    """
    Calls Qt's 'qsizetype QStringView::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#length
    """
    #  qsizetype QStringView::length() const
    return self.uglySide.call('ritual_ZNK11QStringView6lengthEv')

  @overload(int)
  def compare_single_char_helper(self, diff: int) -> int:
    """
    Calls Qt's 'int QStringView::compare_single_char_helper(int diff) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringview.html#compare_single_char_helper

    Parameters
    ----------

    diff : int
      Passed on as it is.
    """
    #  int QStringView::compare_single_char_helper(int diff) const
    return self.uglySide.call(
        'ritual_ZNK11QStringView26compare_single_char_helperEi', diff,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QStringView::m_size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member qsizetype QStringView::m_size
    self.uglySide.call('ritual_set_11QStringView6m_size', value)

  def __str__(self) -> str:
    """
    Gives the text the view reads as a str of Python, as
    "str(QStringView.fromArray('abc'))" gives 'abc': Qt's
    'std::u16string_view QStringView::operator basic_string_view() const',
    which C++ calls by itself wherever a std::u16string_view is taken, and
    a std::u16string_view is a str. Written by hand: the ritual of the
    operator gives the C++ std::u16string_view, two rituals written by
    hand say where its units begin and how many there are, Python reads
    them, and the std::u16string_view is removed again.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringview.html#operator-std-u16string_view

    Returns
    -------

    str
      The text, every letter of it, '' for an empty or a null view; half
      of a pair of surrogates the text holds stays as it is.
    """
    import sys
    #  std::u16string_view QStringView::operator basic_string_view() const
    view = self.uglySide.call(
        'ritual_ZNK11QStringViewcvSt17basic_string_viewIDsSt11char_traitsID'
        'sEEEv')
    try:
      size = Rituals.callFrom(
          'QtCore', 'ritual_cute_string_view_std_u16string_view_size', view)
      if not size:
        return ''
      data = Rituals.callFrom(
          'QtCore', 'ritual_cute_string_view_std_u16string_view_data', view)
      units = (ctypes.c_char * (2 * size)).from_address(data).raw
    finally:
      Rituals.callFrom(
          'QtCore', 'ritual_drop_QStringView__std_u16string_view', view)
    #  C++'s 'char16_t' keeps its low byte first where the machine does.
    order = 'le' if sys.byteorder == 'little' else 'be'
    return units.decode('utf-16-%s' % order, 'surrogatepass')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __iter__(self) -> Iterator[QChar]:
    """
    Gives each element in turn, as 'at' gives it, from the first up to the
    count 'size' gives. Qt goes through them by 'begin()' and 'end()', whose
    iterators have no cute class: this stands in for them.
    """
    for index in range(self.size()):
      yield self.at(index)

  def __reversed__(self) -> Iterator[QChar]:
    """
    Gives each element in turn, as 'at' gives it, from the last down to the
    first. Qt goes through them backwards by 'rbegin()' and 'rend()', whose
    iterators have no cute class: this stands in for them.
    """
    for index in range(self.size() - 1, -1, -1):
      yield self.at(index)

  @overload(int)
  def __getitem__(self, n: int) -> QChar:
    """
    Calls Qt's 'QChar QStringView::operator[](qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#operator[]

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QStringView::operator[](qsizetype n) const
    address = self.uglySide.call('ritual_ZNK11QStringViewixEx', n)
    from . import QChar
    return QChar._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStringView::QStringView()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#QStringView
    """
    #  QStringView::QStringView()
    self._noteCreation(QStringView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QStringViewC1Ev',
    ))

  @overload(str)
  def __init__(self, other: str) -> None:
    """
    Notes what was given, for Qt's 'QStringView::QStringView(const
    QStringView &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#QStringView

    Parameters
    ----------

    other : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QStringView::QStringView(const QStringView &other)
    self._noteCreation(QStringView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QStringViewC1ERKS_', other,
    ))

  @overload(WAIT['QtPrivate.QXmlString'])
  def __init__(self, other: object) -> None:
    """
    Notes what was given, for Qt's 'QStringView
    QtPrivate::QXmlString::operator QStringView() const', which is called
    at the first use: a view of the letters the QXmlString holds, read
    where they are, as C++ makes it unasked wherever a QStringView is
    taken. Written by hand, on the ritual written by hand
    'ritual_cute_xml_string_string_view'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html

    Parameters
    ----------

    other : QtPrivate.QXmlString
      The text, which the view keeps for as long as it lives.
    """
    #  QStringView QtPrivate::QXmlString::operator QStringView() const
    self._noteCreation(QStringView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_cute_xml_string_string_view',
        self._valueOf(other),
    ))
    self.__kept_bytes__ = (other,)

  @overload(WAIT['QStringRef'])
  def __init__(self, other: object) -> None:
    """
    Notes what was given, for Qt's 'QStringView QStringRef::operator
    QStringView() const', of QtCore5Compat, which is called at the first
    use: a view of the letters the QStringRef reads, where they are, or
    the null view for a null QStringRef, as C++ makes it unasked wherever
    a QStringView is taken. Written by hand, on the ritual written by hand
    'ritual_cute_string_ref_string_view' of QtCore5Compat.

    Qt's own words: https://doc.qt.io/qt-6/qstringref.html

    Parameters
    ----------

    other : QStringRef
      The reference, which the view keeps for as long as it lives. As in
      C++, the QString the QStringRef reads must live as long as the view.
    """
    #  QStringView QStringRef::operator QStringView() const
    self._noteCreation(QStringView, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_cute_string_ref_string_view',
        self._valueOf(other),
    ))
    self.__kept_bytes__ = (other,)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  def truncate(self, n: int) -> None:
    """
    Calls Qt's 'void QStringView::truncate(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#truncate

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  void QStringView::truncate(qsizetype n)
    self.uglySide.call('ritual_ZN11QStringView8truncateEx', n)

  @overload(int)
  def chop(self, n: int) -> None:
    """
    Calls Qt's 'void QStringView::chop(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#chop

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  void QStringView::chop(qsizetype n)
    self.uglySide.call('ritual_ZN11QStringView4chopEx', n)

  @overload(int)
  def slice(self, pos: int) -> Optional[QStringView]:
    """
    Calls Qt's 'QStringView &QStringView::slice(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    Optional[QStringView]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QStringView &QStringView::slice(qsizetype pos)
    address = self.uglySide.call('ritual_ZN11QStringView5sliceEx', pos)
    return QStringView._cuteAt(address)

  @overload(int, int)
  def slice(self, pos: int, n: int) -> Optional[QStringView]:
    """
    Calls Qt's 'QStringView &QStringView::slice(qsizetype pos, qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    Optional[QStringView]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QStringView &QStringView::slice(qsizetype pos, qsizetype n)
    address = self.uglySide.call('ritual_ZN11QStringView5sliceExx', pos, n)
    return QStringView._cuteAt(address)

  @overload()
  @overload(int)
  @overload(int, int)
  def verify(self, pos: int = 0, n: int = 1) -> None:
    """
    Calls Qt's 'void QStringView::verify(qsizetype pos, qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#verify

    Parameters
    ----------

    pos : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  void QStringView::verify(qsizetype pos, qsizetype n) const
    self.uglySide.call('ritual_ZNK11QStringView6verifyExx', pos, n)

  def arg(self, *args: object) -> str:
    """
    Gives the text of this view with its place markers, as '%1' and '%2',
    replaced by the texts given, as Qt's template 'QString
    QStringView::arg<Args...>(Args &&...args) const'. Written by hand: any
    number of arguments is taken, and a QAnyStringView is made of this view
    and of each of them, as Qt's template makes them unasked. The ritual
    written by hand for the 'arg' of QAnyStringView hands them to the
    function Qt's templates of 'arg' all hand them to,
    'QtPrivate::argToQString'.

    The arguments do not go by their place in the call: the first one
    replaces every marker of the lowest number in the text, the second
    one every marker of the next lowest, and so on. A marker no argument
    is left for stays as it is. Where more arguments are given than the
    text has numbers, Qt says so in a warning and uses the first ones.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#arg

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
        'QStringView::arg', self, args)

  @staticmethod
  def crbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QStringView::crbegin() const': gives an
    iterator of C++, 'QStringView::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QStringView.crbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QStringView::crbegin() const': gives an "
        "iterator of C++, 'QStringView::const_reverse_iterator', which has "
        "no cute class: Python goes through it backwards with reversed(x).")

  @staticmethod
  def crend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QStringView::crend() const': gives an
    iterator of C++, 'QStringView::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QStringView.crend' has no cute function yet. Qt's "
        "'const_reverse_iterator QStringView::crend() const': gives an "
        "iterator of C++, 'QStringView::const_reverse_iterator', which has "
        "no cute class: Python goes through it backwards with reversed(x).")

  @staticmethod
  def fromArray(string: object) -> QStringView:
    """
    Gives a view of every letter of an array of letters of two bytes, as
    Qt's template 'QStringView QStringView::fromArray<Char, Size>(const
    Char (&string)[Size])'. Written by hand, on the ritual of Qt's
    constructor of a view from letters and their count, written by hand on
    2026-11-25, which the template hands the array to. The type of the
    letters is the one the array says, as C++ takes it from the argument.
    The size, which C++ knows as it compiles, is the length of what is
    given: a text written in a program of C++ ends with a letter of the
    number 0, which Qt counts in, and a str of Python has no such letter.

    The view keeps what it reads, so the letters live as long as it does.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#fromArray

    Parameters
    ----------

    string : object
      The letters, one of these:

      - a str: its letters as a QString has them, two bytes each, which
        are C++'s 'char16_t';
      - a list or tuple of QChar objects, whose letters are copied;
      - another object with the buffer protocol holding one row of letters
        of two bytes without a sign, C++'s 'ushort', as an array.array of
        'H' or '(ctypes.c_ushort * 3)()'. Memory that can be written is
        read where it is: a later change of it shows in the view, as in
        C++. Python lets no one change its size until the view is gone.

    Returns
    -------

    QStringView
      A new cute QStringView around the view Qt made. Python owns it.

    Raises
    ------

    TypeError
      'string' holds no letters of two bytes. Qt's template refuses the
      letters of one byte that bytes and a bytearray have, and so does
      this.

    ValueError
      The memory is not one piece, or the letters begin at an odd address.
    """
    from . import QAnyStringView
    #  Qt's QAnyStringView reads an array the same way; it takes letters of
    #  one byte as well, which are refused here.
    address, size, _, keeper = QAnyStringView._findLetterRow(
        'QStringView::fromArray', string, False)
    #  QStringView::QStringView<char16_t>(const char16_t *str, qsizetype
    #      len)
    made = Rituals.callFrom(
        'QtCore', 'ritual_ZN11QStringViewC1IDsLb1EEEPKT_x', address, size)
    view = QStringView._cuteOwning(made)
    view.__kept_bytes__ = (keeper,)
    return view

  @staticmethod
  def rbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QStringView::rbegin() const': gives an
    iterator of C++, 'QStringView::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QStringView.rbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QStringView::rbegin() const': gives an "
        "iterator of C++, 'QStringView::const_reverse_iterator', which has "
        "no cute class: Python goes through it backwards with reversed(x).")

  @staticmethod
  def rend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QStringView::rend() const': gives an
    iterator of C++, 'QStringView::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QStringView.rend' has no cute function yet. Qt's "
        "'const_reverse_iterator QStringView::rend() const': gives an "
        "iterator of C++, 'QStringView::const_reverse_iterator', which has "
        "no cute class: Python goes through it backwards with reversed(x).")

  @overload(object)
  @overload(object, Qt.SplitBehavior)
  @overload(object, Qt.SplitBehavior, Qt.CaseSensitivity)
  def tokenize(
      self,
      needle: object,
      sb: Qt.SplitBehavior = Qt.SplitBehavior.KeepEmptyParts,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> List[str]:
    """
    Splits this text at every place a separator stands, and gives the
    parts, as Qt's template 'auto QStringView::tokenize<Needle,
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

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#tokenize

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

    List[str]
      The parts in their order, each the text Qt gave back.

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
    needle, needleSize = QStringView._findTokenNeedle(needle)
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
      if token or not skips:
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
  ) -> List[str]:
    """
    Splits this text at every place a separator stands, with the two flags
    in the other order, which Qt's template 'auto
    QStringView::tokenize<Needle, Flags...>(Needle &&needle, Flags...flags)
    const' takes as well. Written by hand, on the form with 'sb' first;
    see there.

    Qt's own words: https://doc.qt.io/qt-6/qstringview.html#tokenize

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

    List[str]
      The parts in their order, each the text Qt gave back.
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
    from . import QChar, QLatin1Char, QLatin1String, QString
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
    infoSpec = """Qt's 'QStringView::tokenize' takes a separator that is
    a text of two bytes a letter or of Latin-1, or one letter: a str, a
    QString, a QStringView, a QLatin1String, a QChar or a QLatin1Char;
    not a '%s'."""
    raise TypeError(' '.join((infoSpec % type(needle).__name__).split()))


#  Qt's 'QList<QStringView>': the list of QStringView, which
#  'QList[QStringView]' gives. It is made here, so that there is one as soon
#  as there can be a QStringView.
QList.createSpecialization(
    QStringView, 'value',
    make='ritual_list_make_QStringView',
    add='ritual_list_add_QStringView',
    size='ritual_list_size_QStringView',
    at='ritual_list_at_QStringView',
    drop='ritual_list_drop_QStringView',
)
