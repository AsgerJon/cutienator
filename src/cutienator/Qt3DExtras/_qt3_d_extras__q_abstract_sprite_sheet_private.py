"""
Qt3DExtras::QAbstractSpriteSheetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qabstractspritesheet_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QAbstractSpriteSheetPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from ..Qt3DRender import Qt3DRender
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractSpriteSheetPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DExtras::QAbstractSpriteSheetPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QAbstractSpriteSheetPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DExtras::QAbstractSpriteSheetPrivate is built on Qt's
  Qt3DCore::QNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QAbstractSpriteSheetPrivate that has a
  ritual and that Python can call so far, 7 names in all: 'init',
  'updateTexture', 'updateIndex', 'maxIndex', 'updateSizes',
  'updateTransform', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's
  Qt3DExtras::QAbstractSpriteSheetPrivate that Python can read are
  attributes, 3 in all: 'm_texture', 'm_textureSize', 'm_currentIndex'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractSpriteSheet
    *Qt3DExtras::QAbstractSpriteSheetPrivate::q_func() const': takes in
    Python what 'QAbstractSpriteSheet
    *Qt3DExtras::QAbstractSpriteSheetPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QAbstractSpriteSheetPrivate is created at the first
    use, not by 'Qt3DExtras::QAbstractSpriteSheetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QAbstractSpriteSheetPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QAbstractSpriteSheetPrivate'

  #  A C++ Qt3DExtras::QAbstractSpriteSheetPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QAbstractSpriteSheetPrivate'

  #  The functions Qt calls itself that
  #  Qt3DExtras::QAbstractSpriteSheetPrivate is the first to declare. A class
  #  of a program built on it can write one anew, and Qt then calls that. For
  #  each name: the key C++ knows the function by, what it gives, and what it
  #  takes.
  __virtual_functions__ = {
      'init': (
          ('_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate4initEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'maxIndex': (
          ('_ZNK10Qt3DExtras27QAbstractSpriteSheetPrivate8maxIndexEv',
           ('int', 'number', ''),
           ()),
      ),
      'updateSizes': (
          ('_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate11updateSizesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateTransform': (
          ('_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate15updateTransformEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QAbstractSpriteSheetPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_texture = Field()
  m_textureSize = Field()
  m_currentIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QAbstractSpriteSheetPrivate::m_texture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QAbstractSpriteSheetPrivate::m_texture
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras27QAbstractSpriteSheetPrivate9m_texture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_textureSize.GET
  def _getM_textureSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    Qt3DExtras::QAbstractSpriteSheetPrivate::m_textureSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DExtras::QAbstractSpriteSheetPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize
    #      Qt3DExtras::QAbstractSpriteSheetPrivate::m_textureSize
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras27QAbstractSpriteSheetPrivate13m_textureSiz'
        'e',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_currentIndex.GET
  def _getM_currentIndex(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DExtras::QAbstractSpriteSheetPrivate::m_currentIndex'.
    """
    #  reads the data member int
    #      Qt3DExtras::QAbstractSpriteSheetPrivate::m_currentIndex
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras27QAbstractSpriteSheetPrivate14m_currentInd'
        'ex',
    )

  @abstract
  def maxIndex(self) -> int:
    """
    Qt's 'int Qt3DExtras::QAbstractSpriteSheetPrivate::maxIndex() const', an
    abstract method: a class built on QAbstractSpriteSheetPrivate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheetprivate.html
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DExtras::QAbstractSpriteSheetPrivate::m_texture'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_texture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DExtras::QAbstractSpriteSheetPrivate::m_texture
    self.uglySide.call(
        'ritual_set_10Qt3DExtras27QAbstractSpriteSheetPrivate9m_texture',
        self._addressOf(value),
    )

  @m_textureSize.SET
  def _setM_textureSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    Qt3DExtras::QAbstractSpriteSheetPrivate::m_textureSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_textureSize', value, QSize)
    #  writes the data member QSize
    #      Qt3DExtras::QAbstractSpriteSheetPrivate::m_textureSize
    self.uglySide.call(
        'ritual_set_10Qt3DExtras27QAbstractSpriteSheetPrivate13m_textureSiz'
        'e',
        self._valueOf(value),
    )

  @m_currentIndex.SET
  def _setM_currentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DExtras::QAbstractSpriteSheetPrivate::m_currentIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentIndex', value, int)
    #  writes the data member int
    #      Qt3DExtras::QAbstractSpriteSheetPrivate::m_currentIndex
    self.uglySide.call(
        'ritual_set_10Qt3DExtras27QAbstractSpriteSheetPrivate14m_currentInd'
        'ex',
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
    'Qt3DExtras::QAbstractSpriteSheetPrivate::QAbstractSpriteSheetPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheetprivate.html
    """
    #  Qt3DExtras::QAbstractSpriteSheetPrivate::QAbstractSpriteSheetPrivate()
    self._noteCreation(QAbstractSpriteSheetPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivateC1Ev',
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

  def init(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QAbstractSpriteSheetPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheetprivate.html#init
    """
    #  void Qt3DExtras::QAbstractSpriteSheetPrivate::init()
    ritual = 'ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate4initEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate4initEv')
    self.uglySide.call(ritual)

  @overload(WAIT['Qt3DRender.QAbstractTexture'])
  @overload(NoneType)
  def updateTexture(
      self,
      texture: Optional[Qt3DRender.QAbstractTexture],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractSpriteSheetPrivate::updateTexture(Qt3DRender::
    QAbstractTexture *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheetprivate.html

    Parameters
    ----------

    texture : Optional[Qt3DRender.QAbstractTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::QAbstractSpriteSheetPrivate::updateTexture(
    #      Qt3DRender::QAbstractTexture *texture)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate13updateTextureE'
        'PN10Qt3DRender16QAbstractTextureE',
        self._addressOf(texture),
    )

  @overload(int)
  def updateIndex(self, newIndex: int) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QAbstractSpriteSheetPrivate::updateIndex(int
    newIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheetprivate.html

    Parameters
    ----------

    newIndex : int
      Passed on as it is.
    """
    #  void Qt3DExtras::QAbstractSpriteSheetPrivate::updateIndex(int
    #      newIndex)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate11updateIndexEi',
        newIndex,
    )

  @abstract
  def updateSizes(self) -> None:
    """
    Qt's 'void Qt3DExtras::QAbstractSpriteSheetPrivate::updateSizes()', an
    abstract method: a class built on QAbstractSpriteSheetPrivate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheetprivate.html
    """

  @abstract
  def updateTransform(self) -> None:
    """
    Qt's 'void Qt3DExtras::QAbstractSpriteSheetPrivate::updateTransform()',
    an abstract method: a class built on QAbstractSpriteSheetPrivate writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheetprivate.html
    """

  def q_func(self) -> Optional[Qt3DExtras.QAbstractSpriteSheet]:
    """
    Calls Qt's 'QAbstractSpriteSheet
    *Qt3DExtras::QAbstractSpriteSheetPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheetprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QAbstractSpriteSheet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractSpriteSheet
    #      *Qt3DExtras::QAbstractSpriteSheetPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate6q_funcEv',
    )
    return Qt3DExtras.QAbstractSpriteSheet._cuteAt(address)
