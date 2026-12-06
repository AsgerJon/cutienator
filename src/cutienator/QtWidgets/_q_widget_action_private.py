"""
QWidgetActionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qwidgetaction_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QWidgetActionPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QtWidgetsActionPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QWidgetAction
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWidgetActionPrivate(QtWidgetsActionPrivate):
  """
  The cute side of Qt's QWidgetActionPrivate: a plain Python object standing
  in front of one C++ QWidgetActionPrivate.

  It is built on the cute 'QtWidgetsActionPrivate', as Qt's
  QWidgetActionPrivate is built on Qt's QtWidgetsActionPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QWidgetActionPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'widgetDestroyed'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QWidgetActionPrivate that Python can read are attributes, 4 in all:
  'defaultWidget', 'createdWidgets', 'defaultWidgetInUse', 'autoCreated'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWidgetAction *QWidgetActionPrivate::q_func() const': takes
    in Python what 'QWidgetAction *QWidgetActionPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QWidget>
    QWidgetActionPrivate::defaultWidget': a data member of a type Python has
    no way to hand over yet.

  What to expect
  --------------

  - The C++ QWidgetActionPrivate is created at the first use, not by
    'QWidgetActionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWidgetActionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWidgetActionPrivate'

  #  A C++ QWidgetActionPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWidgetActionPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWidgetActionPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  defaultWidget = Field()
  createdWidgets = Field()
  defaultWidgetInUse = Field()
  autoCreated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @defaultWidget.GET
  def _getDefaultWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    QWidgetActionPrivate::defaultWidget'.
    """
    #  reads the data member QPointer<QWidget>
    #      QWidgetActionPrivate::defaultWidget
    address = self.uglySide.call(
        'ritual_get_20QWidgetActionPrivate13defaultWidget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @createdWidgets.GET
  def _getCreatedWidgets(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QList<QWidget *>
    QWidgetActionPrivate::createdWidgets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QWidgetActionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWidget *>
    #      QWidgetActionPrivate::createdWidgets
    address = self.uglySide.call(
        'ritual_get_20QWidgetActionPrivate14createdWidgets',
    )
    from . import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @defaultWidgetInUse.GET
  def _getDefaultWidgetInUse(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetActionPrivate::defaultWidgetInUse'.
    """
    #  reads the data member uint QWidgetActionPrivate::defaultWidgetInUse
    return self.uglySide.call(
        'ritual_get_20QWidgetActionPrivate18defaultWidgetInUse',
    )

  @autoCreated.GET
  def _getAutoCreated(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetActionPrivate::autoCreated'.
    """
    #  reads the data member uint QWidgetActionPrivate::autoCreated
    return self.uglySide.call(
        'ritual_get_20QWidgetActionPrivate11autoCreated',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @createdWidgets.SET
  def _setCreatedWidgets(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QList<QWidget *>
    QWidgetActionPrivate::createdWidgets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('createdWidgets', value, QList[QWidget])
    #  writes the data member QList<QWidget *>
    #      QWidgetActionPrivate::createdWidgets
    self.uglySide.call(
        'ritual_set_20QWidgetActionPrivate14createdWidgets',
        self._valueOf(value),
    )

  @defaultWidgetInUse.SET
  def _setDefaultWidgetInUse(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetActionPrivate::defaultWidgetInUse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('defaultWidgetInUse', value, int)
    #  writes the data member uint QWidgetActionPrivate::defaultWidgetInUse
    self.uglySide.call(
        'ritual_set_20QWidgetActionPrivate18defaultWidgetInUse', value,
    )

  @autoCreated.SET
  def _setAutoCreated(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetActionPrivate::autoCreated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoCreated', value, int)
    #  writes the data member uint QWidgetActionPrivate::autoCreated
    self.uglySide.call(
        'ritual_set_20QWidgetActionPrivate11autoCreated', value,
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
    'QWidgetActionPrivate::QWidgetActionPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetactionprivate.html#QWidgetActionPrivate
    """
    #  QWidgetActionPrivate::QWidgetActionPrivate()
    self._noteCreation(QWidgetActionPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QWidgetActionPrivateC1Ev',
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

  def q_func(self) -> Optional[QWidgetAction]:
    """
    Calls Qt's 'QWidgetAction *QWidgetActionPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetactionprivate.html#q_func

    Returns
    -------

    Optional[QWidgetAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidgetAction *QWidgetActionPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QWidgetActionPrivate6q_funcEv')
    from . import QWidgetAction
    return QWidgetAction._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def widgetDestroyed(self, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QWidgetActionPrivate::widgetDestroyed(QObject *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetactionprivate.html#widgetDestroyed

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetActionPrivate::widgetDestroyed(QObject *o)
    self.uglySide.call(
        'ritual_ZN20QWidgetActionPrivate15widgetDestroyedEP7QObject',
        self._addressOf(o, 'QObject'),
    )
