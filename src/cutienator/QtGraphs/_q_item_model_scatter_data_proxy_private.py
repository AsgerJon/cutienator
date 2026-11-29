"""
QItemModelScatterDataProxyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qitemmodelscatterdataproxy_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QItemModelScatterDataProxyPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QScatterDataProxyPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QItemModelScatterDataProxy

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QItemModelScatterDataProxyPrivate(QScatterDataProxyPrivate):
  """
  The cute side of Qt's QItemModelScatterDataProxyPrivate: a plain Python
  object standing in front of one C++ QItemModelScatterDataProxyPrivate.

  It is built on the cute 'QScatterDataProxyPrivate', as Qt's
  QItemModelScatterDataProxyPrivate is built on Qt's
  QScatterDataProxyPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QItemModelScatterDataProxyPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QItemModelScatterDataProxyPrivate that
  Python can read are attributes, 16 in all: 'm_itemModelHandler',
  'm_xPosRole', 'm_yPosRole', 'm_zPosRole', 'm_rotationRole', 'm_scaleRole',
  'm_xPosRolePattern', 'm_yPosRolePattern', 'm_zPosRolePattern',
  'm_rotationRolePattern', 'm_scaleRolePattern', 'm_xPosRoleReplace',
  'm_yPosRoleReplace', 'm_zPosRoleReplace', 'm_rotationRoleReplace',
  'm_scaleRoleReplace'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QItemModelScatterDataProxy
    *QItemModelScatterDataProxyPrivate::q_func() const': takes in Python what
    'QItemModelScatterDataProxy *QItemModelScatterDataProxyPrivate::q_func()'
    takes.
  - Qt's
    'QItemModelScatterDataProxyPrivate::~QItemModelScatterDataProxyPrivate(
    )': the destructor: Python never removes a C++
    QItemModelScatterDataProxyPrivate.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 leans on 'AbstractItemModelHandler; 1
  leans on 'vtable for ScatterItemModelHandler', which Qt's source does not
  mark for use from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QItemModelScatterDataProxyPrivate is created at the first use,
    not by 'QItemModelScatterDataProxyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QItemModelScatterDataProxyPrivate.
  - Each name of Qt's QItemModelScatterDataProxyPrivate that has no cute
    function yet, '__init__', 'connectItemModelHandler', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QItemModelScatterDataProxyPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ QItemModelScatterDataProxyPrivate Python makes is of a C++ class
  #  of ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QItemModelScatterDataProxyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QItemModelScatterDataProxyPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_itemModelHandler = Field()
  m_xPosRole = Field()
  m_yPosRole = Field()
  m_zPosRole = Field()
  m_rotationRole = Field()
  m_scaleRole = Field()
  m_xPosRolePattern = Field()
  m_yPosRolePattern = Field()
  m_zPosRolePattern = Field()
  m_rotationRolePattern = Field()
  m_scaleRolePattern = Field()
  m_xPosRoleReplace = Field()
  m_yPosRoleReplace = Field()
  m_zPosRoleReplace = Field()
  m_rotationRoleReplace = Field()
  m_scaleRoleReplace = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_itemModelHandler.GET
  def _getM_itemModelHandler(self) -> Optional[ScatterItemModelHandler]:
    """
    Reads Qt's data member 'ScatterItemModelHandler *
    QItemModelScatterDataProxyPrivate::m_itemModelHandler'.
    """
    #  reads the data member ScatterItemModelHandler *
    #      QItemModelScatterDataProxyPrivate::m_itemModelHandler
    address = self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate18m_itemModelHandler',
    )
    from . import ScatterItemModelHandler
    return ScatterItemModelHandler._cuteAt(address)

  @m_xPosRole.GET
  def _getM_xPosRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_xPosRole'.
    """
    #  reads the data member QString
    #      QItemModelScatterDataProxyPrivate::m_xPosRole
    return self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate10m_xPosRole',
    )

  @m_yPosRole.GET
  def _getM_yPosRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_yPosRole'.
    """
    #  reads the data member QString
    #      QItemModelScatterDataProxyPrivate::m_yPosRole
    return self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate10m_yPosRole',
    )

  @m_zPosRole.GET
  def _getM_zPosRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_zPosRole'.
    """
    #  reads the data member QString
    #      QItemModelScatterDataProxyPrivate::m_zPosRole
    return self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate10m_zPosRole',
    )

  @m_rotationRole.GET
  def _getM_rotationRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_rotationRole'.
    """
    #  reads the data member QString
    #      QItemModelScatterDataProxyPrivate::m_rotationRole
    return self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate14m_rotationRole',
    )

  @m_scaleRole.GET
  def _getM_scaleRole(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_scaleRole'.
    """
    #  reads the data member QString
    #      QItemModelScatterDataProxyPrivate::m_scaleRole
    return self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate11m_scaleRole',
    )

  @m_xPosRolePattern.GET
  def _getM_xPosRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelScatterDataProxyPrivate::m_xPosRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelScatterDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelScatterDataProxyPrivate::m_xPosRolePattern
    address = self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate17m_xPosRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_yPosRolePattern.GET
  def _getM_yPosRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelScatterDataProxyPrivate::m_yPosRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelScatterDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelScatterDataProxyPrivate::m_yPosRolePattern
    address = self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate17m_yPosRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_zPosRolePattern.GET
  def _getM_zPosRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelScatterDataProxyPrivate::m_zPosRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelScatterDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelScatterDataProxyPrivate::m_zPosRolePattern
    address = self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate17m_zPosRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_rotationRolePattern.GET
  def _getM_rotationRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelScatterDataProxyPrivate::m_rotationRolePattern' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QItemModelScatterDataProxyPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelScatterDataProxyPrivate::m_rotationRolePattern
    address = self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate21m_rotationRolePatt'
        'ern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_scaleRolePattern.GET
  def _getM_scaleRolePattern(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QItemModelScatterDataProxyPrivate::m_scaleRolePattern' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemModelScatterDataProxyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRegularExpression
    #      QItemModelScatterDataProxyPrivate::m_scaleRolePattern
    address = self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate18m_scaleRolePattern',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  @m_xPosRoleReplace.GET
  def _getM_xPosRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_xPosRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelScatterDataProxyPrivate::m_xPosRoleReplace
    return self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate17m_xPosRoleReplace',
    )

  @m_yPosRoleReplace.GET
  def _getM_yPosRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_yPosRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelScatterDataProxyPrivate::m_yPosRoleReplace
    return self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate17m_yPosRoleReplace',
    )

  @m_zPosRoleReplace.GET
  def _getM_zPosRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_zPosRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelScatterDataProxyPrivate::m_zPosRoleReplace
    return self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate17m_zPosRoleReplace',
    )

  @m_rotationRoleReplace.GET
  def _getM_rotationRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_rotationRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelScatterDataProxyPrivate::m_rotationRoleReplace
    return self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate21m_rotationRoleRepl'
        'ace',
    )

  @m_scaleRoleReplace.GET
  def _getM_scaleRoleReplace(self) -> str:
    """
    Reads Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_scaleRoleReplace'.
    """
    #  reads the data member QString
    #      QItemModelScatterDataProxyPrivate::m_scaleRoleReplace
    return self.uglySide.call(
        'ritual_get_33QItemModelScatterDataProxyPrivate18m_scaleRoleReplace',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_itemModelHandler.SET
  def _setM_itemModelHandler(self, value: ScatterItemModelHandler) -> None:
    """
    Writes Qt's data member 'ScatterItemModelHandler *
    QItemModelScatterDataProxyPrivate::m_itemModelHandler'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import ScatterItemModelHandler
    if not isinstance(value, (ScatterItemModelHandler, NoneType)):
      raise TypeException(
          'm_itemModelHandler', value, ScatterItemModelHandler, NoneType)
    #  writes the data member ScatterItemModelHandler *
    #      QItemModelScatterDataProxyPrivate::m_itemModelHandler
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate18m_itemModelHandler',
        self._addressOf(value),
    )

  @m_xPosRole.SET
  def _setM_xPosRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_xPosRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_xPosRole', value, str)
    #  writes the data member QString
    #      QItemModelScatterDataProxyPrivate::m_xPosRole
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate10m_xPosRole', value,
    )

  @m_yPosRole.SET
  def _setM_yPosRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_yPosRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_yPosRole', value, str)
    #  writes the data member QString
    #      QItemModelScatterDataProxyPrivate::m_yPosRole
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate10m_yPosRole', value,
    )

  @m_zPosRole.SET
  def _setM_zPosRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_zPosRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_zPosRole', value, str)
    #  writes the data member QString
    #      QItemModelScatterDataProxyPrivate::m_zPosRole
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate10m_zPosRole', value,
    )

  @m_rotationRole.SET
  def _setM_rotationRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_rotationRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rotationRole', value, str)
    #  writes the data member QString
    #      QItemModelScatterDataProxyPrivate::m_rotationRole
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate14m_rotationRole',
        value,
    )

  @m_scaleRole.SET
  def _setM_scaleRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_scaleRole'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_scaleRole', value, str)
    #  writes the data member QString
    #      QItemModelScatterDataProxyPrivate::m_scaleRole
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate11m_scaleRole', value,
    )

  @m_xPosRolePattern.SET
  def _setM_xPosRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelScatterDataProxyPrivate::m_xPosRolePattern'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_xPosRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelScatterDataProxyPrivate::m_xPosRolePattern
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate17m_xPosRolePattern',
        self._valueOf(value),
    )

  @m_yPosRolePattern.SET
  def _setM_yPosRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelScatterDataProxyPrivate::m_yPosRolePattern'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_yPosRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelScatterDataProxyPrivate::m_yPosRolePattern
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate17m_yPosRolePattern',
        self._valueOf(value),
    )

  @m_zPosRolePattern.SET
  def _setM_zPosRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelScatterDataProxyPrivate::m_zPosRolePattern'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_zPosRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelScatterDataProxyPrivate::m_zPosRolePattern
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate17m_zPosRolePattern',
        self._valueOf(value),
    )

  @m_rotationRolePattern.SET
  def _setM_rotationRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelScatterDataProxyPrivate::m_rotationRolePattern'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_rotationRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelScatterDataProxyPrivate::m_rotationRolePattern
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate21m_rotationRolePatt'
        'ern',
        self._valueOf(value),
    )

  @m_scaleRolePattern.SET
  def _setM_scaleRolePattern(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QItemModelScatterDataProxyPrivate::m_scaleRolePattern'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('m_scaleRolePattern', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QItemModelScatterDataProxyPrivate::m_scaleRolePattern
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate18m_scaleRolePattern',
        self._valueOf(value),
    )

  @m_xPosRoleReplace.SET
  def _setM_xPosRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_xPosRoleReplace'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_xPosRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelScatterDataProxyPrivate::m_xPosRoleReplace
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate17m_xPosRoleReplace',
        value,
    )

  @m_yPosRoleReplace.SET
  def _setM_yPosRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_yPosRoleReplace'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_yPosRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelScatterDataProxyPrivate::m_yPosRoleReplace
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate17m_yPosRoleReplace',
        value,
    )

  @m_zPosRoleReplace.SET
  def _setM_zPosRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_zPosRoleReplace'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_zPosRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelScatterDataProxyPrivate::m_zPosRoleReplace
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate17m_zPosRoleReplace',
        value,
    )

  @m_rotationRoleReplace.SET
  def _setM_rotationRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_rotationRoleReplace'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rotationRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelScatterDataProxyPrivate::m_rotationRoleReplace
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate21m_rotationRoleRepl'
        'ace',
        value,
    )

  @m_scaleRoleReplace.SET
  def _setM_scaleRoleReplace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QItemModelScatterDataProxyPrivate::m_scaleRoleReplace'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_scaleRoleReplace', value, str)
    #  writes the data member QString
    #      QItemModelScatterDataProxyPrivate::m_scaleRoleReplace
    self.uglySide.call(
        'ritual_set_33QItemModelScatterDataProxyPrivate18m_scaleRoleReplace',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QItemModelScatterDataProxyPrivate::QItemModelScatterDataProxyPrivate(
    QItemModelScatterDataProxy *q)': leans on 'vtable for
    ScatterItemModelHandler', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QItemModelScatterDataProxyPrivate.__init__' has no cute function "
        "yet. Qt's "
        "'QItemModelScatterDataProxyPrivate::QItemModelScatterDataProxyPriva"
        "te(QItemModelScatterDataProxy *q)': leans on 'vtable for "
        "ScatterItemModelHandler', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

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

  def q_func(self) -> Optional[QItemModelScatterDataProxy]:
    """
    Calls Qt's 'QItemModelScatterDataProxy
    *QItemModelScatterDataProxyPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemmodelscatterdataproxyprivate.html#q_func

    Returns
    -------

    Optional[QItemModelScatterDataProxy]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QItemModelScatterDataProxy
    #      *QItemModelScatterDataProxyPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN33QItemModelScatterDataProxyPrivate6q_funcEv',
    )
    from . import QItemModelScatterDataProxy
    return QItemModelScatterDataProxy._cuteAt(address)

  @staticmethod
  def connectItemModelHandler(*__, **_) -> Never:
    """
    Qt's 'void QItemModelScatterDataProxyPrivate::connectItemModelHandler()':
    leans on 'AbstractItemModelHandler::itemModelChanged(QAbstractItemModel
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QItemModelScatterDataProxyPrivate.connectItemModelHandler' has no "
        "cute function yet. Qt's 'void "
        "QItemModelScatterDataProxyPrivate::connectItemModelHandler()': "
        "leans on "
        "'AbstractItemModelHandler::itemModelChanged(QAbstractItemModel "
        "const*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
