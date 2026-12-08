"""
Qt3DRender::Render::TextureImageFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/textureimage_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::TextureImageFunctor to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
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


class TextureImageFunctor(Qt3DCore.QBackendNodeMapper):
  """
  The cute side of Qt's Qt3DRender::Render::TextureImageFunctor: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::TextureImageFunctor.

  It is built on the cute 'Qt3DCore::QBackendNodeMapper', as Qt's
  Qt3DRender::Render::TextureImageFunctor is built on Qt's
  Qt3DCore::QBackendNodeMapper, and has everything that class has.

  C++ hands a Qt3DRender::Render::TextureImageFunctor around as a copy, so
  every C++ Qt3DRender::Render::TextureImageFunctor behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::TextureImageFunctor that has a
  ritual and that Python can call so far, 3 names in all: 'create', 'get',
  'destroy'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's Qt3DRender::Render::TextureImageFunctor that Python can
  read are attributes, 2 in all: 'm_renderer', 'm_textureImageManager'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::TextureImageFunctor::~TextureImageFunctor()':
    the destructor: Python removes its C++
    Qt3DRender::Render::TextureImageFunctor by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::TextureImageFunctor is created at the first
    use, not by 'Qt3DRender::Render::TextureImageFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::TextureImageFunctor back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::Render::TextureImageFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::TextureImageFunctor'

  #  Qt's '~Qt3DRender::Render::TextureImageFunctor()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DRender::Render::TextureImageFunctor behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render19TextureImageFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::TextureImageFunctor, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_renderer = Field()
  m_textureImageManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Qt3DRender.Render.AbstractRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::TextureImageFunctor::m_renderer'.
    """
    #  reads the data member AbstractRenderer *
    #      Qt3DRender::Render::TextureImageFunctor::m_renderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render19TextureImageFunctor10m_renderer',
    )
    return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

  @m_textureImageManager.GET
  def _getM_textureImageManager(
      self,
  ) -> Optional[Qt3DRender.Render.TextureImageManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::TextureImageManager *
    Qt3DRender::Render::TextureImageFunctor::m_textureImageManager'.
    """
    #  reads the data member TextureImageManager *
    #      Qt3DRender::Render::TextureImageFunctor::m_textureImageManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render19TextureImageFunctor21m_textureImag'
        'eManager',
    )
    return Qt3DRender.Render.TextureImageManager._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def create(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DRender::Render::TextureImageFunctor::create(Qt3DCore::QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureimagefunctor.html#create

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QBackendNode
    #      *Qt3DRender::Render::TextureImageFunctor::create(Qt3DCore::QNodeId
    #      id) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render19TextureImageFunctor6createEN8Qt3DCo'
        're7QNodeIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QBackendNode._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def get(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DRender::Render::TextureImageFunctor::get(Qt3DCore::QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureimagefunctor.html#get

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QBackendNode
    #      *Qt3DRender::Render::TextureImageFunctor::get(Qt3DCore::QNodeId
    #      id) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render19TextureImageFunctor3getEN8Qt3DCore7'
        'QNodeIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QBackendNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.SET
  def _setM_renderer(
      self,
      value: Qt3DRender.Render.AbstractRenderer,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::TextureImageFunctor::m_renderer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AbstractRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, Qt3DRender.Render.AbstractRenderer, NoneType)
    #  writes the data member AbstractRenderer *
    #      Qt3DRender::Render::TextureImageFunctor::m_renderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render19TextureImageFunctor10m_renderer',
        self._addressOf(value),
    )

  @m_textureImageManager.SET
  def _setM_textureImageManager(
      self,
      value: Qt3DRender.Render.TextureImageManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::TextureImageManager *
    Qt3DRender::Render::TextureImageFunctor::m_textureImageManager'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.TextureImageManager, NoneType)):
      raise TypeException(
          'm_textureImageManager', value, Qt3DRender.Render.TextureImageManager, NoneType)
    #  writes the data member TextureImageManager *
    #      Qt3DRender::Render::TextureImageFunctor::m_textureImageManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render19TextureImageFunctor21m_textureImag'
        'eManager',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TextureImageFunctor:
    """
    Gives a new Qt3DRender::Render::TextureImageFunctor made by Qt's copy
    constructor: a C++ Qt3DRender::Render::TextureImageFunctor of its own,
    which Python owns, holding what this one holds.
    """
    return TextureImageFunctor(self)

  def __deepcopy__(self, memo: dict) -> TextureImageFunctor:
    """As '__copy__': C++ copies a Qt3DRender::Render::TextureImageFunctor whole."""
    return TextureImageFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      WAIT['Qt3DRender.Render.AbstractRenderer'],
      WAIT['Qt3DRender.Render.TextureImageManager'],
  )
  @overload(WAIT['Qt3DRender.Render.AbstractRenderer'], NoneType)
  @overload(NoneType, WAIT['Qt3DRender.Render.TextureImageManager'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      renderer: Optional[Qt3DRender.Render.AbstractRenderer],
      textureImageManager: Optional[Qt3DRender.Render.TextureImageManager],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::TextureImageFunctor::TextureImageFunctor(
    AbstractRenderer *renderer, TextureImageManager *textureImageManager)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureimagefunctor.html

    Parameters
    ----------

    renderer : Optional[Qt3DRender.Render.AbstractRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    textureImageManager : Optional[Qt3DRender.Render.TextureImageManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Render::TextureImageFunctor::TextureImageFunctor(
    #      AbstractRenderer *renderer, TextureImageManager
    #      *textureImageManager)
    self._noteCreation(TextureImageFunctor, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render19TextureImageFunctorC1EPNS0_16Abstrac'
        'tRendererEPNS0_19TextureImageManagerE',
        self._addressOf(renderer), self._addressOf(textureImageManager),
    ))

  @overload(THIS)
  def __init__(self, other: TextureImageFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::TextureImageFunctor::TextureImageFunctor(const
    Qt3DRender::Render::TextureImageFunctor &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureimagefunctor.html

    Parameters
    ----------

    other : TextureImageFunctor
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::TextureImageFunctor, which stays Python's own.
    """
    #  Qt3DRender::Render::TextureImageFunctor::TextureImageFunctor(const
    #      Qt3DRender::Render::TextureImageFunctor &other)
    self._noteCreation(TextureImageFunctor, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render19TextureImageFunctorC1ERKS1_',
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

  @overload(WAIT['Qt3DCore.QNodeId'])
  def destroy(self, id: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::TextureImageFunctor::destroy(Qt3DCore::QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureimagefunctor.html#destroy

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void
    #      Qt3DRender::Render::TextureImageFunctor::destroy(Qt3DCore::QNodeId
    #      id) const
    self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render19TextureImageFunctor7destroyEN8Qt3DC'
        'ore7QNodeIdE',
        self._valueOf(id),
    )
