"""
QQmlObjectModelAttached binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlobjectmodel_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlObjectModelAttached to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class QQmlObjectModelAttached(QObject):
  """
  The cute side of Qt's QQmlObjectModelAttached: a plain Python object
  standing in front of one C++ QQmlObjectModelAttached.

  It is built on the cute 'QObject', as Qt's QQmlObjectModelAttached is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlObjectModelAttached that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'index',
  'indexChanged'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QQmlObjectModelAttached that Python can read are attributes, 1 in all:
  'm_index'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlObjectModelAttached::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQmlObjectModelAttached::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  5 of the 10 functions Qt declares: 3 leans on 'QQmlObjectModelAttached; 2
  not a gap.

  What to expect
  --------------

  - The C++ QQmlObjectModelAttached is created at the first use, not by
    'QQmlObjectModelAttached(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlObjectModelAttached.
  - Qt tells when it has removed the C++ QQmlObjectModelAttached. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQmlObjectModelAttached that has no cute function yet,
    '__init__', 'setIndex', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlObjectModelAttached'
  #  The signals Qt declares in QQmlObjectModelAttached, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('indexChanged',)

  #  A C++ QQmlObjectModelAttached Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlObjectModelAttached'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlObjectModelAttached, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int QQmlObjectModelAttached::m_index'.
    """
    #  reads the data member int QQmlObjectModelAttached::m_index
    return self.uglySide.call('ritual_get_23QQmlObjectModelAttached7m_index')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlObjectModelAttached::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectmodelattached.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlObjectModelAttached::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQmlObjectModelAttached10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def index(self) -> int:
    """
    Calls Qt's 'int QQmlObjectModelAttached::index() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlobjectmodelattached.html#index
    """
    #  int QQmlObjectModelAttached::index() const
    return self.uglySide.call('ritual_ZNK23QQmlObjectModelAttached5indexEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlObjectModelAttached::m_index'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int QQmlObjectModelAttached::m_index
    self.uglySide.call('ritual_set_23QQmlObjectModelAttached7m_index', value)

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
    Qt's 'QQmlObjectModelAttached::QQmlObjectModelAttached(QObject *parent)':
    leans on 'QQmlObjectModelAttached::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlObjectModelAttached.__init__' has no cute function yet. Qt's "
        "'QQmlObjectModelAttached::QQmlObjectModelAttached(QObject "
        "*parent)': leans on "
        "'QQmlObjectModelAttached::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def indexChanged(self) -> None:
    """
    Calls Qt's 'void QQmlObjectModelAttached::indexChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectmodelattached.html#indexChanged
    """
    #  void QQmlObjectModelAttached::indexChanged()
    self.uglySide.call('ritual_ZN23QQmlObjectModelAttached12indexChangedEv')

  @staticmethod
  def setIndex(*__, **_) -> Never:
    """
    Qt's 'void QQmlObjectModelAttached::setIndex(int idx)': leans on
    'QQmlObjectModelAttached::indexChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlObjectModelAttached.setIndex' has no cute function yet. Qt's "
        "'void QQmlObjectModelAttached::setIndex(int idx)': leans on "
        "'QQmlObjectModelAttached::indexChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
