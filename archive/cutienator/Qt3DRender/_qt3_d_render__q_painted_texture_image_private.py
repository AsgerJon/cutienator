"""
Qt3DRender::QPaintedTextureImagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qpaintedtextureimage_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QPaintedTextureImagePrivate to be private: it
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QPaintedTextureImagePrivate(Qt3DRender.QAbstractTextureImagePrivate):
  """
  The cute side of Qt's Qt3DRender::QPaintedTextureImagePrivate: a plain
  Python object standing in front of one C++
  Qt3DRender::QPaintedTextureImagePrivate.

  It is built on the cute 'Qt3DRender::QAbstractTextureImagePrivate', as Qt's
  Qt3DRender::QPaintedTextureImagePrivate is built on Qt's
  Qt3DRender::QAbstractTextureImagePrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QPaintedTextureImagePrivate that has a
  ritual and that Python can call so far, 2 names in all: 'q_func',
  'repaint'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DRender::QPaintedTextureImagePrivate that Python can
  read are attributes, 4 in all: 'm_imageSize', 'm_devicePixelRatio',
  'm_currentGenerator', 'm_generation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::QPaintedTextureImagePrivate::~QPaintedTextureImagePrivate(
    )': the destructor: Python never removes a C++
    Qt3DRender::QPaintedTextureImagePrivate.
  - Qt's 'const QPaintedTextureImage
    *Qt3DRender::QPaintedTextureImagePrivate::q_func() const': takes in
    Python what 'QPaintedTextureImage
    *Qt3DRender::QPaintedTextureImagePrivate::q_func()' takes.
  - Qt's 'writes the data member QTextureImageDataGeneratorPtr
    Qt3DRender::QPaintedTextureImagePrivate::m_currentGenerator': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::QPaintedTextureImagePrivate is created at the first
    use, not by 'Qt3DRender::QPaintedTextureImagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QPaintedTextureImagePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QPaintedTextureImagePrivate'

  #  A C++ Qt3DRender::QPaintedTextureImagePrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QPaintedTextureImagePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QPaintedTextureImagePrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_imageSize = Field()
  m_devicePixelRatio = Field()
  m_currentGenerator = Field()
  m_generation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_imageSize.GET
  def _getM_imageSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    Qt3DRender::QPaintedTextureImagePrivate::m_imageSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QPaintedTextureImagePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize
    #      Qt3DRender::QPaintedTextureImagePrivate::m_imageSize
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender27QPaintedTextureImagePrivate11m_imageSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_devicePixelRatio.GET
  def _getM_devicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal
    Qt3DRender::QPaintedTextureImagePrivate::m_devicePixelRatio'.
    """
    #  reads the data member qreal
    #      Qt3DRender::QPaintedTextureImagePrivate::m_devicePixelRatio
    return self.uglySide.call(
        'ritual_get_10Qt3DRender27QPaintedTextureImagePrivate18m_devicePixe'
        'lRatio',
    )

  @m_currentGenerator.GET
  def _getM_currentGenerator(
      self,
  ) -> Optional[Qt3DRender.QTextureImageDataGenerator]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureImageDataGeneratorPtr
    Qt3DRender::QPaintedTextureImagePrivate::m_currentGenerator'.
    """
    #  reads the data member QTextureImageDataGeneratorPtr
    #      Qt3DRender::QPaintedTextureImagePrivate::m_currentGenerator
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender27QPaintedTextureImagePrivate18m_currentGen'
        'erator',
    )
    return Qt3DRender.QTextureImageDataGenerator._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QPaintedTextureImagePrivate__qsp_Qt3DRender_QTextu'
            'reImageDataGenerator'))

  @m_generation.GET
  def _getM_generation(self) -> int:
    """
    Reads Qt's data member 'quint64
    Qt3DRender::QPaintedTextureImagePrivate::m_generation'.
    """
    #  reads the data member quint64
    #      Qt3DRender::QPaintedTextureImagePrivate::m_generation
    return self.uglySide.call(
        'ritual_get_10Qt3DRender27QPaintedTextureImagePrivate12m_generation',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_imageSize.SET
  def _setM_imageSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    Qt3DRender::QPaintedTextureImagePrivate::m_imageSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_imageSize', value, QSize)
    #  writes the data member QSize
    #      Qt3DRender::QPaintedTextureImagePrivate::m_imageSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender27QPaintedTextureImagePrivate11m_imageSize',
        self._valueOf(value),
    )

  @m_devicePixelRatio.SET
  def _setM_devicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    Qt3DRender::QPaintedTextureImagePrivate::m_devicePixelRatio'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_devicePixelRatio', value, int, float)
    #  writes the data member qreal
    #      Qt3DRender::QPaintedTextureImagePrivate::m_devicePixelRatio
    self.uglySide.call(
        'ritual_set_10Qt3DRender27QPaintedTextureImagePrivate18m_devicePixe'
        'lRatio',
        value,
    )

  @m_generation.SET
  def _setM_generation(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64
    Qt3DRender::QPaintedTextureImagePrivate::m_generation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_generation', value, int)
    #  writes the data member quint64
    #      Qt3DRender::QPaintedTextureImagePrivate::m_generation
    self.uglySide.call(
        'ritual_set_10Qt3DRender27QPaintedTextureImagePrivate12m_generation',
        value,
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
    'Qt3DRender::QPaintedTextureImagePrivate::QPaintedTextureImagePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpaintedtextureimageprivate.html
    """
    #  Qt3DRender::QPaintedTextureImagePrivate::QPaintedTextureImagePrivate()
    self._noteCreation(QPaintedTextureImagePrivate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender27QPaintedTextureImagePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QPaintedTextureImage]:
    """
    Calls Qt's 'QPaintedTextureImage
    *Qt3DRender::QPaintedTextureImagePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpaintedtextureimageprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QPaintedTextureImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPaintedTextureImage
    #      *Qt3DRender::QPaintedTextureImagePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender27QPaintedTextureImagePrivate6q_funcEv',
    )
    return Qt3DRender.QPaintedTextureImage._cuteAt(address)

  def repaint(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::QPaintedTextureImagePrivate::repaint()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpaintedtextureimageprivate.html
    """
    #  void Qt3DRender::QPaintedTextureImagePrivate::repaint()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender27QPaintedTextureImagePrivate7repaintEv',
    )
