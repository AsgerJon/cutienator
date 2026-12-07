"""
QCborError binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcborcommon.h, Qt 6.12.0. Changes made here are lost, save
#  '__eq__', '__ne__', '_setC', written by hand on 2026-12-07 and kept by
#  hand; see bin/dev_tooling/by_hand.txt. 'Code.__class_resolve__', in
#  the enum, is written by hand on 2026-12-07 as well, and a class run
#  drops it: it is put back by hand.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Union


class QCborError(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCborError: a plain Python object standing in front
  of one C++ QCborError.

  C++ hands a QCborError around as a copy, so every C++ QCborError behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCborError that has a ritual and that Python can
  call so far, 3 names in all: 'toString', '__eq__', '__ne__'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QCborError that Python can read are attributes, 1 in all: 'c'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCborError::~QCborError()': the destructor: Python removes its C++
    QCborError by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QCborError is created at the first use, not by 'QCborError(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCborError back gives a copy the ritual made for
    Python, in a new cute QCborError.
  - Qt's 'Code QCborError::operator QCborError::Code() const', which C++
    calls unasked, is 'QCborError.Code(error)', the member of the code the
    error holds, and every function taking a member of 'QCborError.Code'
    takes a QCborError as well, 'error.c = other' included. '==' and '!='
    compare the code with a member, a number or the code of another
    QCborError, as in C++: 'error == QCborError.NoError'. Written by hand.
    As every class here with '==', a QCborError has no hash.
  """

  #  The enums Qt writes inside QCborError, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Code(CuteNum):
    """
    The enum 'QCborError::Code' of Qt, with the 15 names Qt gives in it.
    """

    UnknownError = Kee[int](1)
    AdvancePastEnd = Kee[int](3)
    InputOutputError = Kee[int](4)
    GarbageAtEnd = Kee[int](256)
    EndOfFile = Kee[int](257)
    UnexpectedBreak = Kee[int](258)
    UnknownType = Kee[int](259)
    IllegalType = Kee[int](260)
    IllegalNumber = Kee[int](261)
    IllegalSimpleType = Kee[int](262)
    InvalidUtf8String = Kee[int](516)
    DataTooLarge = Kee[int](1024)
    NestingTooDeep = Kee[int](1025)
    UnsupportedType = Kee[int](1026)
    NoError = Kee[int](0)

    @classmethod
    def __class_resolve__(cls, identifier: Any) -> Any:
      """
      Gives the member of the code a QCborError holds, by Qt's 'Code
      QCborError::operator QCborError::Code() const', which C++ calls
      unasked wherever a 'QCborError::Code' is taken: 'Code(error)', and
      every function taking a member of this enum takes a QCborError as
      well. worktoy asks this for what is no member, no name and no number
      of the enum. Written by hand on 2026-12-07.

      Returns
      -------

      Any
        The member, or 'NotImplemented' for anything but a QCborError.
      """
      if not isinstance(identifier, QCborError):
        return NotImplemented
      #  Code QCborError::operator QCborError::Code() const
      number = Rituals.callFrom(
          'QtCore', 'ritual_ZNK10QCborErrorcvNS_4CodeEEv',
          CuteMixin._valueOf(identifier),
      )
      return cls(number)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCborError'

  #  Qt's '~QCborError()'. Naming it makes this a value class: Python owns
  #  every C++ QCborError behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QCborErrorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCborError, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  c = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @c.GET
  def _getC(self) -> Code:
    """
    Reads Qt's data member 'QCborError::Code QCborError::c'.
    """
    #  reads the data member Code QCborError::c
    return QCborError.Code(self.uglySide.call('ritual_get_10QCborError1c'))

  def toString(self) -> str:
    """
    Calls Qt's 'QString QCborError::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborerror.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCborError::toString() const
    return self.uglySide.call('ritual_ZNK10QCborError8toStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @c.SET
  def _setC(self, value: Union[Code, QCborError]) -> None:
    """
    Writes Qt's data member 'QCborError::Code QCborError::c'. Written by
    hand on 2026-12-07: a QCborError is taken as well, as C++ takes it by
    Qt's 'operator QCborError::Code()', 'error.c = other' writing the code
    of 'other'. Anything else is refused with 'TypeException'.
    """
    if isinstance(value, QCborError):
      #  Code QCborError::operator QCborError::Code() const
      value = QCborError.Code(value)
    if not isinstance(value, QCborError.Code):
      raise TypeException('c', value, QCborError.Code, QCborError)
    #  writes the data member Code QCborError::c
    self.uglySide.call('ritual_set_10QCborError1c', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCborError:
    """
    Gives a new QCborError made by Qt's copy constructor: a C++ QCborError of
    its own, which Python owns, holding what this one holds.
    """
    return QCborError(self)

  def __deepcopy__(self, memo: dict) -> QCborError:
    """As '__copy__': C++ copies a QCborError whole."""
    return QCborError(self)

  @overload(THIS)
  @overload(CuteNum)
  @overload(int)
  def __eq__(self, other: Union[QCborError, CuteNum, int]) -> bool:
    """
    Says whether the code this QCborError holds is the one given, as C++
    says it with Qt's 'Code QCborError::operator QCborError::Code() const':
    'error == QCborError.NoError'. Written by hand on 2026-12-07.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborerror.html#operator-QCborError-Code

    Parameters
    ----------

    other : Union[QCborError, CuteNum, int]
      A member of 'QCborError.Code', or a number, which C++ compares with
      the number of the code, or another QCborError, whose code C++ takes
      the same way. As for the members of 'QCborError.Code', a member of
      another enum is another member, and a bool or a name is no number of
      the code: each is not equal.
    """
    mine = QCborError.Code(self)
    if isinstance(other, QCborError):
      return mine is QCborError.Code(other)
    return mine == other

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  @overload(CuteNum)
  @overload(int)
  def __ne__(self, other: Union[QCborError, CuteNum, int]) -> bool:
    """
    Says whether the code this QCborError holds is not the one given; see
    '__eq__'. Written by hand on 2026-12-07.
    """
    return not self.__eq__(other)

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QCborError::QCborError()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcborerror.html#QCborError
    """
    #  QCborError::QCborError()
    self._noteCreation(QCborError, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QCborErrorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCborError) -> None:
    """
    Notes what was given, for Qt's 'QCborError::QCborError(const QCborError
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcborerror.html#QCborError

    Parameters
    ----------

    other : QCborError
      Passed on as a value: Qt reads the C++ QCborError, which stays Python's
      own.
    """
    #  QCborError::QCborError(const QCborError &other)
    self._noteCreation(QCborError, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QCborErrorC1ERKS_', self._valueOf(other),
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
