"""
QJSValueIteratorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qjsvalueiterator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QJSValueIteratorPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QJSValue
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSValue = WAIT['QJSValue']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QJSValueIteratorPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJSValueIteratorPrivate: a plain Python object
  standing in front of one C++ QJSValueIteratorPrivate.

  What exists
  -----------

  Every function of Qt's QJSValueIteratorPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'init', 'isValid', 'next'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QJSValueIteratorPrivate that Python can read are attributes, 4 in all:
  'engine', 'object', 'currentKey', 'nextKey'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QJSValueIteratorPrivate is created at the first use, not by
    'QJSValueIteratorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QJSValueIteratorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJSValueIteratorPrivate'

  #  What C++ makes a QJSValueIteratorPrivate of, unasked, where a
  #  QJSValueIteratorPrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QJSValueIteratorPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QJSValue',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QJSValueIteratorPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  engine = Field()
  object = Field()
  currentKey = Field()
  nextKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine *
    QJSValueIteratorPrivate::engine'.
    """
    #  reads the data member QV4::ExecutionEngine *
    #      QJSValueIteratorPrivate::engine
    address = self.uglySide.call(
        'ritual_get_23QJSValueIteratorPrivate6engine',
    )
    return QV4.ExecutionEngine._cuteAt(address)

  @object.GET
  def _getObject(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QJSValueIteratorPrivate::object' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QJSValueIteratorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QJSValueIteratorPrivate::object
    address = self.uglySide.call(
        'ritual_get_23QJSValueIteratorPrivate6object',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  @currentKey.GET
  def _getCurrentKey(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QJSValueIteratorPrivate::currentKey' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QJSValueIteratorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QJSValueIteratorPrivate::currentKey
    address = self.uglySide.call(
        'ritual_get_23QJSValueIteratorPrivate10currentKey',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  @nextKey.GET
  def _getNextKey(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QJSValueIteratorPrivate::nextKey' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QJSValueIteratorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QJSValueIteratorPrivate::nextKey
    address = self.uglySide.call(
        'ritual_get_23QJSValueIteratorPrivate7nextKey',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QJSValueIteratorPrivate::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsvalueiteratorprivate.html#isValid
    """
    #  bool QJSValueIteratorPrivate::isValid() const
    return self.uglySide.call(
        'ritual_ZNK23QJSValueIteratorPrivate7isValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QJSValueIteratorPrivate::engine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member QV4::ExecutionEngine *
    #      QJSValueIteratorPrivate::engine
    self.uglySide.call(
        'ritual_set_23QJSValueIteratorPrivate6engine',
        self._addressOf(value),
    )

  @object.SET
  def _setObject(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QJSValueIteratorPrivate::object'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('object', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QJSValueIteratorPrivate::object
    self.uglySide.call(
        'ritual_set_23QJSValueIteratorPrivate6object', self._valueOf(value),
    )

  @currentKey.SET
  def _setCurrentKey(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QJSValueIteratorPrivate::currentKey'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('currentKey', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QJSValueIteratorPrivate::currentKey
    self.uglySide.call(
        'ritual_set_23QJSValueIteratorPrivate10currentKey',
        self._valueOf(value),
    )

  @nextKey.SET
  def _setNextKey(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QJSValueIteratorPrivate::nextKey'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('nextKey', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QJSValueIteratorPrivate::nextKey
    self.uglySide.call(
        'ritual_set_23QJSValueIteratorPrivate7nextKey', self._valueOf(value),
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

  @overload(QJSValue)
  def __init__(self, v: QJSValue) -> None:
    """
    Notes what was given, for Qt's
    'QJSValueIteratorPrivate::QJSValueIteratorPrivate(const QJSValue &v)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsvalueiteratorprivate.html

    Parameters
    ----------

    v : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.
    """
    #  QJSValueIteratorPrivate::QJSValueIteratorPrivate(const QJSValue &v)
    self._noteCreation(QJSValueIteratorPrivate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN23QJSValueIteratorPrivateC1ERK8QJSValue',
        self._valueOf(v),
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

  @overload(QJSValue)
  def init(self, v: QJSValue) -> None:
    """
    Calls Qt's 'void QJSValueIteratorPrivate::init(const QJSValue &v)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsvalueiteratorprivate.html#init

    Parameters
    ----------

    v : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.
    """
    #  void QJSValueIteratorPrivate::init(const QJSValue &v)
    self.uglySide.call(
        'ritual_ZN23QJSValueIteratorPrivate4initERK8QJSValue',
        self._valueOf(v),
    )

  def next(self) -> None:
    """
    Calls Qt's 'void QJSValueIteratorPrivate::next()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsvalueiteratorprivate.html#next
    """
    #  void QJSValueIteratorPrivate::next()
    self.uglySide.call('ritual_ZN23QJSValueIteratorPrivate4nextEv')
