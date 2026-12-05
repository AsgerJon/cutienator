"""
QScxmlInvokableServiceFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/qscxmlinvokableservice.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QScxmlExecutableContent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QScxmlInvokableService, QScxmlInvokableServiceFactoryPrivate
  from . import QScxmlStateMachine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QScxmlInvokableServiceFactoryPrivate = WAIT['QScxmlInvokableServiceFactoryPrivate']
  QScxmlStateMachine = WAIT['QScxmlStateMachine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlInvokableServiceFactory(QObject):
  """
  The cute side of Qt's QScxmlInvokableServiceFactory: a plain Python object
  standing in front of one C++ QScxmlInvokableServiceFactory.

  It is built on the cute 'QObject', as Qt's QScxmlInvokableServiceFactory is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QScxmlInvokableServiceFactory that has a ritual and
  that Python can call so far, 7 names in all: 'metaObject', 'tr', 'd_func',
  'invoke', 'invokeInfo', 'parameters', 'names'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QScxmlInvokableServiceFactory::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QScxmlInvokableServiceFactory::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QScxmlInvokableServiceFactoryPrivate
    *QScxmlInvokableServiceFactory::d_func() const': takes in Python what
    'QScxmlInvokableServiceFactoryPrivate
    *QScxmlInvokableServiceFactory::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QScxmlInvokableServiceFactory is created at the first use, not by
    'QScxmlInvokableServiceFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlInvokableServiceFactory.
  - Qt tells when it has removed the C++ QScxmlInvokableServiceFactory. Every
    call on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QScxmlInvokableServiceFactory::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservicefactory.html#tr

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
    #  QString QScxmlInvokableServiceFactory::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtScxml', 'ritual_ZN29QScxmlInvokableServiceFactory2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlInvokableServiceFactory'

  #  A C++ QScxmlInvokableServiceFactory Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlInvokableServiceFactory'

  #  The functions Qt calls itself that QScxmlInvokableServiceFactory is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'invoke': (
          ('_ZN29QScxmlInvokableServiceFactory6invokeEP18QScxmlStateMachine',
           ('address', 'address', 'QtScxml:QScxmlInvokableService'),
           (
               ('address', 'address', 'QtScxml:QScxmlStateMachine'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QScxmlInvokableServiceFactory::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservicefactory.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QScxmlInvokableServiceFactory::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK29QScxmlInvokableServiceFactory10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def invokeInfo(self) -> QScxmlExecutableContent.InvokeInfo:
    """
    Calls Qt's 'const QScxmlExecutableContent::InvokeInfo
    &QScxmlInvokableServiceFactory::invokeInfo() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservicefactory.html#invokeInfo

    Returns
    -------

    QScxmlExecutableContent.InvokeInfo
      A new cute QScxmlExecutableContent::InvokeInfo around the copy Qt gave
      back. Python owns it.
    """
    #  const QScxmlExecutableContent::InvokeInfo
    #      &QScxmlInvokableServiceFactory::invokeInfo() const
    address = self.uglySide.call(
        'ritual_ZNK29QScxmlInvokableServiceFactory10invokeInfoEv',
    )
    return QScxmlExecutableContent.InvokeInfo._cuteOwning(address)

  def parameters(self) -> QList[QScxmlExecutableContent.ParameterInfo]:
    """
    Calls Qt's 'const QList<QScxmlExecutableContent::ParameterInfo>
    &QScxmlInvokableServiceFactory::parameters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservicefactory.html#parameters

    Returns
    -------

    QList[QScxmlExecutableContent.ParameterInfo]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QScxmlExecutableContent::ParameterInfo>
    #      &QScxmlInvokableServiceFactory::parameters() const
    address = self.uglySide.call(
        'ritual_ZNK29QScxmlInvokableServiceFactory10parametersEv',
    )
    return QList[QScxmlExecutableContent.ParameterInfo]._cuteOwning(address)

  def names(self) -> QList[int]:
    """
    Calls Qt's 'const QList<QScxmlExecutableContent::StringId>
    &QScxmlInvokableServiceFactory::names() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservicefactory.html#names

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QScxmlExecutableContent::StringId>
    #      &QScxmlInvokableServiceFactory::names() const
    address = self.uglySide.call(
        'ritual_ZNK29QScxmlInvokableServiceFactory5namesEv',
    )
    return QList[int]._cuteOwning(address)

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

  @overload(
      WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']],
  )
  @overload(
      WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']], QObject,
  )
  @overload(
      WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']], NoneType,
  )
  def __init__(
      self,
      invokeInfo: QScxmlExecutableContent.InvokeInfo,
      names: QList[int],
      parameters: QList[QScxmlExecutableContent.ParameterInfo],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlInvokableServiceFactory::QScxmlInvokableServiceFactory(const
    QScxmlExecutableContent::InvokeInfo &invokeInfo, const
    QList<QScxmlExecutableContent::StringId> &names, const
    QList<QScxmlExecutableContent::ParameterInfo> &parameters, QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservicefactory.html

    Parameters
    ----------

    invokeInfo : QScxmlExecutableContent.InvokeInfo
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::InvokeInfo, which stays Python's own.

    names : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    parameters : QList[QScxmlExecutableContent.ParameterInfo]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QScxmlInvokableServiceFactory::QScxmlInvokableServiceFactory(const
    #      QScxmlExecutableContent::InvokeInfo &invokeInfo, const
    #      QList<QScxmlExecutableContent::StringId> &names, const
    #      QList<QScxmlExecutableContent::ParameterInfo> &parameters, QObject
    #      *parent)
    self._noteCreation(
        QScxmlInvokableServiceFactory, lambda: Rituals.callFrom(
            'QtScxml',
            'ritual_ZN29QScxmlInvokableServiceFactoryC1ERKN23QScxmlExecutab'
            'leContent10InvokeInfoERK5QListIiERKS4_INS0_13ParameterInfoEEP7'
            'QObject',
            self._valueOf(invokeInfo), self._valueOf(names),
            self._valueOf(parameters), self._addressOf(parent, 'QObject'),
        ))

  @overload(QScxmlInvokableServiceFactoryPrivate, QObject)
  @overload(QScxmlInvokableServiceFactoryPrivate, NoneType)
  def __init__(
      self,
      dd: QScxmlInvokableServiceFactoryPrivate,
      parent: Optional[QObject],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlInvokableServiceFactory::QScxmlInvokableServiceFactory(
    QScxmlInvokableServiceFactoryPrivate &dd, QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservicefactory.html

    Parameters
    ----------

    dd : QScxmlInvokableServiceFactoryPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QScxmlInvokableServiceFactory::QScxmlInvokableServiceFactory(
    #      QScxmlInvokableServiceFactoryPrivate &dd, QObject *parent)
    self._noteCreation(
        QScxmlInvokableServiceFactory, lambda: Rituals.callFrom(
            'QtScxml',
            'ritual_ZN29QScxmlInvokableServiceFactoryC1ER36QScxmlInvokableS'
            'erviceFactoryPrivateP7QObject',
            self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QScxmlInvokableServiceFactoryPrivate]:
    """
    Calls Qt's 'QScxmlInvokableServiceFactoryPrivate
    *QScxmlInvokableServiceFactory::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservicefactory.html#d_func

    Returns
    -------

    Optional[QScxmlInvokableServiceFactoryPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlInvokableServiceFactoryPrivate
    #      *QScxmlInvokableServiceFactory::d_func()
    address = self.uglySide.call(
        'ritual_ZN29QScxmlInvokableServiceFactory6d_funcEv',
    )
    from . import QScxmlInvokableServiceFactoryPrivate
    return QScxmlInvokableServiceFactoryPrivate._cuteAt(address)

  @overload(QScxmlStateMachine)
  @overload(NoneType)
  @abstract
  def invoke(
      self,
      parentStateMachine: Optional[QScxmlStateMachine],
  ) -> Optional[QScxmlInvokableService]:
    """
    Qt's 'QScxmlInvokableService
    *QScxmlInvokableServiceFactory::invoke(QScxmlStateMachine
    *parentStateMachine)', an abstract method: a class built on
    QScxmlInvokableServiceFactory writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservicefactory.html#invoke

    Parameters
    ----------

    parentStateMachine : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QScxmlInvokableService]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
