"""
QAnyStringView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qanystringview.h, Qt 6.12.0. Changes made here are lost, save
#  '_argToQStringDispatch', '_createViewOf' (changed by hand again on
#  2026-12-07), '_findLetterRow', 'arg', 'encodeType', 'fromArray',
#  'fromCharInternal', 'isAsciiOnlyCharsAtCompileTime',
#  'lengthHelperPointer', 'visit', written by hand on 2026-12-06, and
#  '__init__', '__implicit_from__', written by hand on 2026-12-07 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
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
  from typing import Any, Callable, Never, Optional, Tuple, Union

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
  call so far, 36 names in all: 'toQChar', 'mid', 'left', 'right', 'sliced',
  'first', 'last', 'chopped', 'slice', 'truncate', 'chop', 'toString',
  'size', 'data', 'compare', 'equal', 'front', 'back', 'empty', 'size_bytes',
  'max_size', 'isNull', 'isEmpty', 'length', 'tag', 'isUtf16', 'isUtf8',
  'isLatin1', 'asStringView', 'asLatin1StringView', 'charSize', 'setSize',
  'decreaseSize', 'advanceData', 'verify', 'arg'. It can be made from Python,
  in 6 ways; see '__init__'. The data members of Qt's QAnyStringView that
  Python can read are attributes, 1 in all: 'm_size'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAnyStringView::QAnyStringView(std::nullptr_t a0)': takes in Python
    what 'QAnyStringView::QAnyStringView()' takes.
  - Qt's 'QAnyStringView::QAnyStringView(QStringView v)': takes in Python
    what 'QAnyStringView::QAnyStringView(const QString &str)' takes.
  - Qt's 'bool operator==(const QAnyStringView &lhs, const QAnyStringView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const QAnyStringView &lhs, const QAnyStringView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator<(const QAnyStringView &lhs, const QAnyStringView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator>(const QAnyStringView &lhs, const QAnyStringView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator<=(const QAnyStringView &lhs, const QAnyStringView
    &rhs)': an operator between other classes, written inside this one.
  - Qt's 'bool operator>=(const QAnyStringView &lhs, const QAnyStringView
    &rhs)': an operator between other classes, written inside this one.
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
  - Qt's templates taking their type from an argument, 'encodeType' and its
    inner step 'isAsciiOnlyCharsAtCompileTime', are written by hand, in
    Python as Qt's own lines and on no ritual: the type is that of the text
    given, a str for the letters of a QString or bytes for the letters C
    has, as "encodeType(b'abc', 3)". The inner step says False to every
    call made while a program runs, as Qt's does.
  - Qt's template 'lengthHelperPointer', the inner step of Qt's constructor
    from the address of a text, is written by hand, on the rituals of that
    constructor: it counts the letters of a str or of bytes up to the first
    letter of the number 0, as "lengthHelperPointer('abc')".
  - Qt's template taking any number of arguments, 'arg', is written by
    hand, on a ritual written by hand: each argument is what C++ makes a
    QAnyStringView of unasked, a str, bytes, a text or a letter of Qt, as
    "view.arg('a', b'b', QLatin1String('c'))". A number is refused with
    'TypeError', as C++ refuses it, and never reaches C++.
  - Qt's templates taking an array of letters, 'fromArray', and one letter,
    'fromCharInternal', the inner step of Qt's constructor from a letter,
    are written by hand, on the rituals of Qt's constructors from letters
    and their count: the size of the array is the length of what is given,
    as "fromArray('abc')" or "fromArray(b'abc')", and the letter is a
    QChar, a QLatin1Char or a sized number, as
    'fromCharInternal(quint16(65))'. The view given keeps what it reads.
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

  #  The enums Qt writes inside QAnyStringView, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Tag(CuteNum):
    """
    The enum 'QAnyStringView::Tag' of Qt, with the 4 names Qt gives in it.
    """

    Utf8 = Kee[int](0)
    Latin1 = Kee[int](4611686018427387904)
    Utf16 = Kee[int](9223372036854775808)
    Unused = Kee[int](13835058055282163712)

  #  The classes Qt writes inside QAnyStringView, each a class in here as in
  #  C++.

  class QCharContainer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAnyStringView::QCharContainer: a plain Python
    object standing in front of one C++ QAnyStringView::QCharContainer.

    C++ hands a QAnyStringView::QCharContainer around as a copy, so every C++
    QAnyStringView::QCharContainer behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QAnyStringView::QCharContainer yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QAnyStringView::QCharContainer that Python can read are attributes, 1 in
    all: 'ch'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAnyStringView::QCharContainer::~QCharContainer()': the
      destructor: Python removes its C++ QAnyStringView::QCharContainer by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QAnyStringView::QCharContainer is created at the first use, not
      by 'QAnyStringView::QCharContainer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAnyStringView::QCharContainer back gives a copy
      the ritual made for Python, in a new cute
      QAnyStringView::QCharContainer.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAnyStringView::QCharContainer'

    #  Qt's '~QAnyStringView::QCharContainer()'. Naming it makes this a value
    #  class: Python owns every C++ QAnyStringView::QCharContainer behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QAnyStringView14QCharContainerD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QAnyStringView::QCharContainer, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    ch = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ch.GET
    def _getCh(self) -> QChar:
      """
      Reads Qt's data member 'QChar QAnyStringView::QCharContainer::ch' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QAnyStringView::QCharContainer. It keeps this
      object alive while it is held.
      """
      #  reads the data member QChar QAnyStringView::QCharContainer::ch
      address = self.uglySide.call(
          'ritual_get_14QAnyStringView14QCharContainer2ch',
      )
      from . import QChar
      return QChar._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ch.SET
    def _setCh(self, value: QChar) -> None:
      """
      Writes Qt's data member 'QChar QAnyStringView::QCharContainer::ch'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QChar
      if not isinstance(value, QChar):
        raise TypeException('ch', value, QChar)
      #  writes the data member QChar QAnyStringView::QCharContainer::ch
      self.uglySide.call(
          'ritual_set_14QAnyStringView14QCharContainer2ch',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QCharContainer:
      """
      Gives a new QAnyStringView::QCharContainer made by Qt's copy
      constructor: a C++ QAnyStringView::QCharContainer of its own, which
      Python owns, holding what this one holds.
      """
      return QAnyStringView.QCharContainer(self)

    def __deepcopy__(self, memo: dict) -> QCharContainer:
      """As '__copy__': C++ copies a QAnyStringView::QCharContainer whole."""
      return QAnyStringView.QCharContainer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAnyStringView::QCharContainer::QCharContainer()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qanystringview-qcharcontainer.html
      """
      #  QAnyStringView::QCharContainer::QCharContainer()
      self._noteCreation(
          QAnyStringView.QCharContainer, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QAnyStringView14QCharContainerC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QAnyStringView.QCharContainer) -> None:
      """
      Notes what was given, for Qt's
      'QAnyStringView::QCharContainer::QCharContainer(const
      QAnyStringView::QCharContainer &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qanystringview-qcharcontainer.html

      Parameters
      ----------

      other : QAnyStringView.QCharContainer
        Passed on as a value: Qt reads the C++
        QAnyStringView::QCharContainer, which stays Python's own.
      """
      #  QAnyStringView::QCharContainer::QCharContainer(const
      #      QAnyStringView::QCharContainer &other)
      self._noteCreation(
          QAnyStringView.QCharContainer, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QAnyStringView14QCharContainerC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def toQChar(ch: str) -> QChar:
    """
    Calls Qt's 'QChar QAnyStringView::toQChar(char ch)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#toQChar

    Parameters
    ----------

    ch : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QAnyStringView::toQChar(char ch)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringView7toQCharEc',
        ch.encode('latin-1'),
    )
    from . import QChar
    return QChar._cuteOwning(address)

  @staticmethod
  @overload(QChar)
  def toQChar(ch: QChar) -> QChar:
    """
    Calls Qt's 'QChar QAnyStringView::toQChar(QChar ch)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#toQChar

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QAnyStringView::toQChar(QChar ch)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringView7toQCharE5QChar',
        CuteMixin._valueOf(ch),
    )
    from . import QChar
    return QChar._cuteOwning(address)

  @staticmethod
  @overload(QLatin1Char)
  def toQChar(ch: QLatin1Char) -> QChar:
    """
    Calls Qt's 'QChar QAnyStringView::toQChar(QLatin1Char ch)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#toQChar

    Parameters
    ----------

    ch : QLatin1Char
      Passed on as a value: Qt reads the C++ QLatin1Char, which stays
      Python's own.

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QAnyStringView::toQChar(QLatin1Char ch)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringView7toQCharE11QLatin1Char',
        CuteMixin._valueOf(ch),
    )
    from . import QChar
    return QChar._cuteOwning(address)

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
  #  The data members of Qt's QAnyStringView, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'size_t QAnyStringView::m_size'.
    """
    #  reads the data member size_t QAnyStringView::m_size
    return self.uglySide.call('ritual_get_14QAnyStringView6m_size')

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
    """
    #  QAnyStringView QAnyStringView::sliced(qsizetype pos) const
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
    """
    #  QAnyStringView QAnyStringView::sliced(qsizetype pos, qsizetype n)
    #      const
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
    """
    #  QAnyStringView QAnyStringView::first(qsizetype n) const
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
    """
    #  QAnyStringView QAnyStringView::last(qsizetype n) const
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
    """
    #  QAnyStringView QAnyStringView::chopped(qsizetype n) const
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
    """
    #  QChar QAnyStringView::front() const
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
    """
    #  QChar QAnyStringView::back() const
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

  def tag(self) -> Tag:
    """
    Calls Qt's 'Tag QAnyStringView::tag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#tag

    Returns
    -------

    Tag
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Tag(number)' gives.
    """
    #  Tag QAnyStringView::tag() const
    return QAnyStringView.Tag(self.uglySide.call(
        'ritual_ZNK14QAnyStringView3tagEv',
    ))

  def isUtf16(self) -> bool:
    """
    Calls Qt's 'bool QAnyStringView::isUtf16() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#isUtf16
    """
    #  bool QAnyStringView::isUtf16() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView7isUtf16Ev')

  def isUtf8(self) -> bool:
    """
    Calls Qt's 'bool QAnyStringView::isUtf8() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#isUtf8
    """
    #  bool QAnyStringView::isUtf8() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView6isUtf8Ev')

  def isLatin1(self) -> bool:
    """
    Calls Qt's 'bool QAnyStringView::isLatin1() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#isLatin1
    """
    #  bool QAnyStringView::isLatin1() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView8isLatin1Ev')

  def asStringView(self) -> str:
    """
    Calls Qt's 'QStringView QAnyStringView::asStringView() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#asStringView

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QAnyStringView::asStringView() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView12asStringViewEv')

  def asLatin1StringView(self) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QAnyStringView::asLatin1StringView()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qanystringview.html#asLatin1StringView

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1StringView QAnyStringView::asLatin1StringView() const
    address = self.uglySide.call(
        'ritual_ZNK14QAnyStringView18asLatin1StringViewEv',
    )
    from . import QLatin1String
    return QLatin1String._cuteOwning(address)

  def charSize(self) -> int:
    """
    Calls Qt's 'size_t QAnyStringView::charSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#charSize
    """
    #  size_t QAnyStringView::charSize() const
    return self.uglySide.call('ritual_ZNK14QAnyStringView8charSizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QAnyStringView::m_size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member size_t QAnyStringView::m_size
    self.uglySide.call('ritual_set_14QAnyStringView6m_size', value)

  @overload(int)
  def setSize(self, sz: int) -> None:
    """
    Calls Qt's 'void QAnyStringView::setSize(qsizetype sz)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#setSize

    Parameters
    ----------

    sz : int
      Passed on as it is.
    """
    #  void QAnyStringView::setSize(qsizetype sz)
    self.uglySide.call('ritual_ZN14QAnyStringView7setSizeEx', sz)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QAnyStringView::QAnyStringView(const
    QByteArray &str)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#QAnyStringView

    Parameters
    ----------

    str : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QAnyStringView::QAnyStringView(const QByteArray &str)
    self._noteCreation(QAnyStringView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringViewC1ERK10QByteArray',
        self._valueOf(str),
    ))

  @overload(str)
  def __init__(self, str: str) -> None:
    """
    Notes what was given, for Qt's 'QAnyStringView::QAnyStringView(const
    QString &str)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#QAnyStringView

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QAnyStringView::QAnyStringView(const QString &str)
    self._noteCreation(QAnyStringView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringViewC1ERK7QString', str,
    ))

  @overload(QLatin1String)
  def __init__(self, str: QLatin1String) -> None:
    """
    Notes what was given, for Qt's
    'QAnyStringView::QAnyStringView(QLatin1StringView str)', which is called
    at the first use.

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

  @overload(object, int, int)
  def __init__(self, d: object, n: int, sizeAndType: int) -> None:
    """
    Notes what was given, for Qt's 'QAnyStringView::QAnyStringView(const void
    *d, qsizetype n, std::size_t sizeAndType)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#QAnyStringView

    Parameters
    ----------

    d : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    n : int
      Passed on as it is.

    sizeAndType : int
      Passed on as it is.
    """
    #  QAnyStringView::QAnyStringView(const void *d, qsizetype n, std::size_t
    #      sizeAndType)
    d = self._memoryOf(d, None, False)
    self._noteCreation(QAnyStringView, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QAnyStringViewC1EPKvxm', d[0], n, sizeAndType,
    ))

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
    """
    #  QAnyStringView &QAnyStringView::slice(qsizetype pos)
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
    """
    #  QAnyStringView &QAnyStringView::slice(qsizetype pos, qsizetype n)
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
    """
    #  void QAnyStringView::truncate(qsizetype n)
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
    """
    #  void QAnyStringView::chop(qsizetype n)
    self.uglySide.call('ritual_ZN14QAnyStringView4chopEx', n)

  @overload(int)
  def decreaseSize(self, delta: int) -> None:
    """
    Calls Qt's 'void QAnyStringView::decreaseSize(qsizetype delta)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#decreaseSize

    Parameters
    ----------

    delta : int
      Passed on as it is.
    """
    #  void QAnyStringView::decreaseSize(qsizetype delta)
    self.uglySide.call('ritual_ZN14QAnyStringView12decreaseSizeEx', delta)

  @overload(int)
  def advanceData(self, delta: int) -> None:
    """
    Calls Qt's 'void QAnyStringView::advanceData(qsizetype delta)'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#advanceData

    Parameters
    ----------

    delta : int
      Passed on as it is.
    """
    #  void QAnyStringView::advanceData(qsizetype delta)
    self.uglySide.call('ritual_ZN14QAnyStringView11advanceDataEx', delta)

  @overload()
  @overload(int)
  @overload(int, int)
  def verify(self, pos: int = 0, n: int = 1) -> None:
    """
    Calls Qt's 'void QAnyStringView::verify(qsizetype pos, qsizetype n)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qanystringview.html#verify

    Parameters
    ----------

    pos : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  void QAnyStringView::verify(qsizetype pos, qsizetype n) const
    self.uglySide.call('ritual_ZNK14QAnyStringView6verifyExx', pos, n)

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
    addresses = [CuteMixin._valueOf(view) for view in views[1:]]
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
      return QAnyStringView.fromCharInternal(value)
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
      return QAnyStringView.fromCharInternal(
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
  def asUtf8StringView(*__, **_) -> Never:
    """
    Qt's 'q_no_char8_t::QUtf8StringView QAnyStringView::asUtf8StringView()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QAnyStringView.asUtf8StringView' has no cute function yet. Qt's "
        "'q_no_char8_t::QUtf8StringView QAnyStringView::asUtf8StringView() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  @overload(object, int)
  def encodeType(str: Union[str, bytes, bytearray], sz: int) -> int:
    """
    Gives the number a view keeps beside its text: the size, with the tag
    that says how the letters are kept, as Qt's template 'std::size_t
    QAnyStringView::encodeType<Char>(const Char *str, qsizetype sz)'.
    Written by hand, in Python as Qt's own lines: the type is that of the
    text given, as C++ takes it from the argument. A str has the letters
    of a QString, two bytes each, and gets 'Tag.Utf16'; bytes have the
    letters C has, one byte each, and get 'Tag.Utf8'. Qt gives 'Tag.Latin1'
    only to text it reads while a program is compiled, which Python never
    is; the letters are not read.

    Qt's own words: Qt documents no private function.

    Parameters
    ----------

    str : Union[str, bytes, bytearray]
      The text, of which only the type is read: a str, or bytes or a
      bytearray. It is taken as it is given and never made into the other.

    sz : int
      How many letters the view has, each of the size the type says.

    Returns
    -------

    int
      The number, as 'm_size' of a view of such text holds it.

    Raises
    ------

    TypeError
      'str' is no str, bytes or bytearray.

    ValueError
      'sz' is below 0, or more than Qt keeps a size in, which Qt asks not
      to be given.
    """
    import builtins
    #  The signature takes any object, and the type is read here: with one
    #  signature for a str and one for bytes, worktoy makes bytes of a str,
    #  or a str of bytes, to fit a call whose 'sz' it has to convert, as a
    #  whole float, and the tag would be that of the other type.
    if isinstance(str, (bytes, bytearray)):
      twoBytes = False
    elif isinstance(str, builtins.str):
      twoBytes = True
    else:
      infoSpec = """Qt's 'QAnyStringView::encodeType' takes text whose
      type says how its letters are kept: a str, for the letters of a
      QString, or bytes, for the letters C has; not a '%s'."""
      raise TypeError(' '.join((infoSpec % type(str).__name__).split()))
    tags = QAnyStringView.Tag
    #  'Tag.Unused' has every bit Qt keeps for the tag; the other bits of a
    #  'size_t' are for the size, moved past the tag where that is lowest.
    width = 8 * ctypes.sizeof(ctypes.c_size_t)
    sizeBits = ((1 << width) - 1) & ~tags.Unused.value
    shift = (sizeBits & -sizeBits).bit_length() - 1
    most = sizeBits >> shift
    if not 0 <= sz <= most:
      infoSpec = """Qt's 'QAnyStringView::encodeType' takes a size from 0
      to %d, not %d."""
      raise ValueError(' '.join((infoSpec % (most, sz)).split()))
    #  std::size_t QAnyStringView::encodeType<Char>(const Char *str,
    #      qsizetype sz): 'Utf16' where a letter is two bytes.
    if twoBytes:
      return (sz << shift) | tags.Utf16.value
    return sz << shift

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
  def fromCharInternal(ch: object) -> QAnyStringView:
    """
    Gives a view of one letter, as Qt's template 'QAnyStringView
    QAnyStringView::fromCharInternal<Char>(const Char &ch)', the inner step
    of Qt's constructor of a view from one letter. Written by hand, on the
    rituals of the constructors Qt's template hands the letter to: the type
    is that of the letter given, as C++ takes it from the argument. A
    letter of two bytes makes a view of UTF-16, and a letter of one byte a
    view of Latin-1, as Qt's own lines have it.

    The view reads the letter where it is, and keeps it, so the letter
    lives as long as the view does.

    Qt's own words: Qt documents no private function.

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
    from . import QChar, QLatin1Char
    if isinstance(ch, (QChar, QLatin1Char)):
      #  The C++ object is the letter: a QChar holds one number of two
      #  bytes and nothing else, a QLatin1Char one byte.
      twoBytes = isinstance(ch, QChar)
      keeper, address = ch, CuteMixin._valueOf(ch)
    elif isinstance(ch, (quint16, quint8)):
      twoBytes = isinstance(ch, quint16)
      keeper = int(ch).to_bytes(2 if twoBytes else 1, sys.byteorder)
      address = CuteMixin._memoryOf(keeper)[0]
    else:
      infoSpec = """Qt's 'QAnyStringView::fromCharInternal' takes one
      letter: a QChar, a QLatin1Char, or a sized number 'quint16', of two
      bytes, or 'quint8', of one byte; not a '%s'."""
      raise TypeError(' '.join((infoSpec % type(ch).__name__).split()))
    if twoBytes:
      #  'return {&ch, 1};', which is QAnyStringView::QAnyStringView<
      #      char16_t, true>(const char16_t *str, qsizetype len)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1IDsLb1EEEPKDsx', address, 1)
    else:
      #  'return QAnyStringView{&ch, 1, size_t{Tag::Latin1}};', which is
      #  QAnyStringView::QAnyStringView(const void *d, qsizetype n,
      #      std::size_t sizeAndType)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1EPKvxm',
          address, 1, QAnyStringView.Tag.Latin1.value)
    view = QAnyStringView._cuteOwning(made)
    view.__kept_bytes__ = (keeper,)
    return view

  @staticmethod
  @overload(object, int)
  def isAsciiOnlyCharsAtCompileTime(
      str: Union[str, bytes, bytearray],
      sz: int,
  ) -> bool:
    """
    Says False, as Qt's template 'bool
    QAnyStringView::isAsciiOnlyCharsAtCompileTime<Char>(Char *str,
    qsizetype sz)' says to every call made while a program runs: Qt reads
    the letters only while a program of C++ is compiled, to give
    'Tag.Latin1' to text of one byte each that has no letter above 127;
    see 'encodeType'. Every call from Python is made while the program
    runs. Written by hand, in Python as Qt's own lines and on no ritual.

    Qt's own words: Qt documents no private function.

    Parameters
    ----------

    str : Union[str, bytes, bytearray]
      The text: a str, or bytes or a bytearray. Its letters are not read.

    sz : int
      How many letters of the text Qt would read.

    Returns
    -------

    bool
      False, whatever the letters.

    Raises
    ------

    TypeError
      'str' is no str, bytes or bytearray.

    OverflowError
      'sz' is a number C++'s 'qsizetype' cannot hold.
    """
    import builtins
    #  The signature takes any object, and the type is read here, as in
    #  'encodeType', whose inner step in Qt this is.
    if not isinstance(str, (builtins.str, bytes, bytearray)):
      infoSpec = """Qt's 'QAnyStringView::isAsciiOnlyCharsAtCompileTime'
      takes text: a str, for the letters of a QString, or bytes, for the
      letters C has; not a '%s'."""
      raise TypeError(' '.join((infoSpec % type(str).__name__).split()))
    width = 8 * ctypes.sizeof(ctypes.c_ssize_t)
    if not -(1 << (width - 1)) <= sz < (1 << (width - 1)):
      infoSpec = """Qt's 'QAnyStringView::isAsciiOnlyCharsAtCompileTime'
      takes a size C++'s 'qsizetype' holds, of %d bits with a sign, not
      %d."""
      raise OverflowError(' '.join((infoSpec % (width, sz)).split()))
    #  'if (!q20::is_constant_evaluated()) return false;'
    return False

  @staticmethod
  def lengthHelperPointer(str: object) -> int:
    """
    Counts the letters of a text up to its first letter of the number 0,
    where a text of C ends, as Qt's template 'qsizetype
    QAnyStringView::lengthHelperPointer<Char>(const Char *str)', the inner
    step of Qt's constructor of a view from the address of a text. Written
    by hand, on the rituals of that constructor for C++'s 'char16_t' and
    'char', written by hand on 2026-11-25: Qt makes a view of the text, and
    the size of that view is what Qt's template counted. The type is that
    of the text given, as C++ takes it from the argument.

    Qt's own words: Qt documents no private function.

    Parameters
    ----------

    str : object
      The text: a str, whose letters are counted as a QString has them,
      two bytes each, or bytes or a bytearray, whose letters are the bytes.
      Python ends neither with a letter of the number 0, so one follows
      the last letter for the call: a text that holds none is counted
      whole.

    Returns
    -------

    int
      How many letters stand before the first letter of the number 0.

    Raises
    ------

    TypeError
      'str' is no str, bytes or bytearray.
    """
    import builtins
    if isinstance(str, builtins.str):
      letters = str.encode(Rituals.__text_encoding__, 'surrogatepass')
      letters = letters + bytes(2)
      #  QAnyStringView::QAnyStringView<const char16_t *, true>(const
      #      char16_t * const &str)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1IPKDsLb1EEERKT_',
          CuteMixin._memoryOf(letters)[0])
    elif isinstance(str, (bytes, bytearray)):
      #  Python ends the bytes it hands C with a byte of the number 0.
      letters = bytes(str)
      #  QAnyStringView::QAnyStringView<const char *, true>(const char *
      #      const &str)
      made = Rituals.callFrom(
          'QtCore', 'ritual_ZN14QAnyStringViewC1IPKcLb1EEERKT_', letters)
    else:
      infoSpec = """Qt's 'QAnyStringView::lengthHelperPointer' takes text:
      a str, for the letters of a QString, or bytes, for the letters C
      has; not a '%s'."""
      raise TypeError(' '.join((infoSpec % type(str).__name__).split()))
    #  The size is read while 'letters' is held; the view goes with this
    #  call.
    return QAnyStringView._cuteOwning(made).size()

  def visit(self, v: Callable[[Any], Any]) -> Any:
    """
    Calls a function with this view as the view its tag says it is, and
    gives what the function gives, as Qt's template 'decltype(auto)
    QAnyStringView::visit<Visitor>(Visitor &&v) const'. Written by hand,
    in Python as Qt's own lines, on the cute functions of this class: Qt
    calls the function once, before 'visit' returns, so any callable of
    Python is taken, and what it raises is raised here.

    The function is handed, by the tag of the view:

    - of a view of UTF-16, a str, as 'asStringView' gives it;
    - of a view of Latin-1, a QLatin1String, as 'asLatin1StringView' gives
      it, which keeps this view while it is held;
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
    from collections.abc import Callable
    if not callable(v):
      raise TypeException('v', v, Callable)
    if self.isUtf16():
      return v(self.asStringView())
    if self.isLatin1():
      latin = self.asLatin1StringView()
      latin.__kept_bytes__ = (self,)
      return v(latin)
    #  'return std::forward<Visitor>(v)(asUtf8StringView());'
    address = self.data()
    if address is None:
      return v(b'')
    return v(ctypes.string_at(address, self.size()))
