"""
QAnyStringView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qanystringview.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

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
  from typing import Never, Optional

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
  call so far, 35 names in all: 'toQChar', 'mid', 'left', 'right', 'sliced',
  'first', 'last', 'chopped', 'slice', 'truncate', 'chop', 'toString',
  'size', 'data', 'compare', 'equal', 'front', 'back', 'empty', 'size_bytes',
  'max_size', 'isNull', 'isEmpty', 'length', 'tag', 'isUtf16', 'isUtf8',
  'isLatin1', 'asStringView', 'asLatin1StringView', 'charSize', 'setSize',
  'decreaseSize', 'advanceData', 'verify'. It can be made from Python, in 5
  ways; see '__init__'. The data members of Qt's QAnyStringView that Python
  can read are attributes, 1 in all: 'm_size'; see the section 'NAMESPACE'.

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

  18 of the 74 functions Qt declares: 18 a template.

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
  - Each name of Qt's QAnyStringView that has no cute function yet, 'arg',
    'asUtf8StringView', 'encodeType', 'fromArray', 'fromCharInternal',
    'isAsciiOnlyCharsAtCompileTime', 'lengthHelperPointer', 'visit', holds a
    function that raises 'NotImplementedError', and its docstring says why.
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
  __implicit_from__ = ('QByteArray', 'str', 'QLatin1String',)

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

  @staticmethod
  def arg(*__, **_) -> Never:
    """
    Qt's 'QAnyStringView::arg': a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QAnyStringView.arg' has no cute function yet. Qt's "
        "'QAnyStringView::arg': a template: a pattern and no single "
        "function.")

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
  def encodeType(*__, **_) -> Never:
    """
    Qt's 'QAnyStringView::encodeType': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QAnyStringView.encodeType' has no cute function yet. Qt's "
        "'QAnyStringView::encodeType': a template: a pattern and no single "
        "function.")

  @staticmethod
  def fromArray(*__, **_) -> Never:
    """
    Qt's 'QAnyStringView::fromArray': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QAnyStringView.fromArray' has no cute function yet. Qt's "
        "'QAnyStringView::fromArray': a template: a pattern and no single "
        "function.")

  @staticmethod
  def fromCharInternal(*__, **_) -> Never:
    """
    Qt's 'QAnyStringView::fromCharInternal': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QAnyStringView.fromCharInternal' has no cute function yet. Qt's "
        "'QAnyStringView::fromCharInternal': a template: a pattern and no "
        "single function.")

  @staticmethod
  def isAsciiOnlyCharsAtCompileTime(*__, **_) -> Never:
    """
    Qt's 'QAnyStringView::isAsciiOnlyCharsAtCompileTime': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QAnyStringView.isAsciiOnlyCharsAtCompileTime' has no cute "
        "function yet. Qt's "
        "'QAnyStringView::isAsciiOnlyCharsAtCompileTime': a template: a "
        "pattern and no single function.")

  @staticmethod
  def lengthHelperPointer(*__, **_) -> Never:
    """
    Qt's 'QAnyStringView::lengthHelperPointer': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QAnyStringView.lengthHelperPointer' has no cute function yet. "
        "Qt's 'QAnyStringView::lengthHelperPointer': a template: a pattern "
        "and no single function.")

  @staticmethod
  def visit(*__, **_) -> Never:
    """
    Qt's 'QAnyStringView::visit': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QAnyStringView.visit' has no cute function yet. Qt's "
        "'QAnyStringView::visit': a template: a pattern and no single "
        "function.")
