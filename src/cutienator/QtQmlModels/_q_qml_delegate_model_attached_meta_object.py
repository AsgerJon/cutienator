"""
QQmlDelegateModelAttachedMetaObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlDelegateModelAttachedMetaObject to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..QtCore import QAbstractDynamicMetaObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlDelegateModelAttachedMetaObject(QAbstractDynamicMetaObject):
  """
  The cute side of Qt's QQmlDelegateModelAttachedMetaObject: a plain Python
  object standing in front of one C++ QQmlDelegateModelAttachedMetaObject.

  It is built on the cute 'QAbstractDynamicMetaObject', as Qt's
  QQmlDelegateModelAttachedMetaObject is built on Qt's
  QAbstractDynamicMetaObject, and has everything that class has. Qt's
  QQmlDelegateModelAttachedMetaObject is built on Qt's
  QQmlRefCounted<QQmlDelegateModelAttachedMetaObject> as well, which is not
  reflected.

  What exists
  -----------

  Every function of Qt's QQmlDelegateModelAttachedMetaObject that has a
  ritual and that Python can call so far, 1 name in all: 'objectDestroyed'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's
  QQmlDelegateModelAttachedMetaObject that Python can read are attributes, 4
  in all: 'metaType', 'metaObject', 'memberPropertyOffset',
  'indexPropertyOffset'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlDelegateModelAttachedMetaObject::
    ~QQmlDelegateModelAttachedMetaObject()': the destructor: Python never
    removes a C++ QQmlDelegateModelAttachedMetaObject.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 1 leans on 'QQmlDelegateModelAttached; 1
  leans on 'QQmlListCompositor.

  What to expect
  --------------

  - The C++ QQmlDelegateModelAttachedMetaObject is created at the first use,
    not by 'QQmlDelegateModelAttachedMetaObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlDelegateModelAttachedMetaObject.
  - Each name of Qt's QQmlDelegateModelAttachedMetaObject that has no cute
    function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'QQmlDelegateModelAttachedMetaObject'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDelegateModelAttachedMetaObject, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  metaType = Field()
  metaObject = Field()
  memberPropertyOffset = Field()
  indexPropertyOffset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaType.GET
  def _getMetaType(self) -> Optional[QQmlDelegateModelItemMetaType]:
    """
    Reads Qt's data member 'QQmlDelegateModelItemMetaType *
    QQmlDelegateModelAttachedMetaObject::metaType'.
    """
    #  reads the data member QQmlDelegateModelItemMetaType *const
    #      QQmlDelegateModelAttachedMetaObject::metaType
    address = self.uglySide.call(
        'ritual_get_35QQmlDelegateModelAttachedMetaObject8metaType',
    )
    from . import QQmlDelegateModelItemMetaType
    return QQmlDelegateModelItemMetaType._cuteAt(address)

  @metaObject.GET
  def _getMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'QMetaObject *
    QQmlDelegateModelAttachedMetaObject::metaObject'.
    """
    #  reads the data member QMetaObject *const
    #      QQmlDelegateModelAttachedMetaObject::metaObject
    address = self.uglySide.call(
        'ritual_get_35QQmlDelegateModelAttachedMetaObject10metaObject',
    )
    return QMetaObject._cuteAt(address)

  @memberPropertyOffset.GET
  def _getMemberPropertyOffset(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlDelegateModelAttachedMetaObject::memberPropertyOffset'.
    """
    #  reads the data member const int
    #      QQmlDelegateModelAttachedMetaObject::memberPropertyOffset
    return self.uglySide.call(
        'ritual_get_35QQmlDelegateModelAttachedMetaObject20memberPropertyOf'
        'fset',
    )

  @indexPropertyOffset.GET
  def _getIndexPropertyOffset(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlDelegateModelAttachedMetaObject::indexPropertyOffset'.
    """
    #  reads the data member const int
    #      QQmlDelegateModelAttachedMetaObject::indexPropertyOffset
    return self.uglySide.call(
        'ritual_get_35QQmlDelegateModelAttachedMetaObject19indexPropertyOff'
        'set',
    )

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQmlDelegateModelAttachedMetaObject::
    QQmlDelegateModelAttachedMetaObject(QQmlDelegateModelItemMetaType
    *metaType, QMetaObject *metaObject)': leans on
    'QQmlDelegateModelAttached::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelAttachedMetaObject.__init__' has no cute "
        "function yet. Qt's "
        "'QQmlDelegateModelAttachedMetaObject::QQmlDelegateModelAttachedMeta"
        "Object(QQmlDelegateModelItemMetaType *metaType, QMetaObject "
        "*metaObject)': leans on "
        "'QQmlDelegateModelAttached::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  @overload(QObject)
  @overload(NoneType)
  def objectDestroyed(self, a0: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelAttachedMetaObject::objectDestroyed(QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelattachedmetaobject.html

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelAttachedMetaObject::objectDestroyed(QObject *a0)
    self.uglySide.call(
        'ritual_ZN35QQmlDelegateModelAttachedMetaObject15objectDestroyedEP7'
        'QObject',
        self._addressOf(a0, 'QObject'),
    )
