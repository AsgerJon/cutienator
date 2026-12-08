"""
Qt3DRender::Render::ParameterPack binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/parameterpack_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::ParameterPack to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore


class ParameterPack(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::ParameterPack: a plain Python
  object standing in front of one C++ Qt3DRender::Render::ParameterPack.

  C++ hands a Qt3DRender::Render::ParameterPack around as a copy, so every
  C++ Qt3DRender::Render::ParameterPack behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::ParameterPack that has a ritual
  and that Python can call so far, 5 names in all: 'clear',
  'appendParameter', 'removeParameter', 'parameters', 'setParameters'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::ParameterPack that Python can read are attributes, 1 in
  all: 'm_peers'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::ParameterPack::~ParameterPack()': the
    destructor: Python removes its C++ Qt3DRender::Render::ParameterPack by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::ParameterPack is created at the first use,
    not by 'Qt3DRender::Render::ParameterPack(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::ParameterPack back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Render::ParameterPack.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::ParameterPack'

  #  Qt's '~Qt3DRender::Render::ParameterPack()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::ParameterPack
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render13ParameterPackD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::ParameterPack, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_peers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_peers.GET
  def _getM_peers(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::ParameterPack::m_peers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::ParameterPack. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::ParameterPack::m_peers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13ParameterPack7m_peers',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  def parameters(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::ParameterPack::parameters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-parameterpack.html#parameters

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::ParameterPack::parameters() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13ParameterPack10parametersEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_peers.SET
  def _setM_peers(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::ParameterPack::m_peers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_peers', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::ParameterPack::m_peers
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13ParameterPack7m_peers',
        self._valueOf(value),
    )

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def setParameters(self, parameterIds: QList[Qt3DCore.QNodeId]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::ParameterPack::setParameters(const
    Qt3DCore::QNodeIdVector &parameterIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-parameterpack.html#setParameters

    Parameters
    ----------

    parameterIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Render::ParameterPack::setParameters(const
    #      Qt3DCore::QNodeIdVector &parameterIds)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13ParameterPack13setParametersERK5QLis'
        'tIN8Qt3DCore7QNodeIdEE',
        self._valueOf(parameterIds),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ParameterPack:
    """
    Gives a new Qt3DRender::Render::ParameterPack made by Qt's copy
    constructor: a C++ Qt3DRender::Render::ParameterPack of its own, which
    Python owns, holding what this one holds.
    """
    return ParameterPack(self)

  def __deepcopy__(self, memo: dict) -> ParameterPack:
    """As '__copy__': C++ copies a Qt3DRender::Render::ParameterPack whole."""
    return ParameterPack(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::ParameterPack::ParameterPack()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-parameterpack.html#ParameterPack
    """
    #  Qt3DRender::Render::ParameterPack::ParameterPack()
    self._noteCreation(ParameterPack, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render13ParameterPackC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ParameterPack) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::ParameterPack::ParameterPack(const
    Qt3DRender::Render::ParameterPack &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-parameterpack.html#ParameterPack

    Parameters
    ----------

    other : ParameterPack
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::ParameterPack, which stays Python's own.
    """
    #  Qt3DRender::Render::ParameterPack::ParameterPack(const
    #      Qt3DRender::Render::ParameterPack &other)
    self._noteCreation(ParameterPack, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render13ParameterPackC1ERKS1_',
        self._valueOf(other),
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

  def clear(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::ParameterPack::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-parameterpack.html#clear
    """
    #  void Qt3DRender::Render::ParameterPack::clear()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render13ParameterPack5clearEv')

  @overload(WAIT['Qt3DCore.QNodeId'])
  def appendParameter(self, parameterId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::ParameterPack::appendParameter(Qt3DCore::QNodeId
    parameterId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-parameterpack.html

    Parameters
    ----------

    parameterId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::ParameterPack::appendParameter(Qt3DCore::
    #      QNodeId parameterId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13ParameterPack15appendParameterEN8Qt3'
        'DCore7QNodeIdE',
        self._valueOf(parameterId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeParameter(self, parameterId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::ParameterPack::removeParameter(Qt3DCore::QNodeId
    parameterId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-parameterpack.html

    Parameters
    ----------

    parameterId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::ParameterPack::removeParameter(Qt3DCore::
    #      QNodeId parameterId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13ParameterPack15removeParameterEN8Qt3'
        'DCore7QNodeIdE',
        self._valueOf(parameterId),
    )
