"""
QQmlComponentAttached binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlcomponentattached_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlComponentAttached to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlComponentAttached(QObject):
  """
  The cute side of Qt's QQmlComponentAttached: a plain Python object standing
  in front of one C++ QQmlComponentAttached.

  It is built on the cute 'QObject', as Qt's QQmlComponentAttached is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlComponentAttached that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'tr',
  'insertIntoList', 'removeFromList', 'next', 'completed', 'destruction'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlComponentAttached that Python can read are attributes, 2 in all:
  'm_prev', 'm_next'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlComponentAttached::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQmlComponentAttached::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlComponentAttached::~QQmlComponentAttached()': the destructor:
    Python never removes a C++ QQmlComponentAttached.
  - Qt's 'writes the data member QQmlComponentAttached **
    QQmlComponentAttached::m_prev': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQmlComponentAttached is created at the first use, not by
    'QQmlComponentAttached(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlComponentAttached.
  - Qt tells when it has removed the C++ QQmlComponentAttached. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQmlComponentAttached::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponentattached.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlComponentAttached::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlComponentAttached2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlComponentAttached'
  #  The signals Qt declares in QQmlComponentAttached, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('completed', 'destruction')

  #  What C++ makes a QQmlComponentAttached of, unasked, where a
  #  QQmlComponentAttached is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlComponentAttached is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQmlComponentAttached Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlComponentAttached'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlComponentAttached, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_prev = Field()
  m_next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_prev.GET
  def _getM_prev(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlComponentAttached **
    QQmlComponentAttached::m_prev'.
    """
    #  reads the data member QQmlComponentAttached **
    #      QQmlComponentAttached::m_prev
    return self.uglySide.call('ritual_get_21QQmlComponentAttached6m_prev')

  @m_next.GET
  def _getM_next(self) -> Optional[QQmlComponentAttached]:
    """
    Reads Qt's data member 'QQmlComponentAttached *
    QQmlComponentAttached::m_next'.
    """
    #  reads the data member QQmlComponentAttached *
    #      QQmlComponentAttached::m_next
    address = self.uglySide.call('ritual_get_21QQmlComponentAttached6m_next')
    return QQmlComponentAttached._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlComponentAttached::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponentattached.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlComponentAttached::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlComponentAttached10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def next(self) -> Optional[QQmlComponentAttached]:
    """
    Calls Qt's 'QQmlComponentAttached *QQmlComponentAttached::next() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponentattached.html#next

    Returns
    -------

    Optional[QQmlComponentAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponentAttached *QQmlComponentAttached::next() const
    address = self.uglySide.call('ritual_ZNK21QQmlComponentAttached4nextEv')
    return QQmlComponentAttached._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_next.SET
  def _setM_next(self, value: QQmlComponentAttached) -> None:
    """
    Writes Qt's data member 'QQmlComponentAttached *
    QQmlComponentAttached::m_next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlComponentAttached, NoneType)):
      raise TypeException('m_next', value, QQmlComponentAttached, NoneType)
    #  writes the data member QQmlComponentAttached *
    #      QQmlComponentAttached::m_next
    self.uglySide.call(
        'ritual_set_21QQmlComponentAttached6m_next', self._addressOf(value),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQmlComponentAttached::QQmlComponentAttached(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponentattached.html#QQmlComponentAttached

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlComponentAttached::QQmlComponentAttached(QObject *parent)
    self._noteCreation(QQmlComponentAttached, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlComponentAttachedC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(object)
  def insertIntoList(self, listHead: object) -> None:
    """
    Calls Qt's 'void
    QQmlComponentAttached::insertIntoList(QQmlComponentAttached **listHead)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponentattached.html#insertIntoList

    Parameters
    ----------

    listHead : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQmlComponentAttached::insertIntoList(QQmlComponentAttached
    #      **listHead)
    listHead = self._memoryOf(listHead, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN21QQmlComponentAttached14insertIntoListEPPS_', listHead[0],
    )

  def removeFromList(self) -> None:
    """
    Calls Qt's 'void QQmlComponentAttached::removeFromList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponentattached.html#removeFromList
    """
    #  void QQmlComponentAttached::removeFromList()
    self.uglySide.call('ritual_ZN21QQmlComponentAttached14removeFromListEv')

  def completed(self) -> None:
    """
    Calls Qt's 'void QQmlComponentAttached::completed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponentattached.html#completed
    """
    #  void QQmlComponentAttached::completed()
    self.uglySide.call('ritual_ZN21QQmlComponentAttached9completedEv')

  def destruction(self) -> None:
    """
    Calls Qt's 'void QQmlComponentAttached::destruction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponentattached.html#destruction
    """
    #  void QQmlComponentAttached::destruction()
    self.uglySide.call('ritual_ZN21QQmlComponentAttached11destructionEv')
