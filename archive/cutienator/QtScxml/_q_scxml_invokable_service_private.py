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
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QObjectPrivate
from . import QScxmlExecutableContent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QVariant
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
  that Python can call so far, 2 names in all: 'calculateId',
  'calculateData'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QScxmlInvokableServicePrivate that Python can read are
  attributes, 1 in all: 'parentStateMachine'; see the section 'NAMESPACE'.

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

  #  A C++ QScxmlInvokableServicePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlInvokableServicePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlInvokableServicePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  parentStateMachine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parentStateMachine.GET
  def _getParentStateMachine(self) -> Optional[QScxmlStateMachine]:
    """
    Reads Qt's data member 'QScxmlStateMachine *
    QScxmlInvokableServicePrivate::parentStateMachine'.
    """
    #  reads the data member QScxmlStateMachine *
    #      QScxmlInvokableServicePrivate::parentStateMachine
    address = self.uglySide.call(
        'ritual_get_29QScxmlInvokableServicePrivate18parentStateMachine',
    )
    from . import QScxmlStateMachine
    return QScxmlStateMachine._cuteAt(address)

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

  @overload(
      QScxmlStateMachine,
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']], QList[int],
  )
  @overload(
      NoneType, QList[WAIT['QScxmlExecutableContent.ParameterInfo']],
      QList[int],
  )
  def calculateData(
      self,
      parent: Optional[QScxmlStateMachine],
      parameters: QList[QScxmlExecutableContent.ParameterInfo],
      names: QList[int],
  ) -> Tuple[QMap[str, QVariant], bool]:
    """
    Calls Qt's 'QVariantMap
    QScxmlInvokableServicePrivate::calculateData(QScxmlStateMachine *parent,
    const QList<QScxmlExecutableContent::ParameterInfo> &parameters, const
    QList<QScxmlExecutableContent::StringId> &names, bool *ok) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableserviceprivate.html#calculateData

    Parameters
    ----------

    parent : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parameters : QList[QScxmlExecutableContent.ParameterInfo]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    names : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Tuple[QMap[str, QVariant], bool]
      A new cute map around the copy Qt gave back. Python owns it. Then what
      Qt left in 'ok'.
    """
    #  QVariantMap
    #      QScxmlInvokableServicePrivate::calculateData(QScxmlStateMachine
    #      *parent, const QList<QScxmlExecutableContent::ParameterInfo>
    #      &parameters, const QList<QScxmlExecutableContent::StringId>
    #      &names, bool *ok) const
    ok = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZNK29QScxmlInvokableServicePrivate13calculateDataEP18QScxml'
        'StateMachineRK5QListIN23QScxmlExecutableContent13ParameterInfoEERK'
        'S2_IiEPb',
        self._addressOf(parent), self._valueOf(parameters),
        self._valueOf(names), ctypes.addressof(ok),
    )
    from ..QtCore import QVariant
    given = QMap[str, QVariant]._cuteOwning(address)
    return given, ok.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parentStateMachine.SET
  def _setParentStateMachine(self, value: QScxmlStateMachine) -> None:
    """
    Writes Qt's data member 'QScxmlStateMachine *
    QScxmlInvokableServicePrivate::parentStateMachine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QScxmlStateMachine
    if not isinstance(value, (QScxmlStateMachine, NoneType)):
      raise TypeException(
          'parentStateMachine', value, QScxmlStateMachine, NoneType)
    #  writes the data member QScxmlStateMachine *
    #      QScxmlInvokableServicePrivate::parentStateMachine
    self.uglySide.call(
        'ritual_set_29QScxmlInvokableServicePrivate18parentStateMachine',
        self._addressOf(value),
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
    self._noteCreation(
        QScxmlInvokableServicePrivate, lambda: Rituals.callFrom(
            'QtScxml',
            'ritual_ZN29QScxmlInvokableServicePrivateC1EP18QScxmlStateMachi'
            'ne',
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
