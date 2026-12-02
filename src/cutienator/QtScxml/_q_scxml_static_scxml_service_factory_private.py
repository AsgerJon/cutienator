"""
QScxmlStaticScxmlServiceFactoryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlinvokableservice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlStaticScxmlServiceFactoryPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QScxmlInvokableServiceFactoryPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlStaticScxmlServiceFactoryPrivate(QScxmlInvokableServiceFactoryPrivate):
  """
  The cute side of Qt's QScxmlStaticScxmlServiceFactoryPrivate: a plain
  Python object standing in front of one C++
  QScxmlStaticScxmlServiceFactoryPrivate.

  It is built on the cute 'QScxmlInvokableServiceFactoryPrivate', as Qt's
  QScxmlStaticScxmlServiceFactoryPrivate is built on Qt's
  QScxmlInvokableServiceFactoryPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's QScxmlStaticScxmlServiceFactoryPrivate yet. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QScxmlStaticScxmlServiceFactoryPrivate
  that Python can read are attributes, 1 in all: 'metaObject'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlStaticScxmlServiceFactoryPrivate::
    QScxmlStaticScxmlServiceFactoryPrivate(const QMetaObject *metaObject,
    const QScxmlExecutableContent::InvokeInfo &invokeInfo, const
    QList<QScxmlExecutableContent::StringId> &names, const
    QList<QScxmlExecutableContent::ParameterInfo> &parameters)': names
    'QList<QScxmlExecutableContent::StringId>', which has no cute class yet.

  What to expect
  --------------

  - The C++ QScxmlStaticScxmlServiceFactoryPrivate is created at the first
    use, not by 'QScxmlStaticScxmlServiceFactoryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlStaticScxmlServiceFactoryPrivate.
  - Each name of Qt's QScxmlStaticScxmlServiceFactoryPrivate that has no cute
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
  __qt_class__ = 'QScxmlStaticScxmlServiceFactoryPrivate'

  #  A C++ QScxmlStaticScxmlServiceFactoryPrivate Python makes is of a C++
  #  class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlStaticScxmlServiceFactoryPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlStaticScxmlServiceFactoryPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  metaObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaObject.GET
  def _getMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QScxmlStaticScxmlServiceFactoryPrivate::metaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QScxmlStaticScxmlServiceFactoryPrivate::metaObject
    address = self.uglySide.call(
        'ritual_get_38QScxmlStaticScxmlServiceFactoryPrivate10metaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaObject.SET
  def _setMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QScxmlStaticScxmlServiceFactoryPrivate::metaObject'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('metaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QScxmlStaticScxmlServiceFactoryPrivate::metaObject
    self.uglySide.call(
        'ritual_set_38QScxmlStaticScxmlServiceFactoryPrivate10metaObject',
        self._addressOf(value, 'QMetaObject'),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QScxmlStaticScxmlServiceFactoryPrivate::
    QScxmlStaticScxmlServiceFactoryPrivate(const QMetaObject *metaObject,
    const QScxmlExecutableContent::InvokeInfo &invokeInfo, const
    QList<QScxmlExecutableContent::StringId> &names, const
    QList<QScxmlExecutableContent::ParameterInfo> &parameters)': names
    'QList<QScxmlExecutableContent::StringId>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QScxmlStaticScxmlServiceFactoryPrivate.__init__' has no cute "
        "function yet. Qt's "
        "'QScxmlStaticScxmlServiceFactoryPrivate::QScxmlStaticScxmlServiceFa"
        "ctoryPrivate(const QMetaObject *metaObject, const "
        "QScxmlExecutableContent::InvokeInfo &invokeInfo, const "
        "QList<QScxmlExecutableContent::StringId> &names, const "
        "QList<QScxmlExecutableContent::ParameterInfo> &parameters)': names "
        "'QList<QScxmlExecutableContent::StringId>', which has no cute "
        "class yet.")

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
