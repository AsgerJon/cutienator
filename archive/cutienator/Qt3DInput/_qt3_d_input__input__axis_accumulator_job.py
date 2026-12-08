"""
Qt3DInput::Input::AxisAccumulatorJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/axisaccumulatorjob_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::Input::AxisAccumulatorJob to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AxisAccumulatorJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DInput::Input::AxisAccumulatorJob: a plain Python
  object standing in front of one C++ Qt3DInput::Input::AxisAccumulatorJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DInput::Input::AxisAccumulatorJob is built on Qt's Qt3DCore::QAspectJob,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::AxisAccumulatorJob that has a
  ritual and that Python can call so far, 2 names in all: 'setDeltaTime',
  'run'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DInput::Input::AxisAccumulatorJob that Python can read
  are attributes, 3 in all: 'm_axisAccumulatorManager', 'm_axisManager',
  'm_dt'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::AxisAccumulatorJob is created at the first use,
    not by 'Qt3DInput::Input::AxisAccumulatorJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::Input::AxisAccumulatorJob.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::AxisAccumulatorJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::AxisAccumulatorJob, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_axisAccumulatorManager = Field()
  m_axisManager = Field()
  m_dt = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_axisAccumulatorManager.GET
  def _getM_axisAccumulatorManager(
      self,
  ) -> Optional[Qt3DInput.Input.AxisAccumulatorManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::AxisAccumulatorManager *
    Qt3DInput::Input::AxisAccumulatorJob::m_axisAccumulatorManager'.
    """
    #  reads the data member AxisAccumulatorManager *
    #      Qt3DInput::Input::AxisAccumulatorJob::m_axisAccumulatorManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input18AxisAccumulatorJob24m_axisAccumulator'
        'Manager',
    )
    return Qt3DInput.Input.AxisAccumulatorManager._cuteAt(address)

  @m_axisManager.GET
  def _getM_axisManager(self) -> Optional[Qt3DInput.Input.AxisManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::AxisManager *
    Qt3DInput::Input::AxisAccumulatorJob::m_axisManager'.
    """
    #  reads the data member AxisManager *
    #      Qt3DInput::Input::AxisAccumulatorJob::m_axisManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input18AxisAccumulatorJob13m_axisManager',
    )
    return Qt3DInput.Input.AxisManager._cuteAt(address)

  @m_dt.GET
  def _getM_dt(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::Input::AxisAccumulatorJob::m_dt'.
    """
    #  reads the data member float Qt3DInput::Input::AxisAccumulatorJob::m_dt
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input18AxisAccumulatorJob4m_dt',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_axisAccumulatorManager.SET
  def _setM_axisAccumulatorManager(
      self,
      value: Qt3DInput.Input.AxisAccumulatorManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::AxisAccumulatorManager *
    Qt3DInput::Input::AxisAccumulatorJob::m_axisAccumulatorManager'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.AxisAccumulatorManager, NoneType)):
      raise TypeException(
          'm_axisAccumulatorManager', value, Qt3DInput.Input.AxisAccumulatorManager, NoneType)
    #  writes the data member AxisAccumulatorManager *
    #      Qt3DInput::Input::AxisAccumulatorJob::m_axisAccumulatorManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input18AxisAccumulatorJob24m_axisAccumulator'
        'Manager',
        self._addressOf(value),
    )

  @m_axisManager.SET
  def _setM_axisManager(self, value: Qt3DInput.Input.AxisManager) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::AxisManager *
    Qt3DInput::Input::AxisAccumulatorJob::m_axisManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.AxisManager, NoneType)):
      raise TypeException(
          'm_axisManager', value, Qt3DInput.Input.AxisManager, NoneType)
    #  writes the data member AxisManager *
    #      Qt3DInput::Input::AxisAccumulatorJob::m_axisManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input18AxisAccumulatorJob13m_axisManager',
        self._addressOf(value),
    )

  @m_dt.SET
  def _setM_dt(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::Input::AxisAccumulatorJob::m_dt'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_dt', value, int, float)
    #  writes the data member float
    #      Qt3DInput::Input::AxisAccumulatorJob::m_dt
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input18AxisAccumulatorJob4m_dt', value,
    )

  @overload(float)
  def setDeltaTime(self, dt: float) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::AxisAccumulatorJob::setDeltaTime(float
    dt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-axisaccumulatorjob.html

    Parameters
    ----------

    dt : float
      Passed on as it is.
    """
    #  void Qt3DInput::Input::AxisAccumulatorJob::setDeltaTime(float dt)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input18AxisAccumulatorJob12setDeltaTimeEf', dt,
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

  @overload(
      WAIT['Qt3DInput.Input.AxisAccumulatorManager'],
      WAIT['Qt3DInput.Input.AxisManager'],
  )
  @overload(WAIT['Qt3DInput.Input.AxisAccumulatorManager'], NoneType)
  @overload(NoneType, WAIT['Qt3DInput.Input.AxisManager'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      axisAccumulatormanager: Optional[Qt3DInput.Input.AxisAccumulatorManager],
      axisManager: Optional[Qt3DInput.Input.AxisManager],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::AxisAccumulatorJob::AxisAccumulatorJob(
    AxisAccumulatorManager *axisAccumulatormanager, AxisManager
    *axisManager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-axisaccumulatorjob.html

    Parameters
    ----------

    axisAccumulatormanager : Optional[Qt3DInput.Input.AxisAccumulatorManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    axisManager : Optional[Qt3DInput.Input.AxisManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DInput::Input::AxisAccumulatorJob::AxisAccumulatorJob(
    #      AxisAccumulatorManager *axisAccumulatormanager, AxisManager
    #      *axisManager)
    self._noteCreation(AxisAccumulatorJob, lambda: Rituals.callFrom(
        'Qt3DInput',
        'ritual_ZN9Qt3DInput5Input18AxisAccumulatorJobC1EPNS0_22AxisAccumul'
        'atorManagerEPNS0_11AxisManagerE',
        self._addressOf(axisAccumulatormanager),
        self._addressOf(axisManager),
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

  def run(self) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::AxisAccumulatorJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-axisaccumulatorjob.html#run
    """
    #  void Qt3DInput::Input::AxisAccumulatorJob::run()
    ritual = 'ritual_ZN9Qt3DInput5Input18AxisAccumulatorJob3runEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9Qt3DInput5Input18AxisAccumulatorJob3runEv'
    self.uglySide.call(ritual)
