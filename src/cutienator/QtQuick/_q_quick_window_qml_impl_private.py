"""
QQuickWindowQmlImplPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickwindowmodule_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickWindowQmlImplPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMetaObject
from ..QtGui import QWindow
from . import QQuickWindowPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickWindowQmlImplPrivate(QQuickWindowPrivate):
  """
  The cute side of Qt's QQuickWindowQmlImplPrivate: a plain Python object
  standing in front of one C++ QQuickWindowQmlImplPrivate.

  It is built on the cute 'QQuickWindowPrivate', as Qt's
  QQuickWindowQmlImplPrivate is built on Qt's QQuickWindowPrivate, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QQuickWindowQmlImplPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickWindowQmlImplPrivate that Python can read are attributes, 11 in all:
  'componentComplete', 'visible', 'visibleExplicitlySet', 'visibility',
  'visibilityExplicitlySet', 'rootItemMarker',
  'itemParentWindowChangeListener', 'visualParent', 'windowContainer', 'z',
  'screenInfo'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QQuickWindow::Visibility
    QQuickWindowQmlImplPrivate::visibility': names the enum
    'QQuickWindow::Visibility', whose class cannot be named here.
  - Qt's 'writes the data member QPointer<QQuickWindowContainer>
    QQuickWindowQmlImplPrivate::windowContainer': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickWindowQmlImplPrivate is created at the first use, not by
    'QQuickWindowQmlImplPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickWindowQmlImplPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWindowQmlImplPrivate'

  #  A C++ QQuickWindowQmlImplPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickWindowQmlImplPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickWindowQmlImplPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  componentComplete = Field()
  visible = Field()
  visibleExplicitlySet = Field()
  visibility = Field()
  visibilityExplicitlySet = Field()
  rootItemMarker = Field()
  itemParentWindowChangeListener = Field()
  visualParent = Field()
  windowContainer = Field()
  z = Field()
  screenInfo = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @componentComplete.GET
  def _getComponentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickWindowQmlImplPrivate::componentComplete'.
    """
    #  reads the data member bool
    #      QQuickWindowQmlImplPrivate::componentComplete
    return self.uglySide.call(
        'ritual_get_26QQuickWindowQmlImplPrivate17componentComplete',
    )

  @visible.GET
  def _getVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWindowQmlImplPrivate::visible'.
    """
    #  reads the data member bool QQuickWindowQmlImplPrivate::visible
    return self.uglySide.call(
        'ritual_get_26QQuickWindowQmlImplPrivate7visible',
    )

  @visibleExplicitlySet.GET
  def _getVisibleExplicitlySet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickWindowQmlImplPrivate::visibleExplicitlySet'.
    """
    #  reads the data member bool
    #      QQuickWindowQmlImplPrivate::visibleExplicitlySet
    return self.uglySide.call(
        'ritual_get_26QQuickWindowQmlImplPrivate20visibleExplicitlySet',
    )

  @visibility.GET
  def _getVisibility(self) -> QWindow.Visibility:
    """
    Reads Qt's data member 'QQuickWindow::Visibility
    QQuickWindowQmlImplPrivate::visibility'.
    """
    #  reads the data member QQuickWindow::Visibility
    #      QQuickWindowQmlImplPrivate::visibility
    return QWindow.Visibility(self.uglySide.call(
        'ritual_get_26QQuickWindowQmlImplPrivate10visibility',
    ))

  @visibilityExplicitlySet.GET
  def _getVisibilityExplicitlySet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickWindowQmlImplPrivate::visibilityExplicitlySet'.
    """
    #  reads the data member bool
    #      QQuickWindowQmlImplPrivate::visibilityExplicitlySet
    return self.uglySide.call(
        'ritual_get_26QQuickWindowQmlImplPrivate23visibilityExplicitlySet',
    )

  @rootItemMarker.GET
  def _getRootItemMarker(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QQuickWindowQmlImplPrivate::rootItemMarker' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickWindowQmlImplPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QQuickWindowQmlImplPrivate::rootItemMarker
    address = self.uglySide.call(
        'ritual_get_26QQuickWindowQmlImplPrivate14rootItemMarker',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  @itemParentWindowChangeListener.GET
  def _getItemParentWindowChangeListener(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuickWindowQmlImplPrivate::itemParentWindowChangeListener' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickWindowQmlImplPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuickWindowQmlImplPrivate::itemParentWindowChangeListener
    address = self.uglySide.call(
        'ritual_get_26QQuickWindowQmlImplPrivate30itemParentWindowChangeLis'
        'tener',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @visualParent.GET
  def _getVisualParent(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    QQuickWindowQmlImplPrivate::visualParent'.
    """
    #  reads the data member QObject *
    #      QQuickWindowQmlImplPrivate::visualParent
    address = self.uglySide.call(
        'ritual_get_26QQuickWindowQmlImplPrivate12visualParent',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @windowContainer.GET
  def _getWindowContainer(self) -> Optional[QQuickWindowContainer]:
    """
    Reads Qt's data member 'QPointer<QQuickWindowContainer>
    QQuickWindowQmlImplPrivate::windowContainer'.
    """
    #  reads the data member QPointer<QQuickWindowContainer>
    #      QQuickWindowQmlImplPrivate::windowContainer
    address = self.uglySide.call(
        'ritual_get_26QQuickWindowQmlImplPrivate15windowContainer',
    )
    from . import QQuickWindowContainer
    return QQuickWindowContainer._cuteAt(address)

  @z.GET
  def _getZ(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickWindowQmlImplPrivate::z'.
    """
    #  reads the data member qreal QQuickWindowQmlImplPrivate::z
    return self.uglySide.call('ritual_get_26QQuickWindowQmlImplPrivate1z')

  @screenInfo.GET
  def _getScreenInfo(self) -> Optional[QQuickScreenInfo]:
    """
    Reads Qt's data member 'QQuickScreenInfo *
    QQuickWindowQmlImplPrivate::screenInfo'.
    """
    #  reads the data member QQuickScreenInfo *
    #      QQuickWindowQmlImplPrivate::screenInfo
    address = self.uglySide.call(
        'ritual_get_26QQuickWindowQmlImplPrivate10screenInfo',
    )
    from . import QQuickScreenInfo
    return QQuickScreenInfo._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @componentComplete.SET
  def _setComponentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickWindowQmlImplPrivate::componentComplete'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('componentComplete', value, bool)
    #  writes the data member bool
    #      QQuickWindowQmlImplPrivate::componentComplete
    self.uglySide.call(
        'ritual_set_26QQuickWindowQmlImplPrivate17componentComplete', value,
    )

  @visible.SET
  def _setVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWindowQmlImplPrivate::visible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('visible', value, bool)
    #  writes the data member bool QQuickWindowQmlImplPrivate::visible
    self.uglySide.call(
        'ritual_set_26QQuickWindowQmlImplPrivate7visible', value,
    )

  @visibleExplicitlySet.SET
  def _setVisibleExplicitlySet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickWindowQmlImplPrivate::visibleExplicitlySet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('visibleExplicitlySet', value, bool)
    #  writes the data member bool
    #      QQuickWindowQmlImplPrivate::visibleExplicitlySet
    self.uglySide.call(
        'ritual_set_26QQuickWindowQmlImplPrivate20visibleExplicitlySet',
        value,
    )

  @visibilityExplicitlySet.SET
  def _setVisibilityExplicitlySet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickWindowQmlImplPrivate::visibilityExplicitlySet'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('visibilityExplicitlySet', value, bool)
    #  writes the data member bool
    #      QQuickWindowQmlImplPrivate::visibilityExplicitlySet
    self.uglySide.call(
        'ritual_set_26QQuickWindowQmlImplPrivate23visibilityExplicitlySet',
        value,
    )

  @rootItemMarker.SET
  def _setRootItemMarker(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QQuickWindowQmlImplPrivate::rootItemMarker'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('rootItemMarker', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QQuickWindowQmlImplPrivate::rootItemMarker
    self.uglySide.call(
        'ritual_set_26QQuickWindowQmlImplPrivate14rootItemMarker',
        self._valueOf(value),
    )

  @itemParentWindowChangeListener.SET
  def _setItemParentWindowChangeListener(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuickWindowQmlImplPrivate::itemParentWindowChangeListener'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'itemParentWindowChangeListener', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuickWindowQmlImplPrivate::itemParentWindowChangeListener
    self.uglySide.call(
        'ritual_set_26QQuickWindowQmlImplPrivate30itemParentWindowChangeLis'
        'tener',
        self._valueOf(value),
    )

  @visualParent.SET
  def _setVisualParent(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    QQuickWindowQmlImplPrivate::visualParent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('visualParent', value, QObject, NoneType)
    #  writes the data member QObject *
    #      QQuickWindowQmlImplPrivate::visualParent
    self.uglySide.call(
        'ritual_set_26QQuickWindowQmlImplPrivate12visualParent',
        self._addressOf(value, 'QObject'),
    )

  @z.SET
  def _setZ(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickWindowQmlImplPrivate::z'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('z', value, int, float)
    #  writes the data member qreal QQuickWindowQmlImplPrivate::z
    self.uglySide.call('ritual_set_26QQuickWindowQmlImplPrivate1z', value)

  @screenInfo.SET
  def _setScreenInfo(self, value: QQuickScreenInfo) -> None:
    """
    Writes Qt's data member 'QQuickScreenInfo *
    QQuickWindowQmlImplPrivate::screenInfo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickScreenInfo
    if not isinstance(value, (QQuickScreenInfo, NoneType)):
      raise TypeException('screenInfo', value, QQuickScreenInfo, NoneType)
    #  writes the data member QQuickScreenInfo *
    #      QQuickWindowQmlImplPrivate::screenInfo
    self.uglySide.call(
        'ritual_set_26QQuickWindowQmlImplPrivate10screenInfo',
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
    'QQuickWindowQmlImplPrivate::QQuickWindowQmlImplPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowqmlimplprivate.html
    """
    #  QQuickWindowQmlImplPrivate::QQuickWindowQmlImplPrivate()
    self._noteCreation(QQuickWindowQmlImplPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickWindowQmlImplPrivateC1Ev',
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
