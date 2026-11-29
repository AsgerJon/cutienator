"""
Qt3DRender::Quick::QScene2DPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/qscene2d_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Quick::QScene2DPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList, QMetaObject
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScene2DPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::Quick::QScene2DPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::Quick::QScene2DPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::Quick::QScene2DPrivate is built on Qt's Qt3DCore::QNodePrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Quick::QScene2DPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's Qt3DRender::Quick::QScene2DPrivate that
  Python can read are attributes, 4 in all: 'm_renderManager',
  'm_textureDestroyedConnection', 'm_output', 'm_entities'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QScene2D *Qt3DRender::Quick::QScene2DPrivate::q_func()
    const': takes in Python what 'QScene2D
    *Qt3DRender::Quick::QScene2DPrivate::q_func()' takes.
  - Qt's 'Qt3DRender::Quick::QScene2DPrivate::~QScene2DPrivate()': the
    destructor: Python never removes a C++
    Qt3DRender::Quick::QScene2DPrivate.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 leans on 'Qt3DRender.

  What to expect
  --------------

  - The C++ Qt3DRender::Quick::QScene2DPrivate is created at the first use,
    not by 'Qt3DRender::Quick::QScene2DPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Quick::QScene2DPrivate.
  - Each name of Qt's Qt3DRender::Quick::QScene2DPrivate that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Quick::QScene2DPrivate'

  #  A C++ Qt3DRender::Quick::QScene2DPrivate Python makes is of a C++ class
  #  of ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Quick_QScene2DPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Quick::QScene2DPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_renderManager = Field()
  m_textureDestroyedConnection = Field()
  m_output = Field()
  m_entities = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderManager.GET
  def _getM_renderManager(self) -> Optional[Qt3DRender.Quick.Scene2DManager]:
    """
    Reads Qt's data member 'Qt3DRender::Quick::Scene2DManager *
    Qt3DRender::Quick::QScene2DPrivate::m_renderManager'.
    """
    #  reads the data member Scene2DManager *
    #      Qt3DRender::Quick::QScene2DPrivate::m_renderManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick15QScene2DPrivate15m_renderManager',
    )
    return Qt3DRender.Quick.Scene2DManager._cuteAt(address)

  @m_textureDestroyedConnection.GET
  def _getM_textureDestroyedConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    Qt3DRender::Quick::QScene2DPrivate::m_textureDestroyedConnection' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Quick::QScene2DPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      Qt3DRender::Quick::QScene2DPrivate::m_textureDestroyedConnection
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick15QScene2DPrivate28m_textureDestroyed'
        'Connection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_output.GET
  def _getM_output(self) -> Optional[Qt3DRender.QRenderTargetOutput]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTargetOutput *
    Qt3DRender::Quick::QScene2DPrivate::m_output'.
    """
    #  reads the data member Qt3DRender::QRenderTargetOutput *
    #      Qt3DRender::Quick::QScene2DPrivate::m_output
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick15QScene2DPrivate8m_output',
    )
    return Qt3DRender.QRenderTargetOutput._cuteAt(address)

  @m_entities.GET
  def _getM_entities(self) -> QList[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QEntity *>
    Qt3DRender::Quick::QScene2DPrivate::m_entities' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Quick::QScene2DPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<Qt3DCore::QEntity *>
    #      Qt3DRender::Quick::QScene2DPrivate::m_entities
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick15QScene2DPrivate10m_entities',
    )
    return QList[Qt3DCore.QEntity]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderManager.SET
  def _setM_renderManager(
      self,
      value: Qt3DRender.Quick.Scene2DManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Quick::Scene2DManager *
    Qt3DRender::Quick::QScene2DPrivate::m_renderManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Quick.Scene2DManager, NoneType)):
      raise TypeException(
          'm_renderManager', value, Qt3DRender.Quick.Scene2DManager, NoneType)
    #  writes the data member Scene2DManager *
    #      Qt3DRender::Quick::QScene2DPrivate::m_renderManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick15QScene2DPrivate15m_renderManager',
        self._addressOf(value),
    )

  @m_textureDestroyedConnection.SET
  def _setM_textureDestroyedConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    Qt3DRender::Quick::QScene2DPrivate::m_textureDestroyedConnection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_textureDestroyedConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      Qt3DRender::Quick::QScene2DPrivate::m_textureDestroyedConnection
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick15QScene2DPrivate28m_textureDestroyed'
        'Connection',
        self._valueOf(value),
    )

  @m_output.SET
  def _setM_output(self, value: Qt3DRender.QRenderTargetOutput) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTargetOutput *
    Qt3DRender::Quick::QScene2DPrivate::m_output'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderTargetOutput, NoneType)):
      raise TypeException(
          'm_output', value, Qt3DRender.QRenderTargetOutput, NoneType)
    #  writes the data member Qt3DRender::QRenderTargetOutput *
    #      Qt3DRender::Quick::QScene2DPrivate::m_output
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick15QScene2DPrivate8m_output',
        self._addressOf(value),
    )

  @m_entities.SET
  def _setM_entities(self, value: QList[Qt3DCore.QEntity]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QEntity *>
    Qt3DRender::Quick::QScene2DPrivate::m_entities'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QEntity](value)
    if not isinstance(value, QList[Qt3DCore.QEntity]):
      raise TypeException('m_entities', value, QList[Qt3DCore.QEntity])
    #  writes the data member QList<Qt3DCore::QEntity *>
    #      Qt3DRender::Quick::QScene2DPrivate::m_entities
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick15QScene2DPrivate10m_entities',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Quick::QScene2DPrivate::QScene2DPrivate()': leans on
    'Qt3DRender::Quick::Scene2DManager::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'Qt3DRender.Quick.QScene2DPrivate.__init__' has no cute function "
        "yet. Qt's 'Qt3DRender::Quick::QScene2DPrivate::QScene2DPrivate()': "
        "leans on 'Qt3DRender::Quick::Scene2DManager::staticMetaObject', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def q_func(self) -> Optional[Qt3DRender.Quick.QScene2D]:
    """
    Calls Qt's 'QScene2D *Qt3DRender::Quick::QScene2DPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-qscene2dprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.Quick.QScene2D]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScene2D *Qt3DRender::Quick::QScene2DPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick15QScene2DPrivate6q_funcEv',
    )
    return Qt3DRender.Quick.QScene2D._cuteAt(address)
