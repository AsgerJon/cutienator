"""
Qt3DCore::CoreSettings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/coresettings_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::CoreSettings to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CoreSettings(Qt3DCore.QBackendNode):
  """
  The cute side of Qt's Qt3DCore::CoreSettings: a plain Python object
  standing in front of one C++ Qt3DCore::CoreSettings.

  It is built on the cute 'Qt3DCore::QBackendNode', as Qt's
  Qt3DCore::CoreSettings is built on Qt's Qt3DCore::QBackendNode, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::CoreSettings that has a ritual and that
  Python can call so far, 2 names in all: 'setAspect', 'syncFromFrontEnd'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::CoreSettings that Python can read are attributes, 1 in all:
  'm_aspect'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DCore::CoreSettings is created at the first use, not by
    'Qt3DCore::CoreSettings(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::CoreSettings.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::CoreSettings'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::CoreSettings, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_aspect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspect.GET
  def _getM_aspect(self) -> Optional[Qt3DCore.QCoreAspect]:
    """
    Reads Qt's data member 'Qt3DCore::QCoreAspect *
    Qt3DCore::CoreSettings::m_aspect'.
    """
    #  reads the data member QCoreAspect * Qt3DCore::CoreSettings::m_aspect
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore12CoreSettings8m_aspect',
    )
    return Qt3DCore.QCoreAspect._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspect.SET
  def _setM_aspect(self, value: Qt3DCore.QCoreAspect) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QCoreAspect *
    Qt3DCore::CoreSettings::m_aspect'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QCoreAspect, NoneType)):
      raise TypeException('m_aspect', value, Qt3DCore.QCoreAspect, NoneType)
    #  writes the data member QCoreAspect * Qt3DCore::CoreSettings::m_aspect
    self.uglySide.call(
        'ritual_set_8Qt3DCore12CoreSettings8m_aspect',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DCore.QCoreAspect'])
  @overload(NoneType)
  def setAspect(self, aspect: Optional[Qt3DCore.QCoreAspect]) -> None:
    """
    Calls Qt's 'void Qt3DCore::CoreSettings::setAspect(QCoreAspect *aspect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-coresettings.html#setAspect

    Parameters
    ----------

    aspect : Optional[Qt3DCore.QCoreAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::CoreSettings::setAspect(QCoreAspect *aspect)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore12CoreSettings9setAspectEPNS_11QCoreAspectE',
        self._addressOf(aspect),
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
    Notes what was given, for Qt's 'Qt3DCore::CoreSettings::CoreSettings()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-coresettings.html#CoreSettings
    """
    #  Qt3DCore::CoreSettings::CoreSettings()
    self._noteCreation(CoreSettings, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore12CoreSettingsC1Ev',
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

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DCore::CoreSettings::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-coresettings.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DCore::CoreSettings::syncFromFrontEnd(const Qt3DCore::QNode
    #      *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN8Qt3DCore12CoreSettings16syncFromFrontEndEPKNS_5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8Qt3DCore12CoreSettings16syncFromFrontEndEPKNS_5QNo'
          'deEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
