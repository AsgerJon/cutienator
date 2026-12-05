"""
QHttpServerHttp2Queue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverhttp2protocolhandler_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QHttpServerHttp2Queue to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash


class QHttpServerHttp2Queue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpServerHttp2Queue: a plain Python object standing
  in front of one C++ QHttpServerHttp2Queue.

  C++ hands a QHttpServerHttp2Queue around as a copy, so every C++
  QHttpServerHttp2Queue behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QHttpServerHttp2Queue yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QHttpServerHttp2Queue
  that Python can read are attributes, 1 in all: 'allEnqueued'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpServerHttp2Queue::~QHttpServerHttp2Queue()': the destructor:
    Python removes its C++ QHttpServerHttp2Queue by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QHttpServerHttp2Queue is created at the first use, not by
    'QHttpServerHttp2Queue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpServerHttp2Queue back gives a copy the ritual
    made for Python, in a new cute QHttpServerHttp2Queue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerHttp2Queue'

  #  Qt's '~QHttpServerHttp2Queue()'. Naming it makes this a value class:
  #  Python owns every C++ QHttpServerHttp2Queue behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QHttpServerHttp2QueueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpServerHttp2Queue, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  allEnqueued = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @allEnqueued.GET
  def _getAllEnqueued(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpServerHttp2Queue::allEnqueued'.
    """
    #  reads the data member bool QHttpServerHttp2Queue::allEnqueued
    return self.uglySide.call(
        'ritual_get_21QHttpServerHttp2Queue11allEnqueued',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @allEnqueued.SET
  def _setAllEnqueued(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpServerHttp2Queue::allEnqueued'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allEnqueued', value, bool)
    #  writes the data member bool QHttpServerHttp2Queue::allEnqueued
    self.uglySide.call(
        'ritual_set_21QHttpServerHttp2Queue11allEnqueued', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpServerHttp2Queue:
    """
    Gives a new QHttpServerHttp2Queue made by Qt's copy constructor: a C++
    QHttpServerHttp2Queue of its own, which Python owns, holding what this
    one holds.
    """
    return QHttpServerHttp2Queue(self)

  def __deepcopy__(self, memo: dict) -> QHttpServerHttp2Queue:
    """As '__copy__': C++ copies a QHttpServerHttp2Queue whole."""
    return QHttpServerHttp2Queue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerHttp2Queue::QHttpServerHttp2Queue()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2queue.html#QHttpServerHttp2Queue
    """
    #  QHttpServerHttp2Queue::QHttpServerHttp2Queue()
    self._noteCreation(QHttpServerHttp2Queue, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN21QHttpServerHttp2QueueC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHttpServerHttp2Queue) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerHttp2Queue::QHttpServerHttp2Queue(const QHttpServerHttp2Queue
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2queue.html#QHttpServerHttp2Queue

    Parameters
    ----------

    other : QHttpServerHttp2Queue
      Passed on as a value: Qt reads the C++ QHttpServerHttp2Queue, which
      stays Python's own.
    """
    #  QHttpServerHttp2Queue::QHttpServerHttp2Queue(const
    #      QHttpServerHttp2Queue &other)
    self._noteCreation(QHttpServerHttp2Queue, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN21QHttpServerHttp2QueueC1ERKS_',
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


#  Qt's 'QHash<quint32, QHttpServerHttp2Queue>', which 'QHash['quint32',
#  QHttpServerHttp2Queue]' gives. It is completed here, in the file of the
#  class whose rituals it has.
QHash.createSpecialization(
    'quint32', QHttpServerHttp2Queue, 'value',
    make='ritual_map_make_QHash_quint32_QHttpServerHttp2Queue',
    put='ritual_map_put_QHash_quint32_QHttpServerHttp2Queue',
    size='ritual_map_size_QHash_quint32_QHttpServerHttp2Queue',
    key='ritual_map_key_QHash_quint32_QHttpServerHttp2Queue',
    value='ritual_map_value_QHash_quint32_QHttpServerHttp2Queue',
    has='ritual_map_has_QHash_quint32_QHttpServerHttp2Queue',
    get='ritual_map_get_QHash_quint32_QHttpServerHttp2Queue',
    drop='ritual_map_drop_QHash_quint32_QHttpServerHttp2Queue',
)
