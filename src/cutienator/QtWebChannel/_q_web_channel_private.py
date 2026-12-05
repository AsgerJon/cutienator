"""
QWebChannelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebChannel/6.12.0/QtWebChannel/private/qwebchannel_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWebChannelPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QWebChannel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebChannelPrivate(QObjectPrivate):
  """
  The cute side of Qt's QWebChannelPrivate: a plain Python object standing in
  front of one C++ QWebChannelPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QWebChannelPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebChannelPrivate that has a ritual and that Python
  can call so far, 3 names in all: 'q_func', 'init', '_q_transportDestroyed'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QWebChannelPrivate that Python can read are attributes, 2 in all:
  'transports', 'publisher'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWebChannel *QWebChannelPrivate::q_func() const': takes in
    Python what 'QWebChannel *QWebChannelPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QWebChannelPrivate is created at the first use, not by
    'QWebChannelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebChannelPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebChannelPrivate'

  #  A C++ QWebChannelPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWebChannelPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebChannelPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  transports = Field()
  publisher = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @transports.GET
  def _getTransports(self) -> QList[QWebChannelAbstractTransport]:
    """
    Reads Qt's data member 'QList<QWebChannelAbstractTransport *>
    QWebChannelPrivate::transports' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QWebChannelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWebChannelAbstractTransport *>
    #      QWebChannelPrivate::transports
    address = self.uglySide.call(
        'ritual_get_18QWebChannelPrivate10transports',
    )
    from . import QWebChannelAbstractTransport
    return QList[QWebChannelAbstractTransport]._cuteInside(address, self)

  @publisher.GET
  def _getPublisher(self) -> Optional[QMetaObjectPublisher]:
    """
    Reads Qt's data member 'QMetaObjectPublisher *
    QWebChannelPrivate::publisher'.
    """
    #  reads the data member QMetaObjectPublisher *
    #      QWebChannelPrivate::publisher
    address = self.uglySide.call('ritual_get_18QWebChannelPrivate9publisher')
    from . import QMetaObjectPublisher
    return QMetaObjectPublisher._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @transports.SET
  def _setTransports(
      self,
      value: QList[QWebChannelAbstractTransport],
  ) -> None:
    """
    Writes Qt's data member 'QList<QWebChannelAbstractTransport *>
    QWebChannelPrivate::transports'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QWebChannelAbstractTransport
    if isinstance(value, (list, tuple)):
      value = QList[QWebChannelAbstractTransport](value)
    if not isinstance(value, QList[QWebChannelAbstractTransport]):
      raise TypeException(
          'transports', value, QList[QWebChannelAbstractTransport])
    #  writes the data member QList<QWebChannelAbstractTransport *>
    #      QWebChannelPrivate::transports
    self.uglySide.call(
        'ritual_set_18QWebChannelPrivate10transports', self._valueOf(value),
    )

  @publisher.SET
  def _setPublisher(self, value: QMetaObjectPublisher) -> None:
    """
    Writes Qt's data member 'QMetaObjectPublisher *
    QWebChannelPrivate::publisher'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMetaObjectPublisher
    if not isinstance(value, (QMetaObjectPublisher, NoneType)):
      raise TypeException('publisher', value, QMetaObjectPublisher, NoneType)
    #  writes the data member QMetaObjectPublisher *
    #      QWebChannelPrivate::publisher
    self.uglySide.call(
        'ritual_set_18QWebChannelPrivate9publisher', self._addressOf(value),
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
    'QWebChannelPrivate::QWebChannelPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebchannelprivate.html#QWebChannelPrivate
    """
    #  QWebChannelPrivate::QWebChannelPrivate()
    self._noteCreation(QWebChannelPrivate, lambda: Rituals.callFrom(
        'QtWebChannel', 'ritual_ZN18QWebChannelPrivateC1Ev',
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

  def q_func(self) -> Optional[QWebChannel]:
    """
    Calls Qt's 'QWebChannel *QWebChannelPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebchannelprivate.html#q_func

    Returns
    -------

    Optional[QWebChannel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebChannel *QWebChannelPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QWebChannelPrivate6q_funcEv')
    from . import QWebChannel
    return QWebChannel._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QWebChannelPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebchannelprivate.html#init
    """
    #  void QWebChannelPrivate::init()
    self.uglySide.call('ritual_ZN18QWebChannelPrivate4initEv')

  @overload(QObject)
  @overload(NoneType)
  def _q_transportDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QWebChannelPrivate::_q_transportDestroyed(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebchannelprivate.html#_q_transportDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebChannelPrivate::_q_transportDestroyed(QObject *object)
    self.uglySide.call(
        'ritual_ZN18QWebChannelPrivate21_q_transportDestroyedEP7QObject',
        self._addressOf(object, 'QObject'),
    )
