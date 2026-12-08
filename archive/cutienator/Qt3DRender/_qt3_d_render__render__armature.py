"""
Qt3DRender::Render::Armature binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/armature_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::Render::Armature to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Armature(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::Armature: a plain Python object
  standing in front of one C++ Qt3DRender::Render::Armature.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::Armature is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::Armature that has a ritual and
  that Python can call so far, 4 names in all: 'syncFromFrontEnd', 'cleanup',
  'skeletonId', 'skinningPaletteUniform'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's Qt3DRender::Render::Armature
  that Python can read are attributes, 2 in all: 'm_skeletonId',
  'm_skinningPaletteUniform'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const UniformValue
    &Qt3DRender::Render::Armature::skinningPaletteUniform() const': takes in
    Python what 'UniformValue
    &Qt3DRender::Render::Armature::skinningPaletteUniform()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::Armature is created at the first use, not by
    'Qt3DRender::Render::Armature(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::Armature.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::Armature'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::Armature, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_skeletonId = Field()
  m_skinningPaletteUniform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_skeletonId.GET
  def _getM_skeletonId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Armature::m_skeletonId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Armature. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Armature::m_skeletonId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Armature12m_skeletonId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_skinningPaletteUniform.GET
  def _getM_skinningPaletteUniform(self) -> Qt3DRender.Render.UniformValue:
    """
    Reads Qt's data member 'Qt3DRender::Render::UniformValue
    Qt3DRender::Render::Armature::m_skinningPaletteUniform' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Armature. It keeps this object alive while it is
    held.
    """
    #  reads the data member UniformValue
    #      Qt3DRender::Render::Armature::m_skinningPaletteUniform
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Armature24m_skinningPaletteUniform',
    )
    return Qt3DRender.Render.UniformValue._cuteInside(address, self)

  def skeletonId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId Qt3DRender::Render::Armature::skeletonId()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-armature.html#skeletonId

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::Armature::skeletonId() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Armature10skeletonIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_skeletonId.SET
  def _setM_skeletonId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Armature::m_skeletonId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_skeletonId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Armature::m_skeletonId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Armature12m_skeletonId',
        self._valueOf(value),
    )

  @m_skinningPaletteUniform.SET
  def _setM_skinningPaletteUniform(
      self,
      value: Qt3DRender.Render.UniformValue,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::UniformValue
    Qt3DRender::Render::Armature::m_skinningPaletteUniform'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Render.UniformValue):
      raise TypeException(
          'm_skinningPaletteUniform', value, Qt3DRender.Render.UniformValue)
    #  writes the data member UniformValue
    #      Qt3DRender::Render::Armature::m_skinningPaletteUniform
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Armature24m_skinningPaletteUniform',
        self._valueOf(value),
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
    'Qt3DRender::Render::Armature::Armature()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-armature.html#Armature
    """
    #  Qt3DRender::Render::Armature::Armature()
    self._noteCreation(Armature, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render8ArmatureC1Ev',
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
    Calls Qt's 'void Qt3DRender::Render::Armature::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-armature.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::Armature::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render8Armature16syncFromFrontEndEPKN8Qt3DCo'
        're5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render8Armature16syncFromFrontEndEPKN8'
          'Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Armature::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-armature.html#cleanup
    """
    #  void Qt3DRender::Render::Armature::cleanup()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render8Armature7cleanupEv')

  def skinningPaletteUniform(
      self,
  ) -> Optional[Qt3DRender.Render.UniformValue]:
    """
    Calls Qt's 'UniformValue
    &Qt3DRender::Render::Armature::skinningPaletteUniform()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-armature.html

    Returns
    -------

    Optional[Qt3DRender.Render.UniformValue]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  UniformValue &Qt3DRender::Render::Armature::skinningPaletteUniform()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render8Armature22skinningPaletteUniformEv',
    )
    return Qt3DRender.Render.UniformValue._cuteAt(address)
