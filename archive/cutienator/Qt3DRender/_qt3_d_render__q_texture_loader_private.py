"""
Qt3DRender::QTextureLoaderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qtexture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::QTextureLoaderPrivate to be private: it declares the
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
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextureLoaderPrivate(Qt3DRender.QAbstractTexturePrivate):
  """
  The cute side of Qt's Qt3DRender::QTextureLoaderPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QTextureLoaderPrivate.

  It is built on the cute 'Qt3DRender::QAbstractTexturePrivate', as Qt's
  Qt3DRender::QTextureLoaderPrivate is built on Qt's
  Qt3DRender::QAbstractTexturePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QTextureLoaderPrivate that has a ritual
  and that Python can call so far, 3 names in all: 'q_func', 'setScene',
  'updateGenerator'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's Qt3DRender::QTextureLoaderPrivate that Python can
  read are attributes, 2 in all: 'm_source', 'm_mirrored'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTextureLoader *Qt3DRender::QTextureLoaderPrivate::q_func()
    const': takes in Python what 'QTextureLoader
    *Qt3DRender::QTextureLoaderPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QTextureLoaderPrivate is created at the first use,
    not by 'Qt3DRender::QTextureLoaderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QTextureLoaderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QTextureLoaderPrivate'

  #  A C++ Qt3DRender::QTextureLoaderPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QTextureLoaderPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QTextureLoaderPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_source = Field()
  m_mirrored = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl Qt3DRender::QTextureLoaderPrivate::m_source'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QTextureLoaderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl Qt3DRender::QTextureLoaderPrivate::m_source
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QTextureLoaderPrivate8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_mirrored.GET
  def _getM_mirrored(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QTextureLoaderPrivate::m_mirrored'.
    """
    #  reads the data member bool
    #      Qt3DRender::QTextureLoaderPrivate::m_mirrored
    return self.uglySide.call(
        'ritual_get_10Qt3DRender21QTextureLoaderPrivate10m_mirrored',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::QTextureLoaderPrivate::m_source'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DRender::QTextureLoaderPrivate::m_source
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QTextureLoaderPrivate8m_source',
        self._valueOf(value),
    )

  @m_mirrored.SET
  def _setM_mirrored(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QTextureLoaderPrivate::m_mirrored'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mirrored', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QTextureLoaderPrivate::m_mirrored
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QTextureLoaderPrivate10m_mirrored', value,
    )

  @overload(WAIT['Qt3DCore.QScene'])
  @overload(NoneType)
  def setScene(self, scene: Optional[Qt3DCore.QScene]) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QTextureLoaderPrivate::setScene(Qt3DCore::QScene *scene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureloaderprivate.html#setScene

    Parameters
    ----------

    scene : Optional[Qt3DCore.QScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QTextureLoaderPrivate::setScene(Qt3DCore::QScene
    #      *scene)
    ritual = (
        'ritual_ZN10Qt3DRender21QTextureLoaderPrivate8setSceneEPN8Qt3DCore6'
        'QSceneE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender21QTextureLoaderPrivate8setSceneEPN8Qt3'
          'DCore6QSceneE')
    self.uglySide.call(ritual, self._addressOf(scene))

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
    'Qt3DRender::QTextureLoaderPrivate::QTextureLoaderPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureloaderprivate.html
    """
    #  Qt3DRender::QTextureLoaderPrivate::QTextureLoaderPrivate()
    self._noteCreation(QTextureLoaderPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21QTextureLoaderPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QTextureLoader]:
    """
    Calls Qt's 'QTextureLoader *Qt3DRender::QTextureLoaderPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureloaderprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QTextureLoader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextureLoader *Qt3DRender::QTextureLoaderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender21QTextureLoaderPrivate6q_funcEv',
    )
    return Qt3DRender.QTextureLoader._cuteAt(address)

  def updateGenerator(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::QTextureLoaderPrivate::updateGenerator()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureloaderprivate.html
    """
    #  void Qt3DRender::QTextureLoaderPrivate::updateGenerator()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender21QTextureLoaderPrivate15updateGeneratorEv',
    )
