"""
QScxmlInvokableServiceFactoryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlinvokableservice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlInvokableServiceFactoryPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import QScxmlExecutableContent


class QScxmlInvokableServiceFactoryPrivate(QObjectPrivate):
  """
  The cute side of Qt's QScxmlInvokableServiceFactoryPrivate: a plain Python
  object standing in front of one C++ QScxmlInvokableServiceFactoryPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QScxmlInvokableServiceFactoryPrivate is built on Qt's QObjectPrivate, and
  has everything that class has.

  What exists
  -----------

  No function of Qt's QScxmlInvokableServiceFactoryPrivate yet. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QScxmlInvokableServiceFactoryPrivate that Python can read are attributes, 3
  in all: 'invokeInfo', 'names', 'parameters'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QScxmlInvokableServiceFactoryPrivate is created at the first use,
    not by 'QScxmlInvokableServiceFactoryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlInvokableServiceFactoryPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlInvokableServiceFactoryPrivate'

  #  A C++ QScxmlInvokableServiceFactoryPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlInvokableServiceFactoryPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlInvokableServiceFactoryPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  invokeInfo = Field()
  names = Field()
  parameters = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @invokeInfo.GET
  def _getInvokeInfo(self) -> QScxmlExecutableContent.InvokeInfo:
    """
    Reads Qt's data member 'QScxmlExecutableContent::InvokeInfo
    QScxmlInvokableServiceFactoryPrivate::invokeInfo' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QScxmlInvokableServiceFactoryPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QScxmlExecutableContent::InvokeInfo
    #      QScxmlInvokableServiceFactoryPrivate::invokeInfo
    address = self.uglySide.call(
        'ritual_get_36QScxmlInvokableServiceFactoryPrivate10invokeInfo',
    )
    return QScxmlExecutableContent.InvokeInfo._cuteInside(address, self)

  @names.GET
  def _getNames(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<QScxmlExecutableContent::StringId>
    QScxmlInvokableServiceFactoryPrivate::names' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QScxmlInvokableServiceFactoryPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QScxmlExecutableContent::StringId>
    #      QScxmlInvokableServiceFactoryPrivate::names
    address = self.uglySide.call(
        'ritual_get_36QScxmlInvokableServiceFactoryPrivate5names',
    )
    return QList[int]._cuteInside(address, self)

  @parameters.GET
  def _getParameters(self) -> QList[QScxmlExecutableContent.ParameterInfo]:
    """
    Reads Qt's data member 'QList<QScxmlExecutableContent::ParameterInfo>
    QScxmlInvokableServiceFactoryPrivate::parameters' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QScxmlInvokableServiceFactoryPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QScxmlExecutableContent::ParameterInfo>
    #      QScxmlInvokableServiceFactoryPrivate::parameters
    address = self.uglySide.call(
        'ritual_get_36QScxmlInvokableServiceFactoryPrivate10parameters',
    )
    return QList[QScxmlExecutableContent.ParameterInfo]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @invokeInfo.SET
  def _setInvokeInfo(
      self,
      value: QScxmlExecutableContent.InvokeInfo,
  ) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::InvokeInfo
    QScxmlInvokableServiceFactoryPrivate::invokeInfo'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QScxmlExecutableContent.InvokeInfo):
      raise TypeException(
          'invokeInfo', value, QScxmlExecutableContent.InvokeInfo)
    #  writes the data member QScxmlExecutableContent::InvokeInfo
    #      QScxmlInvokableServiceFactoryPrivate::invokeInfo
    self.uglySide.call(
        'ritual_set_36QScxmlInvokableServiceFactoryPrivate10invokeInfo',
        self._valueOf(value),
    )

  @names.SET
  def _setNames(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<QScxmlExecutableContent::StringId>
    QScxmlInvokableServiceFactoryPrivate::names'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('names', value, QList[int])
    #  writes the data member QList<QScxmlExecutableContent::StringId>
    #      QScxmlInvokableServiceFactoryPrivate::names
    self.uglySide.call(
        'ritual_set_36QScxmlInvokableServiceFactoryPrivate5names',
        self._valueOf(value),
    )

  @parameters.SET
  def _setParameters(
      self,
      value: QList[QScxmlExecutableContent.ParameterInfo],
  ) -> None:
    """
    Writes Qt's data member 'QList<QScxmlExecutableContent::ParameterInfo>
    QScxmlInvokableServiceFactoryPrivate::parameters'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QScxmlExecutableContent.ParameterInfo](value)
    if not isinstance(value, QList[QScxmlExecutableContent.ParameterInfo]):
      raise TypeException(
          'parameters', value, QList[QScxmlExecutableContent.ParameterInfo])
    #  writes the data member QList<QScxmlExecutableContent::ParameterInfo>
    #      QScxmlInvokableServiceFactoryPrivate::parameters
    self.uglySide.call(
        'ritual_set_36QScxmlInvokableServiceFactoryPrivate10parameters',
        self._valueOf(value),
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

  @overload(
      WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']],
  )
  def __init__(
      self,
      invokeInfo: QScxmlExecutableContent.InvokeInfo,
      names: QList[int],
      parameters: QList[QScxmlExecutableContent.ParameterInfo],
  ) -> None:
    """
    Notes what was given, for Qt's 'QScxmlInvokableServiceFactoryPrivate::
    QScxmlInvokableServiceFactoryPrivate(const
    QScxmlExecutableContent::InvokeInfo &invokeInfo, const
    QList<QScxmlExecutableContent::StringId> &names, const
    QList<QScxmlExecutableContent::ParameterInfo> &parameters)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservicefactoryprivate.html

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
    """
    #  QScxmlInvokableServiceFactoryPrivate::
    #      QScxmlInvokableServiceFactoryPrivate(const
    #      QScxmlExecutableContent::InvokeInfo &invokeInfo, const
    #      QList<QScxmlExecutableContent::StringId> &names, const
    #      QList<QScxmlExecutableContent::ParameterInfo> &parameters)
    self._noteCreation(
        QScxmlInvokableServiceFactoryPrivate, lambda: Rituals.callFrom(
            'QtScxml',
            'ritual_ZN36QScxmlInvokableServiceFactoryPrivateC1ERKN23QScxmlE'
            'xecutableContent10InvokeInfoERK5QListIiERKS4_INS0_13ParameterI'
            'nfoEE',
            self._valueOf(invokeInfo), self._valueOf(names),
            self._valueOf(parameters),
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
