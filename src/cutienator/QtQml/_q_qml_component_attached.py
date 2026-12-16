"""
QQmlComponentAttached binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQmlComponentAttached in
#  'QtQml/private/qqmlcomponentattached_p.h', a header ClassGenerator
#  writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QQmlComponentAttached(QObject):
  """
  The cute side of Qt's QQmlComponentAttached: the object behind 'Component'
  in an object of QML, as in 'Component.onCompleted'. It has two signals,
  which tell a program that an object of QML is whole, and that it goes:

    made = component.beginCreate(engine.rootContext())
    attached = qmlAttachedPropertiesObject(QQmlComponent, made)
    attached.completed.connect(self.begin)
    attached.destruction.connect(self.finish)
    component.completeCreate()

  It is built on the cute 'QObject', as Qt's QQmlComponentAttached is built
  on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one by its name. Qt makes them,
  and 'qmlAttachedPropertiesObject' hands them out.

  What exists
  -----------

  Every function Qt's QQmlComponentAttached offers a program, 2 in all: the
  signals 'completed' and 'destruction'.

  What is left out, and why
  -------------------------

  - 'insertIntoList', 'removeFromList' and 'next': how Qt keeps the ones it
    has yet to send 'completed' to.

  What to expect
  --------------

  - 'completed' is sent inside 'completeCreate', and only to an object whose
    own QML text uses 'Component', as by 'Component.onCompleted'. 'create'
    has sent it before it gives the object back: a program that is to hear
    it calls 'beginCreate' and 'completeCreate', as above.
  - 'destruction' is sent as an object QML made goes, and as its QQmlEngine
    goes, whatever the QML text says.
  - For an object the program made itself Qt sends neither.
  - Its 'parent()' is the object of QML. Qt removes it together with that.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++. QML would go on using
    one that went before: 'deleteLater' raises 'RuntimeError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlComponentAttached'
  #  The signals Qt declares in QQmlComponentAttached, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('completed', 'destruction')

  #  A program may use a QQmlComponentAttached and may not make one by its
  #  name. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  QML goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'the object it is attached to'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteAttachedTo(
      cls,
      obj: Optional[QObject],
      create: bool,
  ) -> Optional[QQmlComponentAttached]:
    """
    Gives the one QML uses for an object, or None. What
    'qmlAttachedPropertiesObject(QQmlComponent, obj, create)' gives.

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object, which stays Python's own.
      None is passed on as no object.

    create : bool
      Whether Qt makes one where there is none.
    """
    #  QObject *qmlAttachedPropertiesObject<QQmlComponent>(const QObject
    #      *obj, bool create)
    address = Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_component_attached_of',
        cls._lentAddressOf(obj), create,
    )
    return cls._cuteAt(address)

  @classmethod
  def _cuteMadeFor(cls, obj: QObject) -> QQmlComponentAttached:
    """
    Gives a new one, which QML does not know. What
    'QQmlComponent.qmlAttachedProperties(obj)' gives.

    Parameters
    ----------

    obj : QObject
      Passed on as the address of its C++ object, which stays Python's own.
    """
    #  QQmlComponentAttached *QQmlComponent::qmlAttachedProperties(QObject
    #      *obj)
    address = Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_component_attached_new',
        cls._lentAddressOf(obj),
    )
    return cls._cuteAt(address)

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

  def completed(self) -> None:
    """
    Calls Qt's 'void QQmlComponentAttached::completed()': the signal QML
    sends as the object and everything inside it is made, what
    'Component.onCompleted' hears.

    Qt's own words:
    https://doc.qt.io/qt-6/qml-qtqml-component.html#completed-signal
    """
    #  void QQmlComponentAttached::completed()
    self.uglySide.call('ritual_cute_qml_component_attached_completed')

  def destruction(self) -> None:
    """
    Calls Qt's 'void QQmlComponentAttached::destruction()': the signal QML
    sends as the object begins to go, what 'Component.onDestruction' hears.
    The object and what is inside it are still whole.

    Qt's own words:
    https://doc.qt.io/qt-6/qml-qtqml-component.html#destruction-signal
    """
    #  void QQmlComponentAttached::destruction()
    self.uglySide.call('ritual_cute_qml_component_attached_destruction')
