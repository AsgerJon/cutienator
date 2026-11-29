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

from ..cute import WAIT
from . import QScxmlInvokableServiceFactoryPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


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
  one back.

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
