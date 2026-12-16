"""
QQmlWebChannelAttached binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQmlWebChannelAttached in
#  'QtWebChannelQuick/private/qqmlwebchannelattached_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QQmlWebChannelAttached(QObject):
  """
  The cute side of Qt's QQmlWebChannelAttached: the object behind
  'WebChannel' in an object of QML, as in 'WebChannel.id'. Its 'id' is the
  name a web page knows the object by, and a QQmlWebChannel takes into
  'registeredObjects' only an object that has this one attached:

    attached = qmlAttachedPropertiesObject(QQmlWebChannel, page)
    attached.setId('page')
    channel.registeredObjects().append(page)

  It is built on the cute 'QObject', as Qt's QQmlWebChannelAttached is built
  on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one by its name. Qt makes them,
  and 'qmlAttachedPropertiesObject' of QtQml hands them out.

  What exists
  -----------

  Every function Qt's QQmlWebChannelAttached offers a program, 3 in all:
  'id', 'setId' and the signal 'idChanged'.

  What to expect
  --------------

  - A channel that has the object registers it anew, under the new name, as
    'setId' changes it.
  - Its 'parent()' is the object it is attached to. Qt removes it together
    with that. Every call on the cute object, and every use of it as an
    argument, then raises 'RuntimeError', and nothing reaches C++. QML would
    go on using one that went before: 'deleteLater' raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlWebChannelAttached'
  #  The signals Qt declares in QQmlWebChannelAttached, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('idChanged',)

  #  A program may use a QQmlWebChannelAttached and may not make one by its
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

  def id(self) -> str:
    """
    Calls Qt's 'QString QQmlWebChannelAttached::id() const', by the property
    of that name: what a web page knows the object by. Empty until one is
    set.

    Qt's own words:
    https://doc.qt.io/qt-6/qml-qtwebchannel-webchannel.html#id-attached-prop
    """
    #  QString QQmlWebChannelAttached::id() const
    return self.uglySide.call('ritual_cute_qml_web_channel_attached_id')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setId(self, id: str) -> None:
    """
    Calls Qt's 'void QQmlWebChannelAttached::setId(const QString &id)', by
    the property 'id'. Where the name is new 'idChanged' is sent.

    Qt's own words:
    https://doc.qt.io/qt-6/qml-qtwebchannel-webchannel.html#id-attached-prop

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call. Qt takes any
      text; a name of JavaScript is the easiest to use in a web page.
    """
    #  void QQmlWebChannelAttached::setId(const QString &id)
    self.uglySide.call('ritual_cute_qml_web_channel_attached_set_id', id)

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
  ) -> Optional[QQmlWebChannelAttached]:
    """
    Gives the one QML uses for an object, or None. What
    'qmlAttachedPropertiesObject(QQmlWebChannel, obj, create)' gives.

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object, which stays Python's own.
      None is passed on as no object.

    create : bool
      Whether Qt makes one where there is none.
    """
    #  QObject *qmlAttachedPropertiesObject<QQmlWebChannel>(const QObject
    #      *obj, bool create)
    address = Rituals.callFrom(
        'QtWebChannelQuick', 'ritual_cute_qml_web_channel_attached_of',
        cls._lentAddressOf(obj), create,
    )
    return cls._cuteAt(address)

  @classmethod
  def _cuteMadeFor(cls, obj: QObject) -> QQmlWebChannelAttached:
    """
    Gives a new one, which QML does not know. What
    'QQmlWebChannel.qmlAttachedProperties(obj)' gives.

    Parameters
    ----------

    obj : QObject
      Passed on as the address of its C++ object, which stays Python's own.
    """
    #  QQmlWebChannelAttached *QQmlWebChannel::qmlAttachedProperties(
    #      QObject *obj)
    address = Rituals.callFrom(
        'QtWebChannelQuick', 'ritual_cute_qml_web_channel_attached_new',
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

  @overload(str)
  def idChanged(self, id: str) -> None:
    """
    Calls Qt's 'void QQmlWebChannelAttached::idChanged(const QString &id)':
    the signal sent as 'setId', or 'WebChannel.id' in QML, sets another
    name.

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlWebChannelAttached::idChanged(const QString &id)
    self.uglySide.call(
        'ritual_cute_qml_web_channel_attached_id_changed', id)
