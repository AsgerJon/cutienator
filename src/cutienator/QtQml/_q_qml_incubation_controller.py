"""
QQmlIncubationController binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlincubator.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlEngine

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlIncubationController(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlIncubationController: a plain Python object
  standing in front of one C++ QQmlIncubationController.

  What exists
  -----------

  Every function of Qt's QQmlIncubationController that has a ritual and that
  Python can call so far, 5 names in all: 'engine', 'incubatingObjectCount',
  'incubateFor', 'incubateWhile', 'incubatingObjectCountChanged'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlIncubationController that Python can read are attributes, 1 in all:
  'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlIncubationController::~QQmlIncubationController()': the
    destructor: Python never removes a C++ QQmlIncubationController.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QQmlIncubationController is created at the first use, not by
    'QQmlIncubationController(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlIncubationController.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlIncubationController'

  #  A C++ QQmlIncubationController Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlIncubationController'

  #  The functions Qt calls itself that QQmlIncubationController is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'incubatingObjectCountChanged': (
          ('_ZN24QQmlIncubationController28incubatingObjectCountChangedEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlIncubationController, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QQmlEnginePrivate]:
    """
    Reads Qt's data member 'QQmlEnginePrivate * QQmlIncubationController::d'.
    """
    #  reads the data member QQmlEnginePrivate * QQmlIncubationController::d
    address = self.uglySide.call('ritual_get_24QQmlIncubationController1d')
    from . import QQmlEnginePrivate
    return QQmlEnginePrivate._cuteAt(address)

  def engine(self) -> Optional[QQmlEngine]:
    """
    Calls Qt's 'QQmlEngine *QQmlIncubationController::engine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubationcontroller.html#engine

    Returns
    -------

    Optional[QQmlEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEngine *QQmlIncubationController::engine() const
    address = self.uglySide.call(
        'ritual_ZNK24QQmlIncubationController6engineEv',
    )
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  def incubatingObjectCount(self) -> int:
    """
    Calls Qt's 'int QQmlIncubationController::incubatingObjectCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubationcontroller.html
    """
    #  int QQmlIncubationController::incubatingObjectCount() const
    return self.uglySide.call(
        'ritual_ZNK24QQmlIncubationController21incubatingObjectCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QQmlEnginePrivate) -> None:
    """
    Writes Qt's data member 'QQmlEnginePrivate *
    QQmlIncubationController::d'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlEnginePrivate
    if not isinstance(value, (QQmlEnginePrivate, NoneType)):
      raise TypeException('d', value, QQmlEnginePrivate, NoneType)
    #  writes the data member QQmlEnginePrivate * QQmlIncubationController::d
    self.uglySide.call(
        'ritual_set_24QQmlIncubationController1d', self._addressOf(value),
    )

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
    Notes what was given, for Qt's
    'QQmlIncubationController::QQmlIncubationController()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubationcontroller.html
    """
    #  QQmlIncubationController::QQmlIncubationController()
    self._noteCreation(QQmlIncubationController, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN24QQmlIncubationControllerC1Ev',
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
  def incubateFor(self, msecs: int) -> None:
    """
    Calls Qt's 'void QQmlIncubationController::incubateFor(int msecs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubationcontroller.html#incubateFor

    Parameters
    ----------

    msecs : int
      Passed on as it is.
    """
    #  void QQmlIncubationController::incubateFor(int msecs)
    self.uglySide.call(
        'ritual_ZN24QQmlIncubationController11incubateForEi', msecs,
    )

  @overload(int)
  @overload(NoneType)
  @overload(int, int)
  @overload(NoneType, int)
  def incubateWhile(self, flag: Optional[int], msecs: int = 0) -> None:
    """
    Calls Qt's 'void
    QQmlIncubationController::incubateWhile(std::atomic<bool> *flag, int
    msecs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubationcontroller.html#incubateWhile

    Parameters
    ----------

    flag : Optional[int]
      The address of a 'std::atomic<bool>', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    msecs : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QQmlIncubationController::incubateWhile(std::atomic<bool> *flag,
    #      int msecs)
    self.uglySide.call(
        'ritual_ZN24QQmlIncubationController13incubateWhileEPSt6atomicIbEi',
        flag, msecs,
    )

  @overload(int)
  def incubatingObjectCountChanged(self, incubatingObjectCount: int) -> None:
    """
    Calls Qt's 'void
    QQmlIncubationController::incubatingObjectCountChanged(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubationcontroller.html

    Parameters
    ----------

    incubatingObjectCount : int
      Passed on as it is.
    """
    #  void QQmlIncubationController::incubatingObjectCountChanged(int a0)
    ritual = (
        'ritual_ZN24QQmlIncubationController28incubatingObjectCountChangedE'
        'i')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQmlIncubationController28incubatingObjectCountCh'
          'angedEi')
    self.uglySide.call(ritual, incubatingObjectCount)
