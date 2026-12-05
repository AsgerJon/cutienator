"""
Qt3DInput::Input::Axis binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/axis_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means Qt3DInput::Input::Axis to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Axis(Qt3DInput.Input.BackendNode):
  """
  The cute side of Qt's Qt3DInput::Input::Axis: a plain Python object
  standing in front of one C++ Qt3DInput::Input::Axis.

  It is built on the cute 'Qt3DInput::Input::BackendNode', as Qt's
  Qt3DInput::Input::Axis is built on Qt's Qt3DInput::Input::BackendNode, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::Axis that has a ritual and that
  Python can call so far, 5 names in all: 'cleanup', 'inputs', 'axisValue',
  'setAxisValue', 'syncFromFrontEnd'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's Qt3DInput::Input::Axis that Python
  can read are attributes, 2 in all: 'm_inputs', 'm_axisValue'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::Axis is created at the first use, not by
    'Qt3DInput::Input::Axis(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::Input::Axis.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::Axis'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::Axis, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_inputs = Field()
  m_axisValue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputs.GET
  def _getM_inputs(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::Input::Axis::m_inputs' in place: what it gives stands for the
    member itself, and a change made through it changes this
    Qt3DInput::Input::Axis. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::Input::Axis::m_inputs
    address = self.uglySide.call('ritual_get_9Qt3DInput5Input4Axis8m_inputs')
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_axisValue.GET
  def _getM_axisValue(self) -> float:
    """
    Reads Qt's data member 'float Qt3DInput::Input::Axis::m_axisValue'.
    """
    #  reads the data member float Qt3DInput::Input::Axis::m_axisValue
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input4Axis11m_axisValue',
    )

  def inputs(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId> Qt3DInput::Input::Axis::inputs()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dinput-input-axis.html#inputs

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId> Qt3DInput::Input::Axis::inputs() const
    address = self.uglySide.call('ritual_ZNK9Qt3DInput5Input4Axis6inputsEv')
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def axisValue(self) -> float:
    """
    Calls Qt's 'float Qt3DInput::Input::Axis::axisValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-axis.html#axisValue
    """
    #  float Qt3DInput::Input::Axis::axisValue() const
    return self.uglySide.call('ritual_ZNK9Qt3DInput5Input4Axis9axisValueEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputs.SET
  def _setM_inputs(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::Input::Axis::m_inputs'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_inputs', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::Input::Axis::m_inputs
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input4Axis8m_inputs', self._valueOf(value),
    )

  @m_axisValue.SET
  def _setM_axisValue(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DInput::Input::Axis::m_axisValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_axisValue', value, int, float)
    #  writes the data member float Qt3DInput::Input::Axis::m_axisValue
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input4Axis11m_axisValue', value,
    )

  @overload(float)
  def setAxisValue(self, axisValue: float) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::Axis::setAxisValue(float axisValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-axis.html#setAxisValue

    Parameters
    ----------

    axisValue : float
      Passed on as it is.
    """
    #  void Qt3DInput::Input::Axis::setAxisValue(float axisValue)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input4Axis12setAxisValueEf', axisValue,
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
    Notes what was given, for Qt's 'Qt3DInput::Input::Axis::Axis()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3dinput-input-axis.html#Axis
    """
    #  Qt3DInput::Input::Axis::Axis()
    self._noteCreation(Axis, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input4AxisC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::Axis::cleanup()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dinput-input-axis.html#cleanup
    """
    #  void Qt3DInput::Input::Axis::cleanup()
    self.uglySide.call('ritual_ZN9Qt3DInput5Input4Axis7cleanupEv')

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::Axis::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-axis.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DInput::Input::Axis::syncFromFrontEnd(const Qt3DCore::QNode
    #      *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN9Qt3DInput5Input4Axis16syncFromFrontEndEPKN8Qt3DCore5QNod'
        'eEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9Qt3DInput5Input4Axis16syncFromFrontEndEPKN8Qt3DCor'
          'e5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
