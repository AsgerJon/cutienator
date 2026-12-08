"""
QQDMIncubationTask binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQDMIncubationTask to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from ..QtQml import QQmlIncubator
from . import QQmlDelegateModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from . import QQmlDelegateModelItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlDelegateModelItem = WAIT['QQmlDelegateModelItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQDMIncubationTask(QQmlIncubator):
  """
  The cute side of Qt's QQDMIncubationTask: a plain Python object standing in
  front of one C++ QQDMIncubationTask.

  It is built on the cute 'QQmlIncubator', as Qt's QQDMIncubationTask is
  built on Qt's QQmlIncubator, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQDMIncubationTask that has a ritual and that Python
  can call so far, 3 names in all: 'initializeRequiredProperties',
  'statusChanged', 'setInitialState'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QQDMIncubationTask that Python can read are attributes, 3 in all:
  'incubating', 'vdm', 'proxiedObject'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QObject>
    QQDMIncubationTask::proxiedObject': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 leans on 'QQmlListCompositor.

  What to expect
  --------------

  - The C++ QQDMIncubationTask is created at the first use, not by
    'QQDMIncubationTask(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQDMIncubationTask.
  - Each name of Qt's QQDMIncubationTask that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQDMIncubationTask'

  #  A C++ QQDMIncubationTask Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQDMIncubationTask'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQDMIncubationTask, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  incubating = Field()
  vdm = Field()
  proxiedObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @incubating.GET
  def _getIncubating(self) -> Optional[QQmlDelegateModelItem]:
    """
    Reads Qt's data member 'QQmlDelegateModelItem *
    QQDMIncubationTask::incubating'.
    """
    #  reads the data member QQmlDelegateModelItem *
    #      QQDMIncubationTask::incubating
    address = self.uglySide.call(
        'ritual_get_18QQDMIncubationTask10incubating',
    )
    from . import QQmlDelegateModelItem
    return QQmlDelegateModelItem._cuteAt(address)

  @vdm.GET
  def _getVdm(self) -> Optional[QQmlDelegateModelPrivate]:
    """
    Reads Qt's data member 'QQmlDelegateModelPrivate *
    QQDMIncubationTask::vdm'.
    """
    #  reads the data member QQmlDelegateModelPrivate *
    #      QQDMIncubationTask::vdm
    address = self.uglySide.call('ritual_get_18QQDMIncubationTask3vdm')
    from . import QQmlDelegateModelPrivate
    return QQmlDelegateModelPrivate._cuteAt(address)

  @proxiedObject.GET
  def _getProxiedObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QQDMIncubationTask::proxiedObject'.
    """
    #  reads the data member QPointer<QObject>
    #      QQDMIncubationTask::proxiedObject
    address = self.uglySide.call(
        'ritual_get_18QQDMIncubationTask13proxiedObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @incubating.SET
  def _setIncubating(self, value: QQmlDelegateModelItem) -> None:
    """
    Writes Qt's data member 'QQmlDelegateModelItem *
    QQDMIncubationTask::incubating'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlDelegateModelItem
    if not isinstance(value, (QQmlDelegateModelItem, NoneType)):
      raise TypeException(
          'incubating', value, QQmlDelegateModelItem, NoneType)
    #  writes the data member QQmlDelegateModelItem *
    #      QQDMIncubationTask::incubating
    self.uglySide.call(
        'ritual_set_18QQDMIncubationTask10incubating',
        self._addressOf(value),
    )

  @vdm.SET
  def _setVdm(self, value: QQmlDelegateModelPrivate) -> None:
    """
    Writes Qt's data member 'QQmlDelegateModelPrivate *
    QQDMIncubationTask::vdm'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQmlDelegateModelPrivate
    if not isinstance(value, (QQmlDelegateModelPrivate, NoneType)):
      raise TypeException('vdm', value, QQmlDelegateModelPrivate, NoneType)
    #  writes the data member QQmlDelegateModelPrivate *
    #      QQDMIncubationTask::vdm
    self.uglySide.call(
        'ritual_set_18QQDMIncubationTask3vdm', self._addressOf(value),
    )

  @overload(QObject)
  @overload(NoneType)
  def setInitialState(self, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQDMIncubationTask::setInitialState(QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqdmincubationtask.html#setInitialState

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQDMIncubationTask::setInitialState(QObject *a0)
    ritual = 'ritual_ZN18QQDMIncubationTask15setInitialStateEP7QObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQDMIncubationTask15setInitialStateEP7QObject'
    self.uglySide.call(ritual, self._addressOf(o, 'QObject'))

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
    Qt's 'QQDMIncubationTask::QQDMIncubationTask(QQmlDelegateModelPrivate *l,
    IncubationMode mode)': leans on
    'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, int,
    QQmlListCompositor::Group, unsigned int,
    QList<QQmlListCompositor::Remove>*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQDMIncubationTask.__init__' has no cute function yet. Qt's "
        "'QQDMIncubationTask::QQDMIncubationTask(QQmlDelegateModelPrivate "
        "*l, IncubationMode mode)': leans on "
        "'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, "
        "int, QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Remove>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(
      QQmlDelegateModelItem, QObject, QQmlDelegateModel.DelegateModelAccess,
  )
  @overload(
      QQmlDelegateModelItem, NoneType, QQmlDelegateModel.DelegateModelAccess,
  )
  @overload(NoneType, QObject, QQmlDelegateModel.DelegateModelAccess)
  @overload(NoneType, NoneType, QQmlDelegateModel.DelegateModelAccess)
  def initializeRequiredProperties(
      self,
      modelItemToIncubate: Optional[QQmlDelegateModelItem],
      object: Optional[QObject],
      access: QQmlDelegateModel.DelegateModelAccess,
  ) -> None:
    """
    Calls Qt's 'void
    QQDMIncubationTask::initializeRequiredProperties(QQmlDelegateModelItem
    *modelItemToIncubate, QObject *object,
    QQmlDelegateModel::DelegateModelAccess access)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqdmincubationtask.html

    Parameters
    ----------

    modelItemToIncubate : Optional[QQmlDelegateModelItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    access : QQmlDelegateModel.DelegateModelAccess
      Passed on as its number.
    """
    #  void QQDMIncubationTask::initializeRequiredProperties(
    #      QQmlDelegateModelItem *modelItemToIncubate, QObject *object,
    #      QQmlDelegateModel::DelegateModelAccess access)
    self.uglySide.call(
        'ritual_ZN18QQDMIncubationTask28initializeRequiredPropertiesEP21QQm'
        'lDelegateModelItemP7QObjectN17QQmlDelegateModel19DelegateModelAcce'
        'ssE',
        self._addressOf(modelItemToIncubate), self._addressOf(object,
        'QObject'), access.value,
    )

  @overload(QQmlIncubator.Status)
  def statusChanged(self, status: QQmlIncubator.Status) -> None:
    """
    Calls Qt's 'void QQDMIncubationTask::statusChanged(Status a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqdmincubationtask.html#statusChanged

    Parameters
    ----------

    status : QQmlIncubator.Status
      Passed on as its number.
    """
    #  void QQDMIncubationTask::statusChanged(Status a0)
    self.uglySide.call(
        'ritual_ZN18QQDMIncubationTask13statusChangedEN13QQmlIncubator6Stat'
        'usE',
        status.value,
    )


#  Qt's 'QList<QQDMIncubationTask *>': the list of QQDMIncubationTask, which
#  'QList[QQDMIncubationTask]' gives. It is made here, so that there is one
#  as soon as there can be a QQDMIncubationTask.
QList.createSpecialization(
    QQDMIncubationTask, 'address',
    make='ritual_list_make_QQDMIncubationTask_ptr',
    add='ritual_list_add_QQDMIncubationTask_ptr',
    size='ritual_list_size_QQDMIncubationTask_ptr',
    at='ritual_list_at_QQDMIncubationTask_ptr',
    drop='ritual_list_drop_QQDMIncubationTask_ptr',
)
