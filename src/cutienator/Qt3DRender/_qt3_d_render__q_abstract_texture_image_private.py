"""
Qt3DRender::QAbstractTextureImagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qabstracttextureimage_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QAbstractTextureImagePrivate to be private: it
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QAbstractTextureImagePrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QAbstractTextureImagePrivate: a plain
  Python object standing in front of one C++
  Qt3DRender::QAbstractTextureImagePrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QAbstractTextureImagePrivate is built on Qt's
  Qt3DCore::QNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QAbstractTextureImagePrivate that has a
  ritual and that Python can call so far, 2 names in all: 'q_func',
  'dataGenerator'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's Qt3DRender::QAbstractTextureImagePrivate that Python
  can read are attributes, 3 in all: 'm_mipLevel', 'm_layer', 'm_face'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::QAbstractTextureImagePrivate::~QAbstractTextureImagePrivate(
    )': the destructor: Python never removes a C++
    Qt3DRender::QAbstractTextureImagePrivate.
  - Qt's 'const QAbstractTextureImage
    *Qt3DRender::QAbstractTextureImagePrivate::q_func() const': takes in
    Python what 'QAbstractTextureImage
    *Qt3DRender::QAbstractTextureImagePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QAbstractTextureImagePrivate is created at the first
    use, not by 'Qt3DRender::QAbstractTextureImagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QAbstractTextureImagePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QAbstractTextureImagePrivate'

  #  A C++ Qt3DRender::QAbstractTextureImagePrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QAbstractTextureImagePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QAbstractTextureImagePrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_mipLevel = Field()
  m_layer = Field()
  m_face = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mipLevel.GET
  def _getM_mipLevel(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QAbstractTextureImagePrivate::m_mipLevel'.
    """
    #  reads the data member int
    #      Qt3DRender::QAbstractTextureImagePrivate::m_mipLevel
    return self.uglySide.call(
        'ritual_get_10Qt3DRender28QAbstractTextureImagePrivate10m_mipLevel',
    )

  @m_layer.GET
  def _getM_layer(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QAbstractTextureImagePrivate::m_layer'.
    """
    #  reads the data member int
    #      Qt3DRender::QAbstractTextureImagePrivate::m_layer
    return self.uglySide.call(
        'ritual_get_10Qt3DRender28QAbstractTextureImagePrivate7m_layer',
    )

  @m_face.GET
  def _getM_face(self) -> Qt3DRender.QAbstractTexture.CubeMapFace:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::CubeMapFace
    Qt3DRender::QAbstractTextureImagePrivate::m_face'.
    """
    #  reads the data member QAbstractTexture::CubeMapFace
    #      Qt3DRender::QAbstractTextureImagePrivate::m_face
    return Qt3DRender.QAbstractTexture.CubeMapFace(self.uglySide.call(
        'ritual_get_10Qt3DRender28QAbstractTextureImagePrivate6m_face',
    ))

  def dataGenerator(self) -> Optional[Qt3DRender.QTextureImageDataGenerator]:
    """
    Calls Qt's 'QTextureImageDataGeneratorPtr
    Qt3DRender::QAbstractTextureImagePrivate::dataGenerator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstracttextureimageprivate.html

    Returns
    -------

    Optional[Qt3DRender.QTextureImageDataGenerator]
      The cute object the
      QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QTextureImageDataGeneratorPtr
    #      Qt3DRender::QAbstractTextureImagePrivate::dataGenerator() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender28QAbstractTextureImagePrivate13dataGenerato'
        'rEv',
    )
    return Qt3DRender.QTextureImageDataGenerator._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QAbstractTextureImagePrivate__qsp_Qt3DRender_QText'
            'ureImageDataGenerator'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mipLevel.SET
  def _setM_mipLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QAbstractTextureImagePrivate::m_mipLevel'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipLevel', value, int)
    #  writes the data member int
    #      Qt3DRender::QAbstractTextureImagePrivate::m_mipLevel
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QAbstractTextureImagePrivate10m_mipLevel',
        value,
    )

  @m_layer.SET
  def _setM_layer(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QAbstractTextureImagePrivate::m_layer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layer', value, int)
    #  writes the data member int
    #      Qt3DRender::QAbstractTextureImagePrivate::m_layer
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QAbstractTextureImagePrivate7m_layer',
        value,
    )

  @m_face.SET
  def _setM_face(
      self,
      value: Qt3DRender.QAbstractTexture.CubeMapFace,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::CubeMapFace
    Qt3DRender::QAbstractTextureImagePrivate::m_face'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.CubeMapFace):
      raise TypeException(
          'm_face', value, Qt3DRender.QAbstractTexture.CubeMapFace)
    #  writes the data member QAbstractTexture::CubeMapFace
    #      Qt3DRender::QAbstractTextureImagePrivate::m_face
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QAbstractTextureImagePrivate6m_face',
        value.value,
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
    'Qt3DRender::QAbstractTextureImagePrivate::QAbstractTextureImagePrivate(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstracttextureimageprivate.html
    """
    #  Qt3DRender::QAbstractTextureImagePrivate::
    #      QAbstractTextureImagePrivate()
    self._noteCreation(
        QAbstractTextureImagePrivate, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender28QAbstractTextureImagePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QAbstractTextureImage]:
    """
    Calls Qt's 'QAbstractTextureImage
    *Qt3DRender::QAbstractTextureImagePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstracttextureimageprivate.html

    Returns
    -------

    Optional[Qt3DRender.QAbstractTextureImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractTextureImage
    #      *Qt3DRender::QAbstractTextureImagePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender28QAbstractTextureImagePrivate6q_funcEv',
    )
    return Qt3DRender.QAbstractTextureImage._cuteAt(address)
