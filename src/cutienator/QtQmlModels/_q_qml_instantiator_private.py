"""
QQmlInstantiatorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlinstantiator_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlInstantiatorPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QQmlDelegateModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QQmlChangeSet, QQmlDelegateModelPointer, QQmlInstantiator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlChangeSet = WAIT['QQmlChangeSet']
  QQmlDelegateModelPointer = WAIT['QQmlDelegateModelPointer']
  QQmlInstantiator = WAIT['QQmlInstantiator']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlInstantiatorPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQmlInstantiatorPrivate: a plain Python object
  standing in front of one C++ QQmlInstantiatorPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQmlInstantiatorPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlInstantiatorPrivate that has a ritual and that
  Python can call so far, 9 names in all: 'q_func', 'clear', 'regenerate',
  '_q_createdItem', '_q_modelUpdated', 'modelObject', 'get', 'connectModel',
  'disconnectModel'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlInstantiatorPrivate that Python can read are
  attributes, 8 in all: 'model', 'delegate', 'requestedIndex',
  'componentComplete', 'active', 'async_', 'ownModel', 'delegateModelAccess';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlInstantiator *QQmlInstantiatorPrivate::q_func() const':
    takes in Python what 'QQmlInstantiator
    *QQmlInstantiatorPrivate::q_func()' takes.
  - Qt's 'const QQmlInstantiatorPrivate *QQmlInstantiatorPrivate::get(const
    QQmlInstantiator *instantiator)': takes in Python what
    'QQmlInstantiatorPrivate *QQmlInstantiatorPrivate::get(QQmlInstantiator
    *instantiator)' takes.
  - Qt's 'writes the data member QPointer<QQmlInstanceModel>
    QQmlInstantiatorPrivate::model': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlInstantiatorPrivate is created at the first use, not by
    'QQmlInstantiatorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlInstantiatorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlInstantiator)
  @overload(NoneType)
  def get(
      instantiator: Optional[QQmlInstantiator],
  ) -> Optional[QQmlInstantiatorPrivate]:
    """
    Calls Qt's 'QQmlInstantiatorPrivate
    *QQmlInstantiatorPrivate::get(QQmlInstantiator *instantiator)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinstantiatorprivate.html#get

    Parameters
    ----------

    instantiator : Optional[QQmlInstantiator]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlInstantiatorPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlInstantiatorPrivate *QQmlInstantiatorPrivate::get(QQmlInstantiator
    #      *instantiator)
    address = Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN23QQmlInstantiatorPrivate3getEP16QQmlInstantiator',
        CuteMixin._addressOf(instantiator),
    )
    return QQmlInstantiatorPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlInstantiatorPrivate'

  #  A C++ QQmlInstantiatorPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlInstantiatorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlInstantiatorPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  model = Field()
  delegate = Field()
  requestedIndex = Field()
  componentComplete = Field()
  active = Field()
  async_ = Field()
  ownModel = Field()
  delegateModelAccess = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.GET
  def _getModel(self) -> Optional[QQmlInstanceModel]:
    """
    Reads Qt's data member 'QPointer<QQmlInstanceModel>
    QQmlInstantiatorPrivate::model'.
    """
    #  reads the data member QPointer<QQmlInstanceModel>
    #      QQmlInstantiatorPrivate::model
    address = self.uglySide.call(
        'ritual_get_23QQmlInstantiatorPrivate5model',
    )
    from . import QQmlInstanceModel
    return QQmlInstanceModel._cuteAt(address)

  @delegate.GET
  def _getDelegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQmlInstantiatorPrivate::delegate'.
    """
    #  reads the data member QQmlComponent *
    #      QQmlInstantiatorPrivate::delegate
    address = self.uglySide.call(
        'ritual_get_23QQmlInstantiatorPrivate8delegate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @requestedIndex.GET
  def _getRequestedIndex(self) -> int:
    """
    Reads Qt's data member 'int QQmlInstantiatorPrivate::requestedIndex'.
    """
    #  reads the data member int QQmlInstantiatorPrivate::requestedIndex
    return self.uglySide.call(
        'ritual_get_23QQmlInstantiatorPrivate14requestedIndex',
    )

  @componentComplete.GET
  def _getComponentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlInstantiatorPrivate::componentComplete'.
    """
    #  reads the data member bool QQmlInstantiatorPrivate::componentComplete
    return self.uglySide.call(
        'ritual_get_23QQmlInstantiatorPrivate17componentComplete',
    )

  @active.GET
  def _getActive(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlInstantiatorPrivate::active'.
    """
    #  reads the data member bool QQmlInstantiatorPrivate::active
    return self.uglySide.call('ritual_get_23QQmlInstantiatorPrivate6active')

  @async_.GET
  def _getAsync_(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlInstantiatorPrivate::async'.
    """
    #  reads the data member bool QQmlInstantiatorPrivate::async
    return self.uglySide.call('ritual_get_23QQmlInstantiatorPrivate5async')

  @ownModel.GET
  def _getOwnModel(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlInstantiatorPrivate::ownModel'.
    """
    #  reads the data member bool QQmlInstantiatorPrivate::ownModel
    return self.uglySide.call(
        'ritual_get_23QQmlInstantiatorPrivate8ownModel',
    )

  @delegateModelAccess.GET
  def _getDelegateModelAccess(self) -> QQmlDelegateModel.DelegateModelAccess:
    """
    Reads Qt's data member 'QQmlDelegateModel::DelegateModelAccess
    QQmlInstantiatorPrivate::delegateModelAccess'.
    """
    #  reads the data member QQmlDelegateModel::DelegateModelAccess
    #      QQmlInstantiatorPrivate::delegateModelAccess
    return QQmlDelegateModel.DelegateModelAccess(self.uglySide.call(
        'ritual_get_23QQmlInstantiatorPrivate19delegateModelAccess',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @delegate.SET
  def _setDelegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQmlInstantiatorPrivate::delegate'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('delegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQmlInstantiatorPrivate::delegate
    self.uglySide.call(
        'ritual_set_23QQmlInstantiatorPrivate8delegate',
        self._addressOf(value),
    )

  @requestedIndex.SET
  def _setRequestedIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlInstantiatorPrivate::requestedIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('requestedIndex', value, int)
    #  writes the data member int QQmlInstantiatorPrivate::requestedIndex
    self.uglySide.call(
        'ritual_set_23QQmlInstantiatorPrivate14requestedIndex', value,
    )

  @componentComplete.SET
  def _setComponentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlInstantiatorPrivate::componentComplete'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('componentComplete', value, bool)
    #  writes the data member bool QQmlInstantiatorPrivate::componentComplete
    self.uglySide.call(
        'ritual_set_23QQmlInstantiatorPrivate17componentComplete', value,
    )

  @active.SET
  def _setActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlInstantiatorPrivate::active'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('active', value, bool)
    #  writes the data member bool QQmlInstantiatorPrivate::active
    self.uglySide.call('ritual_set_23QQmlInstantiatorPrivate6active', value)

  @async_.SET
  def _setAsync_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlInstantiatorPrivate::async'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('async_', value, bool)
    #  writes the data member bool QQmlInstantiatorPrivate::async
    self.uglySide.call('ritual_set_23QQmlInstantiatorPrivate5async', value)

  @ownModel.SET
  def _setOwnModel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlInstantiatorPrivate::ownModel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownModel', value, bool)
    #  writes the data member bool QQmlInstantiatorPrivate::ownModel
    self.uglySide.call(
        'ritual_set_23QQmlInstantiatorPrivate8ownModel', value,
    )

  @delegateModelAccess.SET
  def _setDelegateModelAccess(
      self,
      value: QQmlDelegateModel.DelegateModelAccess,
  ) -> None:
    """
    Writes Qt's data member 'QQmlDelegateModel::DelegateModelAccess
    QQmlInstantiatorPrivate::delegateModelAccess'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlDelegateModel.DelegateModelAccess):
      raise TypeException(
          'delegateModelAccess', value, QQmlDelegateModel.DelegateModelAccess)
    #  writes the data member QQmlDelegateModel::DelegateModelAccess
    #      QQmlInstantiatorPrivate::delegateModelAccess
    self.uglySide.call(
        'ritual_set_23QQmlInstantiatorPrivate19delegateModelAccess',
        value.value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlInstantiatorPrivate::QQmlInstantiatorPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiatorprivate.html
    """
    #  QQmlInstantiatorPrivate::QQmlInstantiatorPrivate()
    self._noteCreation(QQmlInstantiatorPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN23QQmlInstantiatorPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlInstantiator]:
    """
    Calls Qt's 'QQmlInstantiator *QQmlInstantiatorPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiatorprivate.html#q_func

    Returns
    -------

    Optional[QQmlInstantiator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlInstantiator *QQmlInstantiatorPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QQmlInstantiatorPrivate6q_funcEv',
    )
    from . import QQmlInstantiator
    return QQmlInstantiator._cuteAt(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void QQmlInstantiatorPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinstantiatorprivate.html#clear
    """
    #  void QQmlInstantiatorPrivate::clear()
    self.uglySide.call('ritual_ZN23QQmlInstantiatorPrivate5clearEv')

  def regenerate(self) -> None:
    """
    Calls Qt's 'void QQmlInstantiatorPrivate::regenerate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiatorprivate.html#regenerate
    """
    #  void QQmlInstantiatorPrivate::regenerate()
    self.uglySide.call('ritual_ZN23QQmlInstantiatorPrivate10regenerateEv')

  @overload(int, QObject)
  @overload(int, NoneType)
  def _q_createdItem(self, idx: int, item: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlInstantiatorPrivate::_q_createdItem(int a0, QObject
    *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiatorprivate.html#_q_createdItem

    Parameters
    ----------

    idx : int
      Passed on as it is.

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlInstantiatorPrivate::_q_createdItem(int a0, QObject *a1)
    self.uglySide.call(
        'ritual_ZN23QQmlInstantiatorPrivate14_q_createdItemEiP7QObject',
        idx, self._addressOf(item, 'QObject'),
    )

  @overload(QQmlChangeSet, bool)
  def _q_modelUpdated(self, changeSet: QQmlChangeSet, reset: bool) -> None:
    """
    Calls Qt's 'void QQmlInstantiatorPrivate::_q_modelUpdated(const
    QQmlChangeSet &a0, bool a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiatorprivate.html#_q_modelUpdated

    Parameters
    ----------

    changeSet : QQmlChangeSet
      Passed on as a value: Qt reads the C++ QQmlChangeSet, which stays
      Python's own.

    reset : bool
      Passed on as it is.
    """
    #  void QQmlInstantiatorPrivate::_q_modelUpdated(const QQmlChangeSet &a0,
    #      bool a1)
    self.uglySide.call(
        'ritual_ZN23QQmlInstantiatorPrivate15_q_modelUpdatedERK13QQmlChange'
        'Setb',
        self._valueOf(changeSet), reset,
    )

  @overload(int, bool)
  def modelObject(self, index: int, async_: bool) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlInstantiatorPrivate::modelObject(int index, bool
    async)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiatorprivate.html#modelObject

    Parameters
    ----------

    index : int
      Passed on as it is.

    async_ : bool
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlInstantiatorPrivate::modelObject(int index, bool async)
    address = self.uglySide.call(
        'ritual_ZN23QQmlInstantiatorPrivate11modelObjectEib', index, async_,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(QQmlInstantiator, QQmlDelegateModelPointer)
  @overload(QQmlInstantiator, NoneType)
  @overload(NoneType, QQmlDelegateModelPointer)
  @overload(NoneType, NoneType)
  def connectModel(
      self,
      q: Optional[QQmlInstantiator],
      model: Optional[QQmlDelegateModelPointer],
  ) -> None:
    """
    Calls Qt's 'void QQmlInstantiatorPrivate::connectModel(QQmlInstantiator
    *q, QQmlDelegateModelPointer *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiatorprivate.html#connectModel

    Parameters
    ----------

    q : Optional[QQmlInstantiator]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    model : Optional[QQmlDelegateModelPointer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlInstantiatorPrivate::connectModel(QQmlInstantiator *q,
    #      QQmlDelegateModelPointer *model)
    self.uglySide.call(
        'ritual_ZN23QQmlInstantiatorPrivate12connectModelEP16QQmlInstantiat'
        'orP24QQmlDelegateModelPointer',
        self._addressOf(q), self._addressOf(model),
    )

  @overload(QQmlInstantiator, QQmlDelegateModelPointer)
  @overload(QQmlInstantiator, NoneType)
  @overload(NoneType, QQmlDelegateModelPointer)
  @overload(NoneType, NoneType)
  def disconnectModel(
      self,
      q: Optional[QQmlInstantiator],
      model: Optional[QQmlDelegateModelPointer],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlInstantiatorPrivate::disconnectModel(QQmlInstantiator *q,
    QQmlDelegateModelPointer *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiatorprivate.html#disconnectModel

    Parameters
    ----------

    q : Optional[QQmlInstantiator]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    model : Optional[QQmlDelegateModelPointer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlInstantiatorPrivate::disconnectModel(QQmlInstantiator *q,
    #      QQmlDelegateModelPointer *model)
    self.uglySide.call(
        'ritual_ZN23QQmlInstantiatorPrivate15disconnectModelEP16QQmlInstant'
        'iatorP24QQmlDelegateModelPointer',
        self._addressOf(q), self._addressOf(model),
    )
