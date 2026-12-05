"""
Qt3DExtras::DistanceFieldTextRendererPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/distancefieldtextrenderer_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::DistanceFieldTextRendererPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DistanceFieldTextRendererPrivate(Qt3DCore.QEntityPrivate):
  """
  The cute side of Qt's Qt3DExtras::DistanceFieldTextRendererPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::DistanceFieldTextRendererPrivate.

  It is built on the cute 'Qt3DCore::QEntityPrivate', as Qt's
  Qt3DExtras::DistanceFieldTextRendererPrivate is built on Qt's
  Qt3DCore::QEntityPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::DistanceFieldTextRendererPrivate that
  has a ritual and that Python can call so far, 1 name in all: 'q_func'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::DistanceFieldTextRendererPrivate that Python can read are
  attributes, 8 in all: 'm_renderer', 'm_geometry', 'm_positionAttr',
  'm_texCoordAttr', 'm_indexAttr', 'm_vertexBuffer', 'm_indexBuffer',
  'm_material'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DExtras::DistanceFieldTextRendererPrivate::
    ~DistanceFieldTextRendererPrivate()': the destructor: Python never
    removes a C++ Qt3DExtras::DistanceFieldTextRendererPrivate.
  - Qt's 'const DistanceFieldTextRenderer
    *Qt3DExtras::DistanceFieldTextRendererPrivate::q_func() const': takes in
    Python what 'DistanceFieldTextRenderer
    *Qt3DExtras::DistanceFieldTextRendererPrivate::q_func()' takes.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on 'vtable for Qt3DExtras.

  What to expect
  --------------

  - The C++ Qt3DExtras::DistanceFieldTextRendererPrivate is created at the
    first use, not by 'Qt3DExtras::DistanceFieldTextRendererPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DExtras::DistanceFieldTextRendererPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::DistanceFieldTextRendererPrivate'

  #  A C++ Qt3DExtras::DistanceFieldTextRendererPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_DistanceFieldTextRendererPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::DistanceFieldTextRendererPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_renderer = Field()
  m_geometry = Field()
  m_positionAttr = Field()
  m_texCoordAttr = Field()
  m_indexAttr = Field()
  m_vertexBuffer = Field()
  m_indexBuffer = Field()
  m_material = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Qt3DRender.QGeometryRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::QGeometryRenderer *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_renderer'.
    """
    #  reads the data member Qt3DRender::QGeometryRenderer *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_renderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32DistanceFieldTextRendererPrivate10m_rende'
        'rer',
    )
    return Qt3DRender.QGeometryRenderer._cuteAt(address)

  @m_geometry.GET
  def _getM_geometry(self) -> Optional[Qt3DCore.QGeometry]:
    """
    Reads Qt's data member 'Qt3DCore::QGeometry *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_geometry'.
    """
    #  reads the data member Qt3DCore::QGeometry *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_geometry
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32DistanceFieldTextRendererPrivate10m_geome'
        'try',
    )
    return Qt3DCore.QGeometry._cuteAt(address)

  @m_positionAttr.GET
  def _getM_positionAttr(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_positionAttr'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_positionAttr
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32DistanceFieldTextRendererPrivate14m_posit'
        'ionAttr',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_texCoordAttr.GET
  def _getM_texCoordAttr(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_texCoordAttr'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_texCoordAttr
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32DistanceFieldTextRendererPrivate14m_texCo'
        'ordAttr',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_indexAttr.GET
  def _getM_indexAttr(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_indexAttr'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_indexAttr
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32DistanceFieldTextRendererPrivate11m_index'
        'Attr',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_vertexBuffer.GET
  def _getM_vertexBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_vertexBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_vertexBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32DistanceFieldTextRendererPrivate14m_verte'
        'xBuffer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  @m_indexBuffer.GET
  def _getM_indexBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_indexBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_indexBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32DistanceFieldTextRendererPrivate13m_index'
        'Buffer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  @m_material.GET
  def _getM_material(self) -> Optional[Qt3DExtras.QText2DMaterial]:
    """
    Reads Qt's data member 'Qt3DExtras::QText2DMaterial *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_material'.
    """
    #  reads the data member QText2DMaterial *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_material
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32DistanceFieldTextRendererPrivate10m_mater'
        'ial',
    )
    return Qt3DExtras.QText2DMaterial._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.SET
  def _setM_renderer(self, value: Qt3DRender.QGeometryRenderer) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QGeometryRenderer *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_renderer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QGeometryRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, Qt3DRender.QGeometryRenderer, NoneType)
    #  writes the data member Qt3DRender::QGeometryRenderer *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_renderer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32DistanceFieldTextRendererPrivate10m_rende'
        'rer',
        self._addressOf(value),
    )

  @m_geometry.SET
  def _setM_geometry(self, value: Qt3DCore.QGeometry) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QGeometry *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_geometry'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QGeometry, NoneType)):
      raise TypeException('m_geometry', value, Qt3DCore.QGeometry, NoneType)
    #  writes the data member Qt3DCore::QGeometry *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_geometry
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32DistanceFieldTextRendererPrivate10m_geome'
        'try',
        self._addressOf(value),
    )

  @m_positionAttr.SET
  def _setM_positionAttr(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_positionAttr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_positionAttr', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_positionAttr
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32DistanceFieldTextRendererPrivate14m_posit'
        'ionAttr',
        self._addressOf(value),
    )

  @m_texCoordAttr.SET
  def _setM_texCoordAttr(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_texCoordAttr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_texCoordAttr', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_texCoordAttr
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32DistanceFieldTextRendererPrivate14m_texCo'
        'ordAttr',
        self._addressOf(value),
    )

  @m_indexAttr.SET
  def _setM_indexAttr(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_indexAttr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_indexAttr', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_indexAttr
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32DistanceFieldTextRendererPrivate11m_index'
        'Attr',
        self._addressOf(value),
    )

  @m_vertexBuffer.SET
  def _setM_vertexBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_vertexBuffer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException(
          'm_vertexBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_vertexBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32DistanceFieldTextRendererPrivate14m_verte'
        'xBuffer',
        self._addressOf(value),
    )

  @m_indexBuffer.SET
  def _setM_indexBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_indexBuffer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException('m_indexBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_indexBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32DistanceFieldTextRendererPrivate13m_index'
        'Buffer',
        self._addressOf(value),
    )

  @m_material.SET
  def _setM_material(self, value: Qt3DExtras.QText2DMaterial) -> None:
    """
    Writes Qt's data member 'Qt3DExtras::QText2DMaterial *
    Qt3DExtras::DistanceFieldTextRendererPrivate::m_material'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DExtras.QText2DMaterial, NoneType)):
      raise TypeException(
          'm_material', value, Qt3DExtras.QText2DMaterial, NoneType)
    #  writes the data member QText2DMaterial *
    #      Qt3DExtras::DistanceFieldTextRendererPrivate::m_material
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32DistanceFieldTextRendererPrivate10m_mater'
        'ial',
        self._addressOf(value),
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
    'Qt3DExtras::DistanceFieldTextRendererPrivate::
    DistanceFieldTextRendererPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-distancefieldtextrendererprivate.html
    """
    #  Qt3DExtras::DistanceFieldTextRendererPrivate::
    #      DistanceFieldTextRendererPrivate()
    self._noteCreation(
        DistanceFieldTextRendererPrivate, lambda: Rituals.callFrom(
            'Qt3DExtras',
            'ritual_ZN10Qt3DExtras32DistanceFieldTextRendererPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DExtras.DistanceFieldTextRenderer]:
    """
    Calls Qt's 'DistanceFieldTextRenderer
    *Qt3DExtras::DistanceFieldTextRendererPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-distancefieldtextrendererprivate.html

    Returns
    -------

    Optional[Qt3DExtras.DistanceFieldTextRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DistanceFieldTextRenderer
    #      *Qt3DExtras::DistanceFieldTextRendererPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras32DistanceFieldTextRendererPrivate6q_funcEv',
    )
    return Qt3DExtras.DistanceFieldTextRenderer._cuteAt(address)
