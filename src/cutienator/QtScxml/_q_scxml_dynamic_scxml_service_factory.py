"""
QScxmlDynamicScxmlServiceFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/qscxmlinvokableservice.h, Qt 6.12.0. Changes made here are lost,
#  save 'invoke', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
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
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QScxmlStateMachine = WAIT['QScxmlStateMachine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlDynamicScxmlServiceFactory(QScxmlInvokableServiceFactory):
  """
  The cute side of Qt's QScxmlDynamicScxmlServiceFactory: a plain Python
  object standing in front of one C++ QScxmlDynamicScxmlServiceFactory.

  It is built on the cute 'QScxmlInvokableServiceFactory', as Qt's
  QScxmlDynamicScxmlServiceFactory is built on Qt's
  QScxmlInvokableServiceFactory, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QScxmlDynamicScxmlServiceFactory that has a ritual
  and that Python can call so far, 3 names in all: 'metaObject', 'tr',
  'invoke'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QScxmlDynamicScxmlServiceFactory::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QScxmlDynamicScxmlServiceFactory::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QScxmlDynamicScxmlServiceFactory is created by
    'QScxmlDynamicScxmlServiceFactory(...)' at once, as Qt watches it from
    then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QScxmlDynamicScxmlServiceFactory.
  - Qt tells when it has removed the C++ QScxmlDynamicScxmlServiceFactory.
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
    Calls Qt's 'QString QScxmlDynamicScxmlServiceFactory::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldynamicscxmlservicefactory.html#tr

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
    #  QString QScxmlDynamicScxmlServiceFactory::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtScxml', 'ritual_ZN32QScxmlDynamicScxmlServiceFactory2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlDynamicScxmlServiceFactory'

  #  A C++ QScxmlDynamicScxmlServiceFactory Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlDynamicScxmlServiceFactory'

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
    *QScxmlDynamicScxmlServiceFactory::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldynamicscxmlservicefactory.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QScxmlDynamicScxmlServiceFactory::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK32QScxmlDynamicScxmlServiceFactory10metaObjectEv',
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
    Calls Qt's
    'QScxmlDynamicScxmlServiceFactory::QScxmlDynamicScxmlServiceFactory(const
    QScxmlExecutableContent::InvokeInfo &invokeInfo, const
    QList<QScxmlExecutableContent::StringId> &names, const
    QList<QScxmlExecutableContent::ParameterInfo> &parameters, QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldynamicscxmlservicefactory.html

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
    #  QScxmlDynamicScxmlServiceFactory::
    #      QScxmlDynamicScxmlServiceFactory(const
    #      QScxmlExecutableContent::InvokeInfo &invokeInfo, const
    #      QList<QScxmlExecutableContent::StringId> &names, const
    #      QList<QScxmlExecutableContent::ParameterInfo> &parameters, QObject
    #      *parent)
    self._noteCreation(
        QScxmlDynamicScxmlServiceFactory, lambda: Rituals.callFrom(
            'QtScxml',
            'ritual_ZN32QScxmlDynamicScxmlServiceFactoryC1ERKN23QScxmlExecu'
            'tableContent10InvokeInfoERK5QListIiERKS4_INS0_13ParameterInfoE'
            'EP7QObject',
            self._valueOf(invokeInfo), self._valueOf(names),
            self._valueOf(parameters), self._addressOf(parent),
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

  @overload(QScxmlStateMachine)
  def invoke(
      self,
      parentStateMachine: QScxmlStateMachine,
  ) -> Optional[QScxmlInvokableService]:
    """
    Calls Qt's 'QScxmlInvokableService
    *QScxmlDynamicScxmlServiceFactory::invoke(QScxmlStateMachine
    *parentStateMachine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldynamicscxmlservicefactory.html#invoke

    Parameters
    ----------

    parentStateMachine : QScxmlStateMachine
      Passed on as the address of its C++ object.

    Returns
    -------

    Optional[QScxmlInvokableService]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlInvokableService
    #      *QScxmlDynamicScxmlServiceFactory::invoke(QScxmlStateMachine
    #      *parentStateMachine)
    if parentStateMachine.tableData() is None:
      #  Qt reads each without a look: by hand on 2026-12-23 (the ledger's
      #  P247).
      infoSpec = """%r has no table, so it is no parent for a service:
      'setTableData' gives it one."""
      raise RuntimeError(' '.join(
          (infoSpec % (parentStateMachine,)).split()))
    if parentStateMachine.loader() is None:
      infoSpec = """%r has no loader to load the document by: 'setLoader'
      gives it one."""
      raise RuntimeError(' '.join(
          (infoSpec % (parentStateMachine,)).split()))
    expr = QScxmlDynamicScxmlServiceFactory.invokeInfo(self).expr
    if expr != -1:
      model = parentStateMachine.dataModel()
      if model is None:
        infoSpec = """%r has no data model to evaluate by: 'setDataModel'
        gives it one."""
        raise RuntimeError(' '.join(
            (infoSpec % (parentStateMachine,)).split()))
      model._needEvaluator(expr)
    ritual = (
        'ritual_ZN32QScxmlDynamicScxmlServiceFactory6invokeEP18QScxmlStateM'
        'achine')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QScxmlDynamicScxmlServiceFactory6invokeEP18QScxml'
          'StateMachine')
    address = self.uglySide.call(ritual, self._addressOf(parentStateMachine))
    from . import QScxmlInvokableService
    return QScxmlInvokableService._cuteAt(address)
