"""
Qt3DExtras::QTextureAtlasPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QTextureAtlasPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtOpenGL import QOpenGLTexture
from ..Qt3DRender import Qt3DRender
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QTextureAtlasPrivate(Qt3DRender.QAbstractTexturePrivate):
  """
  The cute side of Qt's Qt3DExtras::QTextureAtlasPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QTextureAtlasPrivate.

  It is built on the cute 'Qt3DRender::QAbstractTexturePrivate', as Qt's
  Qt3DExtras::QTextureAtlasPrivate is built on Qt's
  Qt3DRender::QAbstractTexturePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QTextureAtlasPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QTextureAtlasPrivate that Python can read are attributes, 4 in
  all: 'm_currId', 'm_currGen', 'm_data', 'm_pixelFormat'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DExtras::QTextureAtlasPrivate::~QTextureAtlasPrivate()': the
    destructor: Python never removes a C++ Qt3DExtras::QTextureAtlasPrivate.
  - Qt's 'const QTextureAtlas *Qt3DExtras::QTextureAtlasPrivate::q_func()
    const': takes in Python what 'QTextureAtlas
    *Qt3DExtras::QTextureAtlasPrivate::q_func()' takes.
  - Qt's 'writes the data member QTextureAtlasDataPtr
    Qt3DExtras::QTextureAtlasPrivate::m_data': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DExtras::QTextureAtlasPrivate is created at the first use, not
    by 'Qt3DExtras::QTextureAtlasPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QTextureAtlasPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QTextureAtlasPrivate'

  #  A C++ Qt3DExtras::QTextureAtlasPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QTextureAtlasPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QTextureAtlasPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_currId = Field()
  m_currGen = Field()
  m_data = Field()
  m_pixelFormat = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currId.GET
  def _getM_currId(self) -> int:
    """
    Reads Qt's data member 'Qt3DExtras::QTextureAtlas::TextureId
    Qt3DExtras::QTextureAtlasPrivate::m_currId'.
    """
    #  reads the data member QTextureAtlas::TextureId
    #      Qt3DExtras::QTextureAtlasPrivate::m_currId
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QTextureAtlasPrivate8m_currId',
    )

  @m_currGen.GET
  def _getM_currGen(self) -> int:
    """
    Reads Qt's data member 'int Qt3DExtras::QTextureAtlasPrivate::m_currGen'.
    """
    #  reads the data member int Qt3DExtras::QTextureAtlasPrivate::m_currGen
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QTextureAtlasPrivate9m_currGen',
    )

  @m_data.GET
  def _getM_data(self) -> Optional[Qt3DExtras.QTextureAtlasData]:
    """
    Reads Qt's data member 'Qt3DExtras::QTextureAtlasDataPtr
    Qt3DExtras::QTextureAtlasPrivate::m_data'.
    """
    #  reads the data member QTextureAtlasDataPtr
    #      Qt3DExtras::QTextureAtlasPrivate::m_data
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QTextureAtlasPrivate6m_data',
    )
    return Qt3DExtras.QTextureAtlasData._cuteShared(
        address,
        'Qt3DExtras',
        'Qt3DExtras_QTextureAtlasPrivate__qsp_Qt3DExtras_QTextureAtlasData')

  @m_pixelFormat.GET
  def _getM_pixelFormat(self) -> QOpenGLTexture.PixelFormat:
    """
    Reads Qt's data member 'QOpenGLTexture::PixelFormat
    Qt3DExtras::QTextureAtlasPrivate::m_pixelFormat'.
    """
    #  reads the data member QOpenGLTexture::PixelFormat
    #      Qt3DExtras::QTextureAtlasPrivate::m_pixelFormat
    return QOpenGLTexture.PixelFormat(self.uglySide.call(
        'ritual_get_10Qt3DExtras20QTextureAtlasPrivate13m_pixelFormat',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currId.SET
  def _setM_currId(self, value: int) -> None:
    """
    Writes Qt's data member 'Qt3DExtras::QTextureAtlas::TextureId
    Qt3DExtras::QTextureAtlasPrivate::m_currId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currId', value, int)
    #  writes the data member QTextureAtlas::TextureId
    #      Qt3DExtras::QTextureAtlasPrivate::m_currId
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QTextureAtlasPrivate8m_currId', value,
    )

  @m_currGen.SET
  def _setM_currGen(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DExtras::QTextureAtlasPrivate::m_currGen'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currGen', value, int)
    #  writes the data member int Qt3DExtras::QTextureAtlasPrivate::m_currGen
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QTextureAtlasPrivate9m_currGen', value,
    )

  @m_pixelFormat.SET
  def _setM_pixelFormat(self, value: QOpenGLTexture.PixelFormat) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::PixelFormat
    Qt3DExtras::QTextureAtlasPrivate::m_pixelFormat'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.PixelFormat):
      raise TypeException('m_pixelFormat', value, QOpenGLTexture.PixelFormat)
    #  writes the data member QOpenGLTexture::PixelFormat
    #      Qt3DExtras::QTextureAtlasPrivate::m_pixelFormat
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QTextureAtlasPrivate13m_pixelFormat',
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
    'Qt3DExtras::QTextureAtlasPrivate::QTextureAtlasPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasprivate.html
    """
    #  Qt3DExtras::QTextureAtlasPrivate::QTextureAtlasPrivate()
    self._noteCreation(QTextureAtlasPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras20QTextureAtlasPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DExtras.QTextureAtlas]:
    """
    Calls Qt's 'QTextureAtlas *Qt3DExtras::QTextureAtlasPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QTextureAtlas]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextureAtlas *Qt3DExtras::QTextureAtlasPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QTextureAtlasPrivate6q_funcEv',
    )
    return Qt3DExtras.QTextureAtlas._cuteAt(address)
