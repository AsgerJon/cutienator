"""
QTextBoundaryFinder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qtextboundaryfinder.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextBoundaryFinder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextBoundaryFinder: a plain Python object standing
  in front of one C++ QTextBoundaryFinder.

  C++ hands a QTextBoundaryFinder around as a copy, so every C++
  QTextBoundaryFinder behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextBoundaryFinder that has a ritual and that
  Python can call so far, 12 names in all: 'swap', 'isValid', 'type',
  'string', 'toStart', 'toEnd', 'position', 'setPosition', 'toNextBoundary',
  'toPreviousBoundary', 'isAtBoundary', 'boundaryReasons'. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QTextBoundaryFinder that Python can read are attributes, 6 in all: 't',
  's', 'sv', 'pos', 'freeBuffer', 'attributes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextBoundaryFinder::QTextBoundaryFinder(QTextBoundaryFinder
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QTextBoundaryFinder &QTextBoundaryFinder::operator=(const
    QTextBoundaryFinder &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QTextBoundaryFinder
    &QTextBoundaryFinder::operator=(QTextBoundaryFinder &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QTextBoundaryFinder::~QTextBoundaryFinder()': the destructor:
    Python removes its C++ QTextBoundaryFinder by it, and has no other use
    for it.
  - Qt's 'QTextBoundaryFinder::QTextBoundaryFinder(BoundaryType type, const
    QChar *chars, qsizetype length, unsigned char *buffer, qsizetype
    bufferSize)': takes a number, text or list to change, which a constructor
    cannot give back.
  - Qt's 'QTextBoundaryFinder::QTextBoundaryFinder(BoundaryType type,
    QStringView str, unsigned char *buffer, qsizetype bufferSize)': takes a
    number, text or list to change, which a constructor cannot give back.

  What to expect
  --------------

  - The C++ QTextBoundaryFinder is created at the first use, not by
    'QTextBoundaryFinder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextBoundaryFinder back gives a copy the ritual made
    for Python, in a new cute QTextBoundaryFinder.
  """

  #  The enums Qt writes inside QTextBoundaryFinder, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class BoundaryReason(CuteFlags):
    """
    The flags enum 'QTextBoundaryFinder::BoundaryReason' of Qt, with the 6
    names Qt gives in it. Qt names the type of its combinations
    'QTextBoundaryFinder::BoundaryReasons'.
    """

    NotAtBoundary = 0x0
    BreakOpportunity = 0x1f
    StartOfItem = 0x20
    EndOfItem = 0x40
    MandatoryBreak = 0x80
    SoftHyphen = 0x100

  BoundaryReasons = BoundaryReason

  class BoundaryType(CuteNum):
    """
    The enum 'QTextBoundaryFinder::BoundaryType' of Qt, with the 4 names Qt
    gives in it.
    """

    Grapheme = Kee[int](0)
    Word = Kee[int](1)
    Sentence = Kee[int](2)
    Line = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextBoundaryFinder'

  #  Qt's '~QTextBoundaryFinder()'. Naming it makes this a value class:
  #  Python owns every C++ QTextBoundaryFinder behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QTextBoundaryFinderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextBoundaryFinder, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  t = Field()
  s = Field()
  sv = Field()
  pos = Field()
  freeBuffer = Field()
  attributes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @t.GET
  def _getT(self) -> BoundaryType:
    """
    Reads Qt's data member 'QTextBoundaryFinder::BoundaryType
    QTextBoundaryFinder::t'.
    """
    #  reads the data member BoundaryType QTextBoundaryFinder::t
    return QTextBoundaryFinder.BoundaryType(self.uglySide.call(
        'ritual_get_19QTextBoundaryFinder1t',
    ))

  @s.GET
  def _getS(self) -> str:
    """
    Reads Qt's data member 'QString QTextBoundaryFinder::s'.
    """
    #  reads the data member QString QTextBoundaryFinder::s
    return self.uglySide.call('ritual_get_19QTextBoundaryFinder1s')

  @sv.GET
  def _getSv(self) -> str:
    """
    Reads Qt's data member 'QStringView QTextBoundaryFinder::sv'.
    """
    #  reads the data member QStringView QTextBoundaryFinder::sv
    return self.uglySide.call('ritual_get_19QTextBoundaryFinder2sv')

  @pos.GET
  def _getPos(self) -> int:
    """
    Reads Qt's data member 'qsizetype QTextBoundaryFinder::pos'.
    """
    #  reads the data member qsizetype QTextBoundaryFinder::pos
    return self.uglySide.call('ritual_get_19QTextBoundaryFinder3pos')

  @freeBuffer.GET
  def _getFreeBuffer(self) -> int:
    """
    Reads Qt's data member 'uint QTextBoundaryFinder::freeBuffer'.
    """
    #  reads the data member uint QTextBoundaryFinder::freeBuffer
    return self.uglySide.call('ritual_get_19QTextBoundaryFinder10freeBuffer')

  @attributes.GET
  def _getAttributes(self) -> Optional[QCharAttributes]:
    """
    Reads Qt's data member 'QCharAttributes *
    QTextBoundaryFinder::attributes'.
    """
    #  reads the data member QCharAttributes *
    #      QTextBoundaryFinder::attributes
    address = self.uglySide.call(
        'ritual_get_19QTextBoundaryFinder10attributes',
    )
    from . import QCharAttributes
    return QCharAttributes._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QTextBoundaryFinder::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextboundaryfinder.html#isValid
    """
    #  bool QTextBoundaryFinder::isValid() const
    return self.uglySide.call('ritual_ZNK19QTextBoundaryFinder7isValidEv')

  def type(self) -> BoundaryType:
    """
    Calls Qt's 'BoundaryType QTextBoundaryFinder::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextboundaryfinder.html#type

    Returns
    -------

    BoundaryType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'BoundaryType(number)'
      gives.
    """
    #  BoundaryType QTextBoundaryFinder::type() const
    return QTextBoundaryFinder.BoundaryType(self.uglySide.call(
        'ritual_ZNK19QTextBoundaryFinder4typeEv',
    ))

  def string(self) -> str:
    """
    Calls Qt's 'QString QTextBoundaryFinder::string() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextboundaryfinder.html#string

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextBoundaryFinder::string() const
    return self.uglySide.call('ritual_ZNK19QTextBoundaryFinder6stringEv')

  def position(self) -> int:
    """
    Calls Qt's 'qsizetype QTextBoundaryFinder::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextboundaryfinder.html#position
    """
    #  qsizetype QTextBoundaryFinder::position() const
    return self.uglySide.call('ritual_ZNK19QTextBoundaryFinder8positionEv')

  def isAtBoundary(self) -> bool:
    """
    Calls Qt's 'bool QTextBoundaryFinder::isAtBoundary() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextboundaryfinder.html#isAtBoundary
    """
    #  bool QTextBoundaryFinder::isAtBoundary() const
    return self.uglySide.call(
        'ritual_ZNK19QTextBoundaryFinder12isAtBoundaryEv',
    )

  def boundaryReasons(self) -> BoundaryReasons:
    """
    Calls Qt's 'BoundaryReasons QTextBoundaryFinder::boundaryReasons()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextboundaryfinder.html#boundaryReasons

    Returns
    -------

    BoundaryReasons
      The value standing for the combination Qt gave back.
    """
    #  BoundaryReasons QTextBoundaryFinder::boundaryReasons() const
    return QTextBoundaryFinder.BoundaryReasons(self.uglySide.call(
        'ritual_ZNK19QTextBoundaryFinder15boundaryReasonsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @t.SET
  def _setT(self, value: BoundaryType) -> None:
    """
    Writes Qt's data member 'QTextBoundaryFinder::BoundaryType
    QTextBoundaryFinder::t'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QTextBoundaryFinder.BoundaryType):
      raise TypeException('t', value, QTextBoundaryFinder.BoundaryType)
    #  writes the data member BoundaryType QTextBoundaryFinder::t
    self.uglySide.call('ritual_set_19QTextBoundaryFinder1t', value.value)

  @s.SET
  def _setS(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextBoundaryFinder::s'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('s', value, str)
    #  writes the data member QString QTextBoundaryFinder::s
    self.uglySide.call('ritual_set_19QTextBoundaryFinder1s', value)

  @sv.SET
  def _setSv(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView QTextBoundaryFinder::sv'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('sv', value, str)
    #  writes the data member QStringView QTextBoundaryFinder::sv
    self.uglySide.call('ritual_set_19QTextBoundaryFinder2sv', value)

  @pos.SET
  def _setPos(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QTextBoundaryFinder::pos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pos', value, int)
    #  writes the data member qsizetype QTextBoundaryFinder::pos
    self.uglySide.call('ritual_set_19QTextBoundaryFinder3pos', value)

  @freeBuffer.SET
  def _setFreeBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextBoundaryFinder::freeBuffer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('freeBuffer', value, int)
    #  writes the data member uint QTextBoundaryFinder::freeBuffer
    self.uglySide.call('ritual_set_19QTextBoundaryFinder10freeBuffer', value)

  @attributes.SET
  def _setAttributes(self, value: QCharAttributes) -> None:
    """
    Writes Qt's data member 'QCharAttributes *
    QTextBoundaryFinder::attributes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCharAttributes
    if not isinstance(value, (QCharAttributes, NoneType)):
      raise TypeException('attributes', value, QCharAttributes, NoneType)
    #  writes the data member QCharAttributes *
    #      QTextBoundaryFinder::attributes
    self.uglySide.call(
        'ritual_set_19QTextBoundaryFinder10attributes',
        self._addressOf(value),
    )

  @overload(int)
  def setPosition(self, position: int) -> None:
    """
    Calls Qt's 'void QTextBoundaryFinder::setPosition(qsizetype position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextboundaryfinder.html#setPosition

    Parameters
    ----------

    position : int
      Passed on as it is.
    """
    #  void QTextBoundaryFinder::setPosition(qsizetype position)
    self.uglySide.call(
        'ritual_ZN19QTextBoundaryFinder11setPositionEx', position,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextBoundaryFinder:
    """
    Gives a new QTextBoundaryFinder made by Qt's copy constructor: a C++
    QTextBoundaryFinder of its own, which Python owns, holding what this one
    holds.
    """
    return QTextBoundaryFinder(self)

  def __deepcopy__(self, memo: dict) -> QTextBoundaryFinder:
    """As '__copy__': C++ copies a QTextBoundaryFinder whole."""
    return QTextBoundaryFinder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QTextBoundaryFinder::QTextBoundaryFinder()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextboundaryfinder.html#QTextBoundaryFinder
    """
    #  QTextBoundaryFinder::QTextBoundaryFinder()
    self._noteCreation(QTextBoundaryFinder, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QTextBoundaryFinderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextBoundaryFinder) -> None:
    """
    Notes what was given, for Qt's
    'QTextBoundaryFinder::QTextBoundaryFinder(const QTextBoundaryFinder
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextboundaryfinder.html#QTextBoundaryFinder

    Parameters
    ----------

    other : QTextBoundaryFinder
      Passed on as a value: Qt reads the C++ QTextBoundaryFinder, which stays
      Python's own.
    """
    #  QTextBoundaryFinder::QTextBoundaryFinder(const QTextBoundaryFinder
    #      &other)
    self._noteCreation(QTextBoundaryFinder, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QTextBoundaryFinderC1ERKS_',
        self._valueOf(other),
    ))

  @overload(BoundaryType, str)
  def __init__(self, type: BoundaryType, string: str) -> None:
    """
    Notes what was given, for Qt's
    'QTextBoundaryFinder::QTextBoundaryFinder(BoundaryType type, const
    QString &string)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextboundaryfinder.html#QTextBoundaryFinder

    Parameters
    ----------

    type : BoundaryType
      Passed on as its number.

    string : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QTextBoundaryFinder::QTextBoundaryFinder(BoundaryType type, const
    #      QString &string)
    self._noteCreation(QTextBoundaryFinder, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QTextBoundaryFinderC1ENS_12BoundaryTypeERK7QString',
        type.value, string,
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

  @overload(THIS)
  def swap(self, other: QTextBoundaryFinder) -> None:
    """
    Calls Qt's 'void QTextBoundaryFinder::swap(QTextBoundaryFinder &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextboundaryfinder.html#swap

    Parameters
    ----------

    other : QTextBoundaryFinder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QTextBoundaryFinder::swap(QTextBoundaryFinder &other)
    self.uglySide.call(
        'ritual_ZN19QTextBoundaryFinder4swapERS_', self._addressOf(other),
    )

  def toStart(self) -> None:
    """
    Calls Qt's 'void QTextBoundaryFinder::toStart()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextboundaryfinder.html#toStart
    """
    #  void QTextBoundaryFinder::toStart()
    self.uglySide.call('ritual_ZN19QTextBoundaryFinder7toStartEv')

  def toEnd(self) -> None:
    """
    Calls Qt's 'void QTextBoundaryFinder::toEnd()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextboundaryfinder.html#toEnd
    """
    #  void QTextBoundaryFinder::toEnd()
    self.uglySide.call('ritual_ZN19QTextBoundaryFinder5toEndEv')

  def toNextBoundary(self) -> int:
    """
    Calls Qt's 'qsizetype QTextBoundaryFinder::toNextBoundary()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextboundaryfinder.html#toNextBoundary
    """
    #  qsizetype QTextBoundaryFinder::toNextBoundary()
    return self.uglySide.call(
        'ritual_ZN19QTextBoundaryFinder14toNextBoundaryEv',
    )

  def toPreviousBoundary(self) -> int:
    """
    Calls Qt's 'qsizetype QTextBoundaryFinder::toPreviousBoundary()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextboundaryfinder.html#toPreviousBoundary
    """
    #  qsizetype QTextBoundaryFinder::toPreviousBoundary()
    return self.uglySide.call(
        'ritual_ZN19QTextBoundaryFinder18toPreviousBoundaryEv',
    )
