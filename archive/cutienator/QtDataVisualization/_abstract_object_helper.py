"""
AbstractObjectHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/abstractobjecthelper_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means AbstractObjectHelper to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtGui import QOpenGLFunctions


class AbstractObjectHelper(QOpenGLFunctions):
  """
  The cute side of Qt's AbstractObjectHelper: a plain Python object standing
  in front of one C++ AbstractObjectHelper.

  It is built on the cute 'QOpenGLFunctions', as Qt's AbstractObjectHelper is
  built on Qt's QOpenGLFunctions, and has everything that class has.

  C++ hands a AbstractObjectHelper around as a copy, so every C++
  AbstractObjectHelper behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's AbstractObjectHelper that has a ritual and that
  Python can call so far, 5 names in all: 'vertexBuf', 'normalBuf', 'uvBuf',
  'elementBuf', 'indexCount'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's AbstractObjectHelper that Python can
  read are attributes, 6 in all: 'm_vertexbuffer', 'm_normalbuffer',
  'm_uvbuffer', 'm_elementbuffer', 'm_indexCount', 'm_meshDataLoaded'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'AbstractObjectHelper::~AbstractObjectHelper()': the destructor:
    Python removes its C++ AbstractObjectHelper by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ AbstractObjectHelper is created at the first use, not by
    'AbstractObjectHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a AbstractObjectHelper back gives a copy the ritual
    made for Python, in a new cute AbstractObjectHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'AbstractObjectHelper'

  #  A C++ AbstractObjectHelper Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_AbstractObjectHelper'

  #  The functions Qt calls itself that AbstractObjectHelper is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'uvBuf': (
          ('_ZN20AbstractObjectHelper5uvBufEv',
           ('unsigned int', 'number', ''),
           ()),
      ),
  }

  #  Qt's '~AbstractObjectHelper()'. Naming it makes this a value class:
  #  Python owns every C++ AbstractObjectHelper behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20AbstractObjectHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's AbstractObjectHelper, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_vertexbuffer = Field()
  m_normalbuffer = Field()
  m_uvbuffer = Field()
  m_elementbuffer = Field()
  m_indexCount = Field()
  m_meshDataLoaded = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexbuffer.GET
  def _getM_vertexbuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint AbstractObjectHelper::m_vertexbuffer'.
    """
    #  reads the data member GLuint AbstractObjectHelper::m_vertexbuffer
    return self.uglySide.call(
        'ritual_get_20AbstractObjectHelper14m_vertexbuffer',
    )

  @m_normalbuffer.GET
  def _getM_normalbuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint AbstractObjectHelper::m_normalbuffer'.
    """
    #  reads the data member GLuint AbstractObjectHelper::m_normalbuffer
    return self.uglySide.call(
        'ritual_get_20AbstractObjectHelper14m_normalbuffer',
    )

  @m_uvbuffer.GET
  def _getM_uvbuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint AbstractObjectHelper::m_uvbuffer'.
    """
    #  reads the data member GLuint AbstractObjectHelper::m_uvbuffer
    return self.uglySide.call(
        'ritual_get_20AbstractObjectHelper10m_uvbuffer',
    )

  @m_elementbuffer.GET
  def _getM_elementbuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint AbstractObjectHelper::m_elementbuffer'.
    """
    #  reads the data member GLuint AbstractObjectHelper::m_elementbuffer
    return self.uglySide.call(
        'ritual_get_20AbstractObjectHelper15m_elementbuffer',
    )

  @m_indexCount.GET
  def _getM_indexCount(self) -> int:
    """
    Reads Qt's data member 'GLuint AbstractObjectHelper::m_indexCount'.
    """
    #  reads the data member GLuint AbstractObjectHelper::m_indexCount
    return self.uglySide.call(
        'ritual_get_20AbstractObjectHelper12m_indexCount',
    )

  @m_meshDataLoaded.GET
  def _getM_meshDataLoaded(self) -> int:
    """
    Reads Qt's data member 'GLboolean
    AbstractObjectHelper::m_meshDataLoaded'.
    """
    #  reads the data member GLboolean AbstractObjectHelper::m_meshDataLoaded
    return self.uglySide.call(
        'ritual_get_20AbstractObjectHelper16m_meshDataLoaded',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexbuffer.SET
  def _setM_vertexbuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint AbstractObjectHelper::m_vertexbuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertexbuffer', value, int)
    #  writes the data member GLuint AbstractObjectHelper::m_vertexbuffer
    self.uglySide.call(
        'ritual_set_20AbstractObjectHelper14m_vertexbuffer', value,
    )

  @m_normalbuffer.SET
  def _setM_normalbuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint AbstractObjectHelper::m_normalbuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_normalbuffer', value, int)
    #  writes the data member GLuint AbstractObjectHelper::m_normalbuffer
    self.uglySide.call(
        'ritual_set_20AbstractObjectHelper14m_normalbuffer', value,
    )

  @m_uvbuffer.SET
  def _setM_uvbuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint AbstractObjectHelper::m_uvbuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_uvbuffer', value, int)
    #  writes the data member GLuint AbstractObjectHelper::m_uvbuffer
    self.uglySide.call(
        'ritual_set_20AbstractObjectHelper10m_uvbuffer', value,
    )

  @m_elementbuffer.SET
  def _setM_elementbuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint AbstractObjectHelper::m_elementbuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_elementbuffer', value, int)
    #  writes the data member GLuint AbstractObjectHelper::m_elementbuffer
    self.uglySide.call(
        'ritual_set_20AbstractObjectHelper15m_elementbuffer', value,
    )

  @m_indexCount.SET
  def _setM_indexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint AbstractObjectHelper::m_indexCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexCount', value, int)
    #  writes the data member GLuint AbstractObjectHelper::m_indexCount
    self.uglySide.call(
        'ritual_set_20AbstractObjectHelper12m_indexCount', value,
    )

  @m_meshDataLoaded.SET
  def _setM_meshDataLoaded(self, value: int) -> None:
    """
    Writes Qt's data member 'GLboolean
    AbstractObjectHelper::m_meshDataLoaded'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_meshDataLoaded', value, int)
    #  writes the data member GLboolean
    #      AbstractObjectHelper::m_meshDataLoaded
    self.uglySide.call(
        'ritual_set_20AbstractObjectHelper16m_meshDataLoaded', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AbstractObjectHelper:
    """
    Gives a new AbstractObjectHelper made by Qt's copy constructor: a C++
    AbstractObjectHelper of its own, which Python owns, holding what this one
    holds.
    """
    return AbstractObjectHelper(self)

  def __deepcopy__(self, memo: dict) -> AbstractObjectHelper:
    """As '__copy__': C++ copies a AbstractObjectHelper whole."""
    return AbstractObjectHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'AbstractObjectHelper::AbstractObjectHelper()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/abstractobjecthelper.html#AbstractObjectHelper
    """
    #  AbstractObjectHelper::AbstractObjectHelper()
    self._noteCreation(AbstractObjectHelper, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN20AbstractObjectHelperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AbstractObjectHelper) -> None:
    """
    Notes what was given, for Qt's
    'AbstractObjectHelper::AbstractObjectHelper(const AbstractObjectHelper
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/abstractobjecthelper.html#AbstractObjectHelper

    Parameters
    ----------

    other : AbstractObjectHelper
      Passed on as a value: Qt reads the C++ AbstractObjectHelper, which
      stays Python's own.
    """
    #  AbstractObjectHelper::AbstractObjectHelper(const AbstractObjectHelper
    #      &other)
    self._noteCreation(AbstractObjectHelper, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN20AbstractObjectHelperC1ERKS_',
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

  def vertexBuf(self) -> int:
    """
    Calls Qt's 'GLuint AbstractObjectHelper::vertexBuf()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstractobjecthelper.html#vertexBuf
    """
    #  GLuint AbstractObjectHelper::vertexBuf()
    return self.uglySide.call('ritual_ZN20AbstractObjectHelper9vertexBufEv')

  def normalBuf(self) -> int:
    """
    Calls Qt's 'GLuint AbstractObjectHelper::normalBuf()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstractobjecthelper.html#normalBuf
    """
    #  GLuint AbstractObjectHelper::normalBuf()
    return self.uglySide.call('ritual_ZN20AbstractObjectHelper9normalBufEv')

  def uvBuf(self) -> int:
    """
    Calls Qt's 'GLuint AbstractObjectHelper::uvBuf()'.

    Qt's own words: https://doc.qt.io/qt-6/abstractobjecthelper.html#uvBuf
    """
    #  GLuint AbstractObjectHelper::uvBuf()
    ritual = 'ritual_ZN20AbstractObjectHelper5uvBufEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20AbstractObjectHelper5uvBufEv'
    return self.uglySide.call(ritual)

  def elementBuf(self) -> int:
    """
    Calls Qt's 'GLuint AbstractObjectHelper::elementBuf()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstractobjecthelper.html#elementBuf
    """
    #  GLuint AbstractObjectHelper::elementBuf()
    return self.uglySide.call(
        'ritual_ZN20AbstractObjectHelper10elementBufEv',
    )

  def indexCount(self) -> int:
    """
    Calls Qt's 'GLuint AbstractObjectHelper::indexCount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstractobjecthelper.html#indexCount
    """
    #  GLuint AbstractObjectHelper::indexCount()
    return self.uglySide.call(
        'ritual_ZN20AbstractObjectHelper10indexCountEv',
    )
