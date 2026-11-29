"""
QScxmlInvokableServicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlinvokableservice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlInvokableServicePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QScxmlExecutableContent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QScxmlStateMachine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QScxmlStateMachine = WAIT['QScxmlStateMachine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlInvokableServicePrivate(QObjectPrivate):
  """
  The cute side of Qt's QScxmlInvokableServicePrivate: a plain Python object
  standing in front of one C++ QScxmlInvokableServicePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QScxmlInvokableServicePrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QScxmlInvokableServicePrivate that has a ritual and
  that Python can call so far, 1 name in all: 'calculateId'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariantMap
    QScxmlInvokableServicePrivate::calculateData(QScxmlStateMachine *parent,
    const QList<QScxmlExecutableContent::ParameterInfo> &parameters, const
    QList<QScxmlExecutableContent::StringId> &names, bool *ok) const': names
    'QList<QScxmlExecutableContent::ParameterInfo>', which has no cute class
    yet.

  What to expect
  --------------

  - The C++ QScxmlInvokableServicePrivate is created at the first use, not by
    'QScxmlInvokableServicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlInvokableServicePrivate.
  - Each name of Qt's QScxmlInvokableServicePrivate that has no cute function
    yet, 'calculateData', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlInvokableServicePrivate'

  #  What C++ makes a QScxmlInvokableServicePrivate of, unasked, where a
  #  QScxmlInvokableServicePrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QScxmlInvokableServicePrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QScxmlStateMachine',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QScxmlStateMachine, WAIT['QScxmlExecutableContent.InvokeInfo'])
  @overload(NoneType, WAIT['QScxmlExecutableContent.InvokeInfo'])
  def calculateId(
      self,
      parent: Optional[QScxmlStateMachine],
      invokeInfo: QScxmlExecutableContent.InvokeInfo,
  ) -> Tuple[str, bool]:
    """
    Calls Qt's 'QString
    QScxmlInvokableServicePrivate::calculateId(QScxmlStateMachine *parent,
    const QScxmlExecutableContent::InvokeInfo &invokeInfo, bool *ok) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableserviceprivate.html#calculateId

    Parameters
    ----------

    parent : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    invokeInfo : QScxmlExecutableContent.InvokeInfo
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::InvokeInfo, which stays Python's own.

    Returns
    -------

    Tuple[str, bool]
      The text Qt gave back. Then what Qt left in 'ok'.
    """
    #  QString QScxmlInvokableServicePrivate::calculateId(QScxmlStateMachine
    #      *parent, const QScxmlExecutableContent::InvokeInfo &invokeInfo,
    #      bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK29QScxmlInvokableServicePrivate11calculateIdEP18QScxmlSt'
        'ateMachineRKN23QScxmlExecutableContent10InvokeInfoEPb',
        self._addressOf(parent), self._valueOf(invokeInfo),
        ctypes.addressof(ok),
    )
    return given, ok.value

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

  @overload(QScxmlStateMachine)
  @overload(NoneType)
  def __init__(
      self,
      parentStateMachine: Optional[QScxmlStateMachine],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlInvokableServicePrivate::QScxmlInvokableServicePrivate(
    QScxmlStateMachine *parentStateMachine)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableserviceprivate.html

    Parameters
    ----------

    parentStateMachine : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QScxmlInvokableServicePrivate::QScxmlInvokableServicePrivate(
    #      QScxmlStateMachine *parentStateMachine)
    self._noteCreation(QScxmlInvokableServicePrivate, lambda: Rituals.call(
        'ritual_ZN29QScxmlInvokableServicePrivateC1EP18QScxmlStateMachine',
        self._addressOf(parentStateMachine),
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

  @staticmethod
  def calculateData(*__, **_) -> Never:
    """
    Qt's 'QVariantMap
    QScxmlInvokableServicePrivate::calculateData(QScxmlStateMachine *parent,
    const QList<QScxmlExecutableContent::ParameterInfo> &parameters, const
    QList<QScxmlExecutableContent::StringId> &names, bool *ok) const': names
    'QList<QScxmlExecutableContent::ParameterInfo>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QScxmlInvokableServicePrivate.calculateData' has no cute function "
        "yet. Qt's 'QVariantMap "
        "QScxmlInvokableServicePrivate::calculateData(QScxmlStateMachine "
        "*parent, const QList<QScxmlExecutableContent::ParameterInfo> "
        "&parameters, const QList<QScxmlExecutableContent::StringId> "
        "&names, bool *ok) const': names "
        "'QList<QScxmlExecutableContent::ParameterInfo>', which has no cute "
        "class yet.")
