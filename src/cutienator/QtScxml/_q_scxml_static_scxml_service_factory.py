"""
QScxmlStaticScxmlServiceFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/qscxmlinvokableservice.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QScxmlExecutableContent, QScxmlInvokableServiceFactory

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QScxmlInvokableService, QScxmlStateMachine
  from . import QScxmlStaticScxmlServiceFactoryPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']
  QScxmlStateMachine = WAIT['QScxmlStateMachine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlStaticScxmlServiceFactory(QScxmlInvokableServiceFactory):
  """
  The cute side of Qt's QScxmlStaticScxmlServiceFactory: a plain Python
  object standing in front of one C++ QScxmlStaticScxmlServiceFactory.

  It is built on the cute 'QScxmlInvokableServiceFactory', as Qt's
  QScxmlStaticScxmlServiceFactory is built on Qt's
  QScxmlInvokableServiceFactory, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QScxmlStaticScxmlServiceFactory that has a ritual
  and that Python can call so far, 4 names in all: 'metaObject', 'tr',
  'd_func', 'invoke'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QScxmlStaticScxmlServiceFactory::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QScxmlStaticScxmlServiceFactory::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QScxmlStaticScxmlServiceFactoryPrivate
    *QScxmlStaticScxmlServiceFactory::d_func() const': takes in Python what
    'QScxmlStaticScxmlServiceFactoryPrivate
    *QScxmlStaticScxmlServiceFactory::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QScxmlStaticScxmlServiceFactory is created at the first use, not
    by 'QScxmlStaticScxmlServiceFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlStaticScxmlServiceFactory.
  - Qt tells when it has removed the C++ QScxmlStaticScxmlServiceFactory.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QScxmlStaticScxmlServiceFactory::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstaticscxmlservicefactory.html#tr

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
    #  QString QScxmlStaticScxmlServiceFactory::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtScxml', 'ritual_ZN31QScxmlStaticScxmlServiceFactory2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlStaticScxmlServiceFactory'

  #  A C++ QScxmlStaticScxmlServiceFactory Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlStaticScxmlServiceFactory'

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
    *QScxmlStaticScxmlServiceFactory::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstaticscxmlservicefactory.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QScxmlStaticScxmlServiceFactory::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QScxmlStaticScxmlServiceFactory10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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
      QMetaObject, WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']],
  )
  @overload(
      NoneType, WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']],
  )
  @overload(
      QMetaObject, WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']], QObject,
  )
  @overload(
      QMetaObject, WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']], NoneType,
  )
  @overload(
      NoneType, WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']], QObject,
  )
  @overload(
      NoneType, WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']], NoneType,
  )
  def __init__(
      self,
      metaObject: Optional[QMetaObject],
      invokeInfo: QScxmlExecutableContent.InvokeInfo,
      nameList: QList[int],
      parameters: QList[QScxmlExecutableContent.ParameterInfo],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlStaticScxmlServiceFactory::QScxmlStaticScxmlServiceFactory(const
    QMetaObject *metaObject, const QScxmlExecutableContent::InvokeInfo
    &invokeInfo, const QList<QScxmlExecutableContent::StringId> &nameList,
    const QList<QScxmlExecutableContent::ParameterInfo> &parameters, QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstaticscxmlservicefactory.html

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    invokeInfo : QScxmlExecutableContent.InvokeInfo
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::InvokeInfo, which stays Python's own.

    nameList : QList[int]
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
    #  QScxmlStaticScxmlServiceFactory::QScxmlStaticScxmlServiceFactory(const
    #      QMetaObject *metaObject, const QScxmlExecutableContent::InvokeInfo
    #      &invokeInfo, const QList<QScxmlExecutableContent::StringId>
    #      &nameList, const QList<QScxmlExecutableContent::ParameterInfo>
    #      &parameters, QObject *parent)
    self._noteCreation(
        QScxmlStaticScxmlServiceFactory, lambda: Rituals.callFrom(
            'QtScxml',
            'ritual_ZN31QScxmlStaticScxmlServiceFactoryC1EPK11QMetaObjectRK'
            'N23QScxmlExecutableContent10InvokeInfoERK5QListIiERKS7_INS3_13'
            'ParameterInfoEEP7QObject',
            self._addressOf(metaObject, 'QMetaObject'),
            self._valueOf(invokeInfo), self._valueOf(nameList),
            self._valueOf(parameters), self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QScxmlStaticScxmlServiceFactoryPrivate]:
    """
    Calls Qt's 'QScxmlStaticScxmlServiceFactoryPrivate
    *QScxmlStaticScxmlServiceFactory::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstaticscxmlservicefactory.html#d_func

    Returns
    -------

    Optional[QScxmlStaticScxmlServiceFactoryPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlStaticScxmlServiceFactoryPrivate
    #      *QScxmlStaticScxmlServiceFactory::d_func()
    address = self.uglySide.call(
        'ritual_ZN31QScxmlStaticScxmlServiceFactory6d_funcEv',
    )
    from . import QScxmlStaticScxmlServiceFactoryPrivate
    return QScxmlStaticScxmlServiceFactoryPrivate._cuteAt(address)

  @overload(QScxmlStateMachine)
  @overload(NoneType)
  def invoke(
      self,
      parentStateMachine: Optional[QScxmlStateMachine],
  ) -> Optional[QScxmlInvokableService]:
    """
    Calls Qt's 'QScxmlInvokableService
    *QScxmlStaticScxmlServiceFactory::invoke(QScxmlStateMachine
    *parentStateMachine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstaticscxmlservicefactory.html#invoke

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
    #  QScxmlInvokableService
    #      *QScxmlStaticScxmlServiceFactory::invoke(QScxmlStateMachine
    #      *parentStateMachine)
    ritual = (
        'ritual_ZN31QScxmlStaticScxmlServiceFactory6invokeEP18QScxmlStateMa'
        'chine')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN31QScxmlStaticScxmlServiceFactory6invokeEP18QScxmlS'
          'tateMachine')
    address = self.uglySide.call(ritual, self._addressOf(parentStateMachine))
    from . import QScxmlInvokableService
    return QScxmlInvokableService._cuteAt(address)
