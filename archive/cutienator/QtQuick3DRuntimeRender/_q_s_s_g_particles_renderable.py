"""
QSSGParticlesRenderable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGParticlesRenderable to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QSSGRenderableObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGParticlesRenderable(QSSGRenderableObject):
  """
  The cute side of Qt's QSSGParticlesRenderable: a plain Python object
  standing in front of one C++ QSSGParticlesRenderable.

  It is built on the cute 'QSSGRenderableObject', as Qt's
  QSSGParticlesRenderable is built on Qt's QSSGRenderableObject, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QSSGParticlesRenderable yet. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QSSGParticlesRenderable that Python can read are
  attributes, 6 in all: 'renderer', 'particles', 'firstImage', 'colorTable',
  'globalTransform', 'opacity'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGParticlesRenderable::QSSGParticlesRenderable(
    QSSGRenderableObjectFlags inFlags, const QVector3D &inWorldCenterPt,
    QSSGRenderer *rendr, const QMatrix4x4 &inGlobalTransform, const
    QSSGRenderParticles &inParticles, QSSGRenderableImage *inFirstImage,
    QSSGRenderableImage *inColorTable, const QSSGShaderLightListView
    &inLights, float inOpacity, QSSGShaderParticleMaterialKey inShaderKey)':
    names 'QSSGShaderLightListView', which has no cute class yet.
  - Qt's 'reads the data member const QSSGShaderLightListView &
    QSSGParticlesRenderable::lights': gives 'QSSGDataView<QSSGShaderLight>',
    which has no cute class yet.

  What has no ritual
  ------------------

  4 of the 5 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSSGParticlesRenderable is created at the first use, not by
    'QSSGParticlesRenderable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGParticlesRenderable.
  - Each name of Qt's QSSGParticlesRenderable that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGParticlesRenderable'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGParticlesRenderable, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  renderer = Field()
  particles = Field()
  firstImage = Field()
  colorTable = Field()
  globalTransform = Field()
  opacity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderer.GET
  def _getRenderer(self) -> Optional[QSSGRenderer]:
    """
    Reads Qt's data member 'QSSGRenderer *
    QSSGParticlesRenderable::renderer'.
    """
    #  reads the data member QSSGRenderer * QSSGParticlesRenderable::renderer
    address = self.uglySide.call(
        'ritual_get_23QSSGParticlesRenderable8renderer',
    )
    from . import QSSGRenderer
    return QSSGRenderer._cuteAt(address)

  @particles.GET
  def _getParticles(self) -> Optional[QSSGRenderParticles]:
    """
    Reads Qt's data member 'const QSSGRenderParticles &
    QSSGParticlesRenderable::particles'.
    """
    #  reads the data member const QSSGRenderParticles &
    #      QSSGParticlesRenderable::particles
    address = self.uglySide.call(
        'ritual_get_23QSSGParticlesRenderable9particles',
    )
    from . import QSSGRenderParticles
    return QSSGRenderParticles._cuteAt(address)

  @firstImage.GET
  def _getFirstImage(self) -> Optional[QSSGRenderableImage]:
    """
    Reads Qt's data member 'QSSGRenderableImage *
    QSSGParticlesRenderable::firstImage'.
    """
    #  reads the data member QSSGRenderableImage *
    #      QSSGParticlesRenderable::firstImage
    address = self.uglySide.call(
        'ritual_get_23QSSGParticlesRenderable10firstImage',
    )
    from . import QSSGRenderableImage
    return QSSGRenderableImage._cuteAt(address)

  @colorTable.GET
  def _getColorTable(self) -> Optional[QSSGRenderableImage]:
    """
    Reads Qt's data member 'QSSGRenderableImage *
    QSSGParticlesRenderable::colorTable'.
    """
    #  reads the data member QSSGRenderableImage *
    #      QSSGParticlesRenderable::colorTable
    address = self.uglySide.call(
        'ritual_get_23QSSGParticlesRenderable10colorTable',
    )
    from . import QSSGRenderableImage
    return QSSGRenderableImage._cuteAt(address)

  @globalTransform.GET
  def _getGlobalTransform(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    QSSGParticlesRenderable::globalTransform' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGParticlesRenderable. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      QSSGParticlesRenderable::globalTransform
    address = self.uglySide.call(
        'ritual_get_23QSSGParticlesRenderable15globalTransform',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'float QSSGParticlesRenderable::opacity'.
    """
    #  reads the data member float QSSGParticlesRenderable::opacity
    return self.uglySide.call('ritual_get_23QSSGParticlesRenderable7opacity')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderer.SET
  def _setRenderer(self, value: QSSGRenderer) -> None:
    """
    Writes Qt's data member 'QSSGRenderer *
    QSSGParticlesRenderable::renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderer
    if not isinstance(value, (QSSGRenderer, NoneType)):
      raise TypeException('renderer', value, QSSGRenderer, NoneType)
    #  writes the data member QSSGRenderer *
    #      QSSGParticlesRenderable::renderer
    self.uglySide.call(
        'ritual_set_23QSSGParticlesRenderable8renderer',
        self._addressOf(value),
    )

  @firstImage.SET
  def _setFirstImage(self, value: QSSGRenderableImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderableImage *
    QSSGParticlesRenderable::firstImage'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderableImage
    if not isinstance(value, (QSSGRenderableImage, NoneType)):
      raise TypeException('firstImage', value, QSSGRenderableImage, NoneType)
    #  writes the data member QSSGRenderableImage *
    #      QSSGParticlesRenderable::firstImage
    self.uglySide.call(
        'ritual_set_23QSSGParticlesRenderable10firstImage',
        self._addressOf(value),
    )

  @colorTable.SET
  def _setColorTable(self, value: QSSGRenderableImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderableImage *
    QSSGParticlesRenderable::colorTable'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderableImage
    if not isinstance(value, (QSSGRenderableImage, NoneType)):
      raise TypeException('colorTable', value, QSSGRenderableImage, NoneType)
    #  writes the data member QSSGRenderableImage *
    #      QSSGParticlesRenderable::colorTable
    self.uglySide.call(
        'ritual_set_23QSSGParticlesRenderable10colorTable',
        self._addressOf(value),
    )

  @globalTransform.SET
  def _setGlobalTransform(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QSSGParticlesRenderable::globalTransform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('globalTransform', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QSSGParticlesRenderable::globalTransform
    self.uglySide.call(
        'ritual_set_23QSSGParticlesRenderable15globalTransform',
        self._valueOf(value),
    )

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGParticlesRenderable::opacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member float QSSGParticlesRenderable::opacity
    self.uglySide.call('ritual_set_23QSSGParticlesRenderable7opacity', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSSGParticlesRenderable::QSSGParticlesRenderable(
    QSSGRenderableObjectFlags inFlags, const QVector3D &inWorldCenterPt,
    QSSGRenderer *rendr, const QMatrix4x4 &inGlobalTransform, const
    QSSGRenderParticles &inParticles, QSSGRenderableImage *inFirstImage,
    QSSGRenderableImage *inColorTable, const QSSGShaderLightListView
    &inLights, float inOpacity, QSSGShaderParticleMaterialKey inShaderKey)':
    names 'QSSGShaderLightListView', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGParticlesRenderable.__init__' has no cute function yet. Qt's "
        "'QSSGParticlesRenderable::QSSGParticlesRenderable(QSSGRenderableObj"
        "ectFlags inFlags, const QVector3D &inWorldCenterPt, QSSGRenderer "
        "*rendr, const QMatrix4x4 &inGlobalTransform, const "
        "QSSGRenderParticles &inParticles, QSSGRenderableImage "
        "*inFirstImage, QSSGRenderableImage *inColorTable, const "
        "QSSGShaderLightListView &inLights, float inOpacity, "
        "QSSGShaderParticleMaterialKey inShaderKey)': names "
        "'QSSGShaderLightListView', which has no cute class yet.")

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
