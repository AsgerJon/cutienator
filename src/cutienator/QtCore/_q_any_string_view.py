"""
QAnyStringView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qanystringview.h, Qt 6.12.0. Changes made here are lost, save
#  '_argToQStringDispatch', '_createViewOf' (changed by hand again on
#  2026-12-07), '_findLetterRow', 'arg', 'fromArray', 'visit', written by
#  hand on 2026-12-06, '_fromCharInternal' (named fromCharInternal until
#  2026-12-08), and '__init__' (its form taking a text changed by hand on
#  2026-12-14), '__implicit_from__', written by hand on 2026-12-07, and
#  '__eq__', '__ne__', '__lt__', '__gt__', '__le__', '__ge__',
#  '_compareText', written by hand on 2026-12-17, and '__len__', written by
#  hand on 2026-12-17, and 'front', 'back', 'first', 'last', 'sliced',
#  'slice', 'chopped', 'chop', 'truncate', written by hand on 2026-12-17, and
#  '__init__', written by hand on 2026-12-25, and '__init__', written by hand
#  on 2026-12-25, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING
from worktoy.core.sentinels import THIS

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Never, Optional, Tuple, Union

  from . import QByteArray, QChar, QLatin1Char, QLatin1String
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QChar = WAIT['QChar']
  QLatin1Char = WAIT['QLatin1Char']
  QLatin1String = WAIT['QLatin1String']


class QAnyStringView(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAnyStringView: a plain Python object standing in
  front of one C++ QAnyStringView.

  C++ hands a QAnyStringView around as a copy, so every C++ QAnyStringView
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QAnyStringView that has a ritual and that Python can
  call so far, 30 names in all: 'mid', 'left', 'right', 'sliced', 'first',
  'last', 'chopped', 'slice', 'truncate', 'chop', 'toString', 'size', 'data',
  'compare', 'equal', 'front', 'back', 'empty', 'size_bytes', 'max_size',
  'isNull', 'isEmpty', 'length', 'arg', '__eq__', '__ne__', '__lt__',
  '__gt__', '__le__', '__ge__'. It can be made from Python, in 5 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAnyStringView::QAnyStringView(std::nullptr_t a0)': takes in Python
    what 'QAnyStringView::QAnyStringView()' takes.
  - Qt's 'QAnyStringView::QAnyStringView(QStringView v)': takes in Python
    what 'QAnyStringView::QAnyStringView(const QString &str)' takes.
  - Qt's 'QDebug operator<<(QDebug d, QAnyStringView s)': an operator between
    other classes, written inside this one.
  - Qt's 'q_no_char8_t::QUtf8StringView QAnyStringView::asUtf8StringView()
    const': gives a type Python has no way to take yet.
  - Qt's 'QAnyStringView::QAnyStringView(const QAnyStringView &other)': takes
    in Python what 'QAnyStringView::QAnyStringView(const QString &str)'
    takes.
  - Qt's 'QAnyStringView::~QAnyStringView()': the destructor: Python removes
    its C++ QAnyStringView by it, and has no other use for it.

  What has no ritual
  ------------------

  17 of the 74 functions Qt declares: 17 a template. One more template,
  'arg', has a ritual written by hand.

  What to expect
  --------------

  - The C++ QAnyStringView is created at the first use, not by
    'QAnyStringView(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAnyStringView back gives a copy the ritual made for
    Python, in a new cute QAnyStringView.
  - Each name of Qt's QAnyStringView that has no cute function yet,
    'asUtf8StringView', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  - Qt's template taking any number of arguments, 'arg', is written by
    hand, on a ritual written by hand: each argument is what C++ makes a
    QAnyStringView of unasked, a str, bytes, a text or a letter of Qt, as
    "view.arg('a', b'b', QLatin1String('c'))". A number is refused with
    'TypeError', as C++ refuses it, and never reaches C++.
  - Qt's template taking an array of letters, 'fromArray', is written by
    hand, on the rituals of Qt's constructors from letters and their
    count: the size of the array is the length of what is given, as
    "fromArray('abc')" or "fromArray(b'abc')". The view given keeps what
    it reads. A letter given to 'arg', a QChar, a QLatin1Char or a sized
    number, is made a view of one letter, as C++ does unasked.
  - Qt's template taking a function, 'visit', is written by hand, in Python
    on the cute functions of this class: any callable is taken and called
    once, with a str for a view of UTF-16, a QLatin1String for one of
    Latin-1, and bytes for one of UTF-8, as 'view.visit(len)'.
  - The conversion operator to QAnyStringView of QtCore5Compat's
    QStringRef is written by hand, as one more way of '__init__':
    'QAnyStringView(ref)' makes a view of the letters the QStringRef
    reads, which keeps the QStringRef for as long as it lives. 'arg' takes
    a QStringRef, by '_createViewOf', as C++ does. Where Qt takes a
    QAnyStringView elsewhere, a cute function takes a str today and
    refuses a QStringRef: give it 'str(QStringView(ref))' there.
  """

  class Tag(CuteNum):
    """
    The enum 'QAnyStringView::Tag' of Qt, with the 4 names Qt gives in it.
    """

    Utf8 = Kee[int](0)
    Latin1 = Kee[int](4611686018427387904)
    Utf16 = Kee[int](9223372036854775808)
    Unused = Kee[int](13835058055282163712)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str, str)
  @overload(str, str, Qt.CaseSensitivity)
  def compare(
      lhs: str,
      rhs: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QAnyStringView::compare(QAnyStringView lhs,
    QAnyStringView rhs, Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#compare

    Parameters
    ----------

    lhs : str
      Passed on as it is: a QString is made of it for the call.

    rhs : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QAnyStringView::compare(QAnyStringView lhs, QAnyStringView rhs,
    #      Qt::CaseSensitivity cs)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QAnyStringView7compareES_S_N2Qt15CaseSensitivityE',
        lhs, rhs, cs.value,
    )

  @staticmethod
  @overload(str, str)
  def equal(lhs: str, rhs: str) -> bool:
    """
    Calls Qt's 'bool QAnyStringView::equal(QAnyStringView lhs, QAnyStringView
    rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#equal

    Parameters
    ----------

    lhs : str
      Passed on as it is: a QString is made of it for the call.

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QAnyStringView::equal(QAnyStringView lhs, QAnyStringView rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringView5equalES_S_', lhs, rhs,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAnyStringView'

  #  What C++ makes a QAnyStringView of, unasked, where a QAnyStringView is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QAnyStringView is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QByteArray', 'str', 'QLatin1String', 'QStringRef',)

  #  Qt's '~QAnyStringView()'. Naming it makes this a value class: Python
  #  owns every C++ QAnyStringView behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QAnyStringViewD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  @overload(int, int)
  def mid(self, pos: int, n: int = -1) -> str:
    """
    Calls Qt's 'QAnyStringView QAnyStringView::mid(qsizetype pos, qsizetype
    n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#mid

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
    #  QAnyStringView QAnyStringView::mid(qsizetype pos, qsizetype n) const
    return self.uglySide.call('ritual_ZNK14QAnyStringView3midExx', pos, n)

  @overload(int)
  def left(self, n: int) -> str:
    """
    Calls Qt's 'QAnyStringView QAnyStringView::left(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#left

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QAnyStringView QAnyStringView::left(qsizetype n) const
    return self.uglySide.call('ritual_ZNK14QAnyStringView4leftEx', n)

  @overload(int)
  def right(self, n: int) -> str:
    """
    Calls Qt's 'QAnyStringView QAnyStringView::right(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#right

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QAnyStringView QAnyStringView::right(qsizetype n) const
    return self.uglySide.call('ritual_ZNK14QAnyStringView5rightEx', n)

  @overload(int)
  def sliced(self, pos: int) -> str:
    """
    Calls Qt's 'QAnyStringView QAnyStringView::sliced(qsizetype pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QAnyStringView QAnyStringView::sliced(qsizetype pos) const
    self._checkPart(pos, 0, self.size())
    return self.uglySide.call('ritual_ZNK14QAnyStringView6slicedEx', pos)

  @overload(int, int)
  def sliced(self, pos: int, n: int) -> str:
    """
    Calls Qt's 'QAnyStringView QAnyStringView::sliced(qsizetype pos,
    qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#sliced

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

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QAnyStringView QAnyStringView::sliced(qsizetype pos, qsizetype n)
    #      const
    self._checkPart(pos, n, self.size())
    return self.uglySide.call('ritual_ZNK14QAnyStringView6slicedExx', pos, n)

  @overload(int)
  def first(self, n: int) -> str:
    """
    Calls Qt's 'QAnyStringView QAnyStringView::first(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#first

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QAnyStringView QAnyStringView::first(qsizetype n) const
    self._checkPart(0, n, self.size())
    return self.uglySide.call('ritual_ZNK14QAnyStringView5firstEx', n)

  @overload(int)
  def last(self, n: int) -> str:
    """
    Calls Qt's 'QAnyStringView QAnyStringView::last(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#last

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QAnyStringView QAnyStringView::last(qsizetype n) const
    self._checkPart(0, n, self.size())
    return self.uglySide.call('ritual_ZNK14QAnyStringView4lastEx', n)

  @overload(int)
  def chopped(self, n: int) -> str:
    """
    Calls Qt's 'QAnyStringView QAnyStringView::chopped(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#chopped

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QAnyStringView QAnyStringView::chopped(qsizetype n) const
    self._checkPart(0, n, self.size())
    return self.uglySide.call('ritual_ZNK14QAnyStringView7choppedEx', n)

  def toString(self) -> str:
    """
    Calls Qt's 'QString QAnyStringView::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAnyStringView::toString() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView8toStringEv')

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QAnyStringView::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#size
    """
    #  qsizetype QAnyStringView::size() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView4sizeEv')

  def data(self) -> Optional[int]:
    """
    Calls Qt's 'const void *QAnyStringView::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#data

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const void *', as a number; None when Qt
      gave back no address.
    """
    #  const void *QAnyStringView::data() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView4dataEv')

  def front(self) -> QChar:
    """
    Calls Qt's 'QChar QAnyStringView::front() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#front

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is none, as the text is empty. Qt itself does not look.
    """
    #  QChar QAnyStringView::front() const
    self._placeAt(0, self.size())
    address = self.uglySide.call('ritual_ZNK14QAnyStringView5frontEv')
    from . import QChar
    return QChar._cuteOwning(address)

  def back(self) -> QChar:
    """
    Calls Qt's 'QChar QAnyStringView::back() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#back

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is none, as the text is empty. Qt itself does not look.
    """
    #  QChar QAnyStringView::back() const
    self._placeAt(0, self.size())
    address = self.uglySide.call('ritual_ZNK14QAnyStringView4backEv')
    from . import QChar
    return QChar._cuteOwning(address)

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QAnyStringView::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#empty
    """
    #  bool QAnyStringView::empty() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView5emptyEv')

  def size_bytes(self) -> int:
    """
    Calls Qt's 'qsizetype QAnyStringView::size_bytes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#size_bytes
    """
    #  qsizetype QAnyStringView::size_bytes() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView10size_bytesEv')

  def max_size(self) -> int:
    """
    Calls Qt's 'qsizetype QAnyStringView::max_size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#max_size
    """
    #  qsizetype QAnyStringView::max_size() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView8max_sizeEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QAnyStringView::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#isNull
    """
    #  bool QAnyStringView::isNull() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView6isNullEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QAnyStringView::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#isEmpty
    """
    #  bool QAnyStringView::isEmpty() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView7isEmptyEv')

  def length(self) -> int:
    """
    Calls Qt's 'qsizetype QAnyStringView::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#length
    """
    #  qsizetype QAnyStringView::length() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView6lengthEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __eq__(self, other: object) -> Any:
    """
    Says whether the text is the same as another, letter by letter: Qt's
    'bool operator==(const QAnyStringView &lhs, const QAnyStringView &rhs)',
    and its forms for the other texts. Written by hand on 2026-12-17.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#operator==

    Parameters
    ----------

    other : object
      A QAnyStringView, or what one is made of: a str, a QString, a
      QStringView, a QLatin1String, a QChar, a QByteArray, a QByteArrayView
      or bytes, whose bytes are read as UTF-8.

    Returns
    -------

    Any
      True or False; NotImplemented for anything that is no text, as a
      number or None, which Python takes for another thing than this.
    """
    #  bool operator==(const QAnyStringView &lhs, const QAnyStringView &rhs)
    return self._compareText(other, {
        'QAnyStringView': 'ritual_ZeqRK14QAnyStringViewS1_',
    })

  def __ne__(self, other: object) -> Any:
    """
    Says whether the text is another than the one given: Qt's 'bool
    operator!=(const QAnyStringView &lhs, const QAnyStringView &rhs)'.
    Written by hand on 2026-12-17; see '__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#operator!=
    """
    #  bool operator!=(const QAnyStringView &lhs, const QAnyStringView &rhs)
    return self._compareText(other, {
        'QAnyStringView': 'ritual_ZneRK14QAnyStringViewS1_',
    })

  def __lt__(self, other: object) -> Any:
    """
    Compares the text with another by the numbers of their letters, as C++
    sorts them: Qt's 'bool operator<(const QAnyStringView &lhs, const
    QAnyStringView &rhs)'. 'localeAwareCompare' sorts as people do. Written
    by hand on 2026-12-17; see '__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#operator<
    """
    #  bool operator<(const QAnyStringView &lhs, const QAnyStringView &rhs)
    return self._compareText(other, {
        'QAnyStringView': 'ritual_ZltRK14QAnyStringViewS1_',
    })

  def __gt__(self, other: object) -> Any:
    """
    Compares the text with another by the numbers of their letters, as C++
    sorts them: Qt's 'bool operator>(const QAnyStringView &lhs, const
    QAnyStringView &rhs)'. 'localeAwareCompare' sorts as people do. Written
    by hand on 2026-12-17; see '__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#operator>
    """
    #  bool operator>(const QAnyStringView &lhs, const QAnyStringView &rhs)
    return self._compareText(other, {
        'QAnyStringView': 'ritual_ZgtRK14QAnyStringViewS1_',
    })

  def __le__(self, other: object) -> Any:
    """
    Compares the text with another by the numbers of their letters, as C++
    sorts them: Qt's 'bool operator<=(const QAnyStringView &lhs, const
    QAnyStringView &rhs)'. 'localeAwareCompare' sorts as people do. Written
    by hand on 2026-12-17; see '__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#operator<=
    """
    #  bool operator<=(const QAnyStringView &lhs, const QAnyStringView &rhs)
    return self._compareText(other, {
        'QAnyStringView': 'ritual_ZleRK14QAnyStringViewS1_',
    })

  def __ge__(self, other: object) -> Any:
    """
    Compares the text with another by the numbers of their letters, as C++
    sorts them: Qt's 'bool operator>=(const QAnyStringView &lhs, const
    QAnyStringView &rhs)'. 'localeAwareCompare' sorts as people do. Written
    by hand on 2026-12-17; see '__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#operator>=
    """
    #  bool operator>=(const QAnyStringView &lhs, const QAnyStringView &rhs)
    return self._compareText(other, {
        'QAnyStringView': 'ritual_ZgeRK14QAnyStringViewS1_',
    })

  def __len__(self) -> int:
    """Gives how many letters it views, as 'size()'. Written by hand."""
    return self.size()

  def _compareText(self, other: object, rituals: Dict[str, str]) -> Any:
    """Compares the text with another, of which a QAnyStringView is made, or
    gives NotImplemented for what is no text. Written by hand on
    2026-12-17."""
    from . import QByteArray, QByteArrayView, QChar, QLatin1String, QString
    from . import QStringView
    if isinstance(other, (bytes, bytearray)):
      other = QByteArray(bytes(other))
    elif isinstance(other, QChar):
      other = QString(other)
    elif isinstance(other, QByteArrayView):
      other = other.toByteArray()
    if isinstance(other, (QByteArray, QLatin1String)):
      other = QAnyStringView(other)
    if isinstance(other, QAnyStringView):
      other = other.toString()
    elif not isinstance(other, (str, QString, QStringView)):
      return NotImplemented
    #  This ritual takes a QAnyStringView as a text of Python.
    return Rituals.callFrom(
        'QtCore', rituals['QAnyStringView'], self.toString(), str(other),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QAnyStringView::QAnyStringView()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#QAnyStringView
    """
    #  QAnyStringView::QAnyStringView()
    self._noteCreation(QAnyStringView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringViewC1Ev',
    ))

  @overload(QByteArray)
  def __init__(self, str: QByteArray) -> None:
    """
    Calls Qt's 'QAnyStringView::QAnyStringView(const QByteArray &str)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#QAnyStringView

    Parameters
    ----------

    str : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    from . import QByteArray
    #  A copy shares the memory until the QByteArray is changed, and keeps it
    #  for the view from then on.
    held = QByteArray(str)
    #  QAnyStringView::QAnyStringView(const QByteArray &str)
    self._noteCreation(QAnyStringView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringViewC1ERK10QByteArray',
        self._valueOf(held),
    ))
    self._getUglySide()
    self.__kept_bytes__ = (held, str)

  @overload(str)
  def __init__(self, str: str) -> None:
    """
    Notes what was given, for Qt's 'QAnyStringView::QAnyStringView(const
    QString &str)', which is called at the first use: a view of the
    letters of a text of Python, on the constructor that one hands the
    letters and their count to.

    A view reads letters it does not own. Python's text keeps its letters
    in a shape of its own, so the view keeps them itself, two bytes each
    as Qt reads them, for as long as it lives. Written by hand on
    2026-12-14 (the ledger's P94): until then Qt was handed a QString made
    of the text for the one call, and the view went on reading where that
    had been.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#QAnyStringView

    Parameters
    ----------

    str : str
      The text. Half of a pair of surrogates it holds stays as it is.
    """
    import sys
    order = 'utf-16-le' if sys.byteorder == 'little' else 'utf-16-be'
    letters = str.encode(order, 'surrogatepass')
    #  Two bytes of zero after the last letter, as Qt's own texts have.
    keeper = ctypes.create_string_buffer(letters, len(letters) + 2)
    self.__kept_bytes__ = (keeper,)
    where, size = ctypes.addressof(keeper), len(letters) // 2
    #  QAnyStringView::QAnyStringView<char16_t, true>(const char16_t *str,
    #      qsizetype len)
    self._noteCreation(QAnyStringView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringViewC1IDsLb1EEEPKDsx', where, size,
    ))

  @overload(QLatin1String)
  def __init__(self, str: QLatin1String) -> None:
    """
    Calls Qt's 'QAnyStringView::QAnyStringView(QLatin1StringView str)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#QAnyStringView

    Parameters
    ----------

    str : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  QAnyStringView::QAnyStringView(QLatin1StringView str)
    self._noteCreation(QAnyStringView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringViewC1E13QLatin1String',
        self._valueOf(str),
    ))
    self._getUglySide()
    #  It views what the other one does, and holds it.
    self.__kept_bytes__ = (str, *(str.__kept_bytes__ or ()))

  @overload(WAIT['QStringRef'])
  def __init__(self, other: object) -> None:
    """
    Notes what was given, for Qt's 'QAnyStringView QStringRef::operator
    QAnyStringView() const', of QtCore5Compat, which is called at the
    first use: a view of the letters of UTF-16 the QStringRef reads,
    where they are, or the null view for a null QStringRef, as C++ makes
    it unasked wherever a QAnyStringView is taken. Written by hand, on
    the ritual written by hand 'ritual_cute_string_ref_any_string_view'
    of QtCore5Compat.

    Qt's own words: https://doc.qt.io/qt-6/qstringref.html

    Parameters
    ----------

    other : QStringRef
      The reference, which the view keeps for as long as it lives. As in
      C++, the QString the QStringRef reads must live as long as the view.
    """
    #  QAnyStringView QStringRef::operator QAnyStringView() const
    self._noteCreation(QAnyStringView, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_cute_string_ref_any_string_view',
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
  def slice(self, pos: int) -> Optional[QAnyStringView]:
    """
    Calls Qt's 'QAnyStringView &QAnyStringView::slice(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    Optional[QAnyStringView]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QAnyStringView &QAnyStringView::slice(qsizetype pos)
    self._checkPart(pos, 0, self.size())
    address = self.uglySide.call('ritual_ZN14QAnyStringView5sliceEx', pos)
    return QAnyStringView._cuteAt(address)

  @overload(int, int)
  def slice(self, pos: int, n: int) -> Optional[QAnyStringView]:
    """
    Calls Qt's 'QAnyStringView &QAnyStringView::slice(qsizetype pos,
    qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    Optional[QAnyStringView]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QAnyStringView &QAnyStringView::slice(qsizetype pos, qsizetype n)
    self._checkPart(pos, n, self.size())
    address = self.uglySide.call(
        'ritual_ZN14QAnyStringView5sliceExx', pos, n,
    )
    return QAnyStringView._cuteAt(address)

  @overload(int)
  def truncate(self, n: int) -> None:
    """
    Calls Qt's 'void QAnyStringView::truncate(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#truncate

    Parameters
    ----------

    n : int
      Passed on as it is.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  void QAnyStringView::truncate(qsizetype n)
    self._checkPart(0, n, self.size())
    self.uglySide.call('ritual_ZN14QAnyStringView8truncateEx', n)

  @overload(int)
  def chop(self, n: int) -> None:
    """
    Calls Qt's 'void QAnyStringView::chop(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#chop

    Parameters
    ----------

    n : int
      Passed on as it is.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  void QAnyStringView::chop(qsizetype n)
    self._checkPart(0, n, self.size())
    self.uglySide.call('ritual_ZN14QAnyStringView4chopEx', n)

  def arg(self, *args: object) -> str:
    """
    Gives the text of this view with its place markers, as '%1' and '%2',
    replaced by the texts given, as Qt's template 'QString
    QAnyStringView::arg<Args...>(Args &&...args) const'. Written by hand:
    any number of arguments is taken, each made into the QAnyStringView
    C++ makes of it unasked, and a ritual written by hand hands them to
    the function Qt's template hands them to, 'QtPrivate::argToQString'.

    The arguments do not go by their place in the call: the first one
    replaces every marker of the lowest number in the text, the second
    one every marker of the next lowest, and so on. A marker no argument
    is left for stays as it is. Where more arguments are given than the
    text has numbers, Qt says so in a warning and uses the first ones.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#arg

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
    return QAnyStringView._argToQStringDispatch(
        'QAnyStringView::arg', self, args)

  @staticmethod
  def _argToQStringDispatch(taker: str, pattern: object, args: tuple) -> str:
    """Fills the place markers of a text with the texts given, for the
    function named 'taker', as Qt's 'QtPrivate::argToQStringDispatch',
    which the templates of 'arg' of Qt's QAnyStringView, QStringView and
    QLatin1String all hand their text and their arguments to. Written by
    hand: a QAnyStringView is made of the text and of each argument, as
    C++ makes them unasked, and the ritual written by hand hands their
    addresses to Qt's 'QtPrivate::argToQString'.

    Raises
    ------

    TypeError
      C++ makes no QAnyStringView of the text or of an argument.
    """
    views = [QAnyStringView._createViewOf(taker, pattern)]
    for arg in args:
      views.append(QAnyStringView._createViewOf(taker, arg))
    #  The ritual takes the addresses of the views of the arguments, as an
    #  array, and their count. 'views' holds the views, and each view what
    #  it reads, until the ritual has run.
    addresses = [
        CuteMixin._valueOf(view, 'QAnyStringView') for view in views[1:]]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_any_string_view_arg',
        CuteMixin._valueOf(views[0]), ctypes.addressof(array),
        len(addresses))

  @staticmethod
  def _createViewOf(taker: str, value: object) -> QAnyStringView:
    """Gives the QAnyStringView C++ makes unasked of a value handed to
    Qt's function named 'taker' where that takes a QAnyStringView, by
    the constructor Qt's QAnyStringView has for the type of the value. A
    QAnyStringView is given as it is, and None, C++'s 'nullptr', is the
    view of nothing. A view made here keeps what it reads, so the letters
    live as long as it does. Written by hand.

    Raises
    ------

    TypeError
      C++ makes no QAnyStringView of the value, as of a number.
    """
    from ..cute import qint16, quint8, quint16
    from . import QByteArray, QByteArrayView, QChar, QLatin1Char
    from . import QLatin1String, QString, QStringView
    if isinstance(value, QAnyStringView):
      return value
    if value is None:
      #  QAnyStringView::QAnyStringView(std::nullptr_t), which C++ takes
      #  for 'nullptr' unasked, as for a 'const char *' of nothing.
      return QAnyStringView()
    if isinstance(value, (str, bytes, bytearray)):
      #  QAnyStringView::QAnyStringView(const QString &str) and
      #  QAnyStringView::QAnyStringView(const QByteArray &str): the
      #  letters and their count, as 'fromArray' takes them.
      return QAnyStringView.fromArray(value)
    if isinstance(value, (QChar, quint16, quint8)):
      #  QAnyStringView::QAnyStringView<Char, true>(const Char &c)
      return QAnyStringView._fromCharInternal(value)
    if isinstance(value, (QLatin1Char, QChar.SpecialCharacter, qint16)):
      #  QAnyStringView::QAnyStringView<Char, true>(Char ch, QCharContainer
      #      &&capacity): Qt makes a QChar of the letter, and the view
      #  reads that QChar.
      if isinstance(value, QLatin1Char):
        number = value.unicode()
      elif isinstance(value, qint16):
        number = int(value) & 0xFFFF
      else:
        number = value.value & 0xFFFF
      return QAnyStringView._fromCharInternal(
          QChar(number & 0xFF, number >> 8))
    if isinstance(value, QByteArray):
      #  QAnyStringView::QAnyStringView(const QByteArray &str)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1ERK10QByteArray',
          CuteMixin._valueOf(value))
    elif isinstance(value, QLatin1String):
      #  QAnyStringView::QAnyStringView(QLatin1StringView str)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1E13QLatin1String',
          CuteMixin._valueOf(value))
    elif isinstance(value, (QString, QStringView)):
      #  QAnyStringView::QAnyStringView(const QString &str) and
      #  QAnyStringView::QAnyStringView(QStringView v), each of which
      #  hands on where the letters begin and their count:
      #  QAnyStringView::QAnyStringView<char16_t, true>(const char16_t
      #      *str, qsizetype len)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1IDsLb1EEEPKDsx',
          value.utf16(), value.size())
    elif isinstance(value, QByteArrayView):
      #  QAnyStringView::QAnyStringView<Container, true>(const Container
      #      &c), which hands on where the bytes begin and their count:
      #  QAnyStringView::QAnyStringView<char, true>(const char *str,
      #      qsizetype len)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1IcLb1EEEPKcx',
          ctypes.c_char_p(value.data()), value.size())
    elif any(getattr(cls, '__qt_class__', None) == 'QStringRef'
             for cls in type(value).__mro__):
      #  QStringRef::operator QAnyStringView() const, of QtCore5Compat,
      #  which C++ calls unasked; see '__init__'. Added by hand on
      #  2026-12-07.
      return QAnyStringView(value)
    else:
      infoSpec = """Qt's '%s' takes what C++ makes a QAnyStringView of
      unasked: text, as a str, bytes, a QByteArray, a QLatin1String or a
      QStringRef, or one letter, as a QChar; not a '%s'. A number is given
      as its text, as 'str(5)'."""
      info = infoSpec % (taker, type(value).__name__)
      raise TypeError(' '.join(info.split()))
    view = QAnyStringView._cuteOwning(made)
    view.__kept_bytes__ = (value,)
    return view

  @staticmethod
  def fromArray(string: object) -> QAnyStringView:
    """
    Gives a view of every letter of an array of letters, as Qt's template
    'QAnyStringView QAnyStringView::fromArray<Char, Size>(const Char
    (&string)[Size])'. Written by hand, on the rituals of Qt's constructor
    of a view from letters and their count, written by hand on 2026-11-25,
    which the template hands the array to. The type of the letters is the
    one the array says, as C++ takes it from the argument: letters of two
    bytes make a view of UTF-16, letters of one byte a view of UTF-8. The
    size, which C++ knows as it compiles, is the length of what is given:
    a text written in a program of C++ ends with a letter of the number 0,
    which Qt counts in, and a str of Python has no such letter.

    The view keeps what it reads, so the letters live as long as it does.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#fromArray

    Parameters
    ----------

    string : object
      The letters, one of these:

      - a str: its letters as a QString has them, two bytes each, which
        are C++'s 'char16_t';
      - a list or tuple of QChar objects, whose letters are copied;
      - bytes or a bytearray: letters of one byte, C++'s 'char';
      - another object with the buffer protocol holding one row of
        letters: of two bytes without a sign, C++'s 'ushort', as an
        array.array of 'H' or '(ctypes.c_ushort * 3)()', or of one byte,
        as an array.array of 'B'.

      Memory that can be written, as a bytearray, is read where it is: a
      later change of it shows in the view, as in C++. Python lets no one
      change its size until the view is gone.

    Returns
    -------

    QAnyStringView
      A new cute QAnyStringView around the view Qt made. Python owns it.

    Raises
    ------

    TypeError
      'string' holds no letters Qt's template takes: it is none of those,
      as a list of numbers or a row of numbers of four bytes.

    ValueError
      The memory is not one piece, or letters of two bytes begin at an odd
      address.
    """
    address, size, twoBytes, keeper = QAnyStringView._findLetterRow(
        'QAnyStringView::fromArray', string)
    if twoBytes:
      #  QAnyStringView::QAnyStringView<char16_t, true>(const char16_t
      #      *str, qsizetype len)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1IDsLb1EEEPKDsx',
          address, size)
    else:
      #  QAnyStringView::QAnyStringView<char, true>(const char *str,
      #      qsizetype len)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1IcLb1EEEPKcx',
          ctypes.c_char_p(address), size)
    view = QAnyStringView._cuteOwning(made)
    view.__kept_bytes__ = (keeper,)
    return view

  @staticmethod
  def _findLetterRow(
      taker: str,
      string: object,
      narrow: bool = True,
  ) -> Tuple[Optional[int], int, bool, Any]:
    """Gives what Qt's templates of 'fromArray' read of an array of
    letters, for the function named 'taker': where the letters begin, how
    many they are, whether each has two bytes and not one, and what holds
    them, which the view made of them keeps. Qt takes letters of two bytes
    as 'QChar', 'ushort' and 'char16_t', and as 'wchar_t' where that has
    two bytes. Where 'narrow' is True, as for Qt's QAnyStringView, letters
    of one byte are taken as well, as 'char', 'uchar' and 'signed char';
    Qt's QStringView refuses those. Written by hand.

    Raises
    ------

    TypeError
      'string' is no str, no list or tuple of QChar objects, and no row of
      letters the function takes with the buffer protocol.

    ValueError
      The memory is not one piece, or letters of two bytes begin at an odd
      address.
    """
    import sys
    from . import QChar
    if isinstance(string, str):
      letters = string.encode(Rituals.__text_encoding__, 'surrogatepass')
      address = CuteMixin._memoryOf(letters)[0]
      return address, len(letters) // 2, True, letters
    if isinstance(string, (list, tuple)):
      for letter in string:
        if not isinstance(letter, QChar):
          infoSpec = """Qt's '%s' takes an array of letters, and a %s is
          one where it holds QChar objects and nothing else; this one
          holds a '%s'."""
          info = infoSpec % (
              taker, type(string).__name__, type(letter).__name__)
          raise TypeError(' '.join(info.split()))
      letters = b''.join(
          letter.unicode().to_bytes(2, sys.byteorder) for letter in string)
      address = CuteMixin._memoryOf(letters)[0]
      return address, len(string), True, letters
    taken = """a str, a list or tuple of QChar objects, or one row of
    letters of two bytes without a sign, as an array.array of 'H'"""
    if narrow:
      taken = """%s; or letters of one byte, as bytes, a bytearray or an
      array.array of 'B'""" % taken
    infoSpec = """Qt's '%s' takes an array of letters: %s. It was given an
    object of the class '%s', %s."""
    name = type(string).__name__
    try:
      view = memoryview(string)
    except TypeError:
      given = 'which has no buffer protocol'
      info = infoSpec % (taker, taken, name, given)
      raise TypeError(' '.join(info.split()))
    #  The letter Python's 'struct' has for what the row holds, after the
    #  sign for the order of bytes of this machine, which some buffers
    #  write: 'H' for C's 'unsigned short', 'u' and 'w' for its 'wchar_t',
    #  and 'c', 'b' and 'B' for its 'char', 'signed char' and 'unsigned
    #  char'.
    order = '<' if sys.byteorder == 'little' else '>'
    letter = view.format.lstrip('@=%s' % order)
    twoBytes = letter in ('H', 'u', 'w') and view.itemsize == 2
    oneByte = letter in ('c', 'b', 'B') and view.itemsize == 1
    if view.ndim != 1 or not (twoBytes or (oneByte and narrow)):
      given = "which holds what has the format '%s' and the shape %s" % (
          view.format, view.shape)
      info = infoSpec % (taker, taken, name, given)
      raise TypeError(' '.join(info.split()))
    address, keeper = CuteMixin._memoryOf(string, None, False)
    if twoBytes and address % 2:
      #  C++ keeps an array of such letters at an even address, and Qt
      #  reads each as one number of two bytes.
      infoSpec = """Qt's '%s' takes letters of two bytes that begin at an
      even address, and this row begins at the address %d."""
      raise ValueError(' '.join((infoSpec % (taker, address)).split()))
    return address, view.nbytes // view.itemsize, twoBytes, keeper

  @staticmethod
  def _fromCharInternal(ch: object) -> QAnyStringView:
    """
    Gives a view of one letter, for '_createViewOf': what Qt's private
    template 'QAnyStringView QAnyStringView::fromCharInternal<Char>(const
    Char &ch)' does, the inner step of Qt's constructor of a view from one
    letter, made on Qt's public constructors (named 'fromCharInternal' and a
    cute function of its own until 2026-12-08; Qt's public API alone). A
    letter of two bytes makes a view of UTF-16, on 'QAnyStringView(const
    char16_t *str, qsizetype len)', and a letter of one byte a view of
    Latin-1, on a QLatin1String of that byte and
    'QAnyStringView(QLatin1StringView)', as Qt's own lines have it.

    The view keeps what it reads, so the letter lives as long as the view
    does.

    Parameters
    ----------

    ch : object
      The letter: a QChar, of two bytes, or a QLatin1Char, of one byte; or
      one of cutienator's sized numbers 'quint16', for C++'s 'ushort' of
      two bytes, and 'quint8', for its 'uchar' of one byte.

    Returns
    -------

    QAnyStringView
      A new cute QAnyStringView around the view Qt made. Python owns it.

    Raises
    ------

    TypeError
      'ch' is none of those. A str is Qt's QString, also one of a single
      letter, and an int is C++'s 'int': Qt's template takes neither.
    """
    import sys
    from ..cute import quint8, quint16
    from . import QChar, QLatin1Char, QLatin1String
    if isinstance(ch, (QChar, quint16)):
      if isinstance(ch, QChar):
        #  The C++ object is the letter: a QChar holds one number of two
        #  bytes and nothing else.
        keeper, address = ch, CuteMixin._valueOf(ch, 'QChar')
      else:
        keeper = int(ch).to_bytes(2, sys.byteorder)
        address = CuteMixin._memoryOf(keeper)[0]
      #  'return {&ch, 1};', which is QAnyStringView::QAnyStringView<
      #      char16_t, true>(const char16_t *str, qsizetype len)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1IDsLb1EEEPKDsx', address, 1)
      view = QAnyStringView._cuteOwning(made)
      view.__kept_bytes__ = (keeper,)
      return view
    if isinstance(ch, QLatin1Char):
      #  A QLatin1Char holds one byte and nothing else.
      letter = ctypes.string_at(CuteMixin._valueOf(ch, 'QLatin1Char'), 1)
    elif isinstance(ch, quint8):
      letter = int(ch).to_bytes(1, sys.byteorder)
    else:
      infoSpec = """Qt's 'QAnyStringView::fromCharInternal' takes one
      letter: a QChar, a QLatin1Char, or a sized number 'quint16', of two
      bytes, or 'quint8', of one byte; not a '%s'."""
      raise TypeError(' '.join((infoSpec % type(ch).__name__).split()))
    #  Qt's private 'return QAnyStringView{&ch, 1, size_t{Tag::Latin1}};'
    #  on its public constructors: QLatin1String::QLatin1String(const char
    #  *s, qsizetype sz), then QAnyStringView::QAnyStringView(
    #  QLatin1StringView str). The QLatin1String and its byte stay with
    #  the view.
    latin = QLatin1String._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_ZN13QLatin1StringC1EPKcx', letter, 1))
    made = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringViewC1E13QLatin1String',
        CuteMixin._valueOf(latin))
    view = QAnyStringView._cuteOwning(made)
    view.__kept_bytes__ = (letter, latin)
    return view

  def visit(self, v: Callable[[Any], Any]) -> Any:
    """
    Calls a function with this view as the view its tag says it is, and
    gives what the function gives, as Qt's template 'decltype(auto)
    QAnyStringView::visit<Visitor>(Visitor &&v) const'. Written by hand,
    on a ritual written by hand that runs Qt's public template with a
    visitor telling Python which view Qt hands it (since 2026-12-08; it
    stood on Qt's private 'isUtf16' and the like before): the function
    of Python is called once, after, so any callable is taken, and what
    it raises is raised here.

    The function is handed, by the tag of the view:

    - of a view of UTF-16, a str;
    - of a view of Latin-1, a QLatin1String of a copy of its letters;
    - of a view of UTF-8, bytes: the letters as UTF-8 has them. Qt hands
      its function a QUtf8StringView there, which has no cute class, and
      bytes are what Python has for such letters.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#visit

    Parameters
    ----------

    v : Callable[[Any], Any]
      The function, called with that one value.

    Returns
    -------

    Any
      What the function gave back.

    Raises
    ------

    TypeException
      'v' cannot be called.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and no new line at the top of the file.
    import sys
    from collections.abc import Callable
    from . import QByteArray, QLatin1String
    if not callable(v):
      raise TypeException('v', v, Callable)
    found = []

    def seen(key: Any, kind: int, data: Any, size: int) -> None:
      """Copies the letters of the view Qt's template hands its visitor,
      while they are there."""
      width = 2 if kind == 16 else 1
      letters = ctypes.string_at(data, size * width) if data else b''
      found.append((kind, letters))

    #  The function of C the visitor of C++ calls, held until the ritual
    #  has run: C++ has its address alone.
    call = ctypes.CFUNCTYPE(
        None, ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p,
        ctypes.c_longlong)(seen)
    #  decltype(auto) QAnyStringView::visit<Visitor>(Visitor &&v) const, by
    #      a ritual written by hand
    self.uglySide.call(
        'ritual_cute_any_string_view_visit',
        ctypes.cast(call, ctypes.c_void_p).value, None)
    kind, letters = found[0]
    if kind == 16:
      return v(letters.decode(
          'utf-16-le' if sys.byteorder == 'little' else 'utf-16-be'))
    if kind == 1:
      return v(QLatin1String(QByteArray(letters)))
    return v(letters)
