"""
Qt3DCore::AspectTaskRunnable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/task_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means Qt3DCore::AspectTaskRunnable to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AspectTaskRunnable(Qt3DCore.RunnableInterface):
  """
  The cute side of Qt's Qt3DCore::AspectTaskRunnable: a plain Python object
  standing in front of one C++ Qt3DCore::AspectTaskRunnable.

  It is built on the cute 'Qt3DCore::RunnableInterface', as Qt's
  Qt3DCore::AspectTaskRunnable is built on Qt's Qt3DCore::RunnableInterface,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::AspectTaskRunnable that has a ritual and
  that Python can call so far, 8 names in all: 'isRequired', 'run',
  'setPooler', 'setReserved', 'reserved', 'id', 'setId', 'type'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::AspectTaskRunnable that Python can read are attributes, 7 in all:
  'm_job', 'm_dependers', 'm_dependerCount', 'm_service', 'm_pooler', 'm_id',
  'm_reserved'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::AspectTaskRunnable::~AspectTaskRunnable()': the
    destructor: Python never removes a C++ Qt3DCore::AspectTaskRunnable.
  - Qt's 'writes the data member QSharedPointer<QAspectJob>
    Qt3DCore::AspectTaskRunnable::m_job': a data member of a type Python has
    no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DCore::AspectTaskRunnable is created at the first use, not by
    'Qt3DCore::AspectTaskRunnable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::AspectTaskRunnable.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::AspectTaskRunnable'

  #  What C++ makes a Qt3DCore::AspectTaskRunnable of, unasked, where a
  #  Qt3DCore::AspectTaskRunnable is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a Qt3DCore::AspectTaskRunnable is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('Qt3DCore.QSystemInformationService',)

  #  A C++ Qt3DCore::AspectTaskRunnable Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_AspectTaskRunnable'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::AspectTaskRunnable, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_job = Field()
  m_dependers = Field()
  m_dependerCount = Field()
  m_service = Field()
  m_pooler = Field()
  m_id = Field()
  m_reserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_job.GET
  def _getM_job(self) -> Optional[Qt3DCore.QAspectJob]:
    """
    Reads Qt's data member 'QSharedPointer<Qt3DCore::QAspectJob>
    Qt3DCore::AspectTaskRunnable::m_job'.
    """
    #  reads the data member QSharedPointer<QAspectJob>
    #      Qt3DCore::AspectTaskRunnable::m_job
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore18AspectTaskRunnable5m_job',
    )
    return Qt3DCore.QAspectJob._cuteShared(
        address,
        'Qt3DCore',
        'Qt3DCore_AspectTaskRunnable__qsp_Qt3DCore_QAspectJob')

  @m_dependers.GET
  def _getM_dependers(self) -> QList[AspectTaskRunnable]:
    """
    Reads Qt's data member 'QList<Qt3DCore::AspectTaskRunnable *>
    Qt3DCore::AspectTaskRunnable::m_dependers' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::AspectTaskRunnable. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<AspectTaskRunnable *>
    #      Qt3DCore::AspectTaskRunnable::m_dependers
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore18AspectTaskRunnable11m_dependers',
    )
    return QList[AspectTaskRunnable]._cuteInside(address, self)

  @m_dependerCount.GET
  def _getM_dependerCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::AspectTaskRunnable::m_dependerCount'.
    """
    #  reads the data member int
    #      Qt3DCore::AspectTaskRunnable::m_dependerCount
    return self.uglySide.call(
        'ritual_get_8Qt3DCore18AspectTaskRunnable15m_dependerCount',
    )

  @m_service.GET
  def _getM_service(self) -> Optional[Qt3DCore.QSystemInformationService]:
    """
    Reads Qt's data member 'Qt3DCore::QSystemInformationService *
    Qt3DCore::AspectTaskRunnable::m_service'.
    """
    #  reads the data member QSystemInformationService *
    #      Qt3DCore::AspectTaskRunnable::m_service
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore18AspectTaskRunnable9m_service',
    )
    return Qt3DCore.QSystemInformationService._cuteAt(address)

  @m_pooler.GET
  def _getM_pooler(self) -> Optional[Qt3DCore.QThreadPooler]:
    """
    Reads Qt's data member 'Qt3DCore::QThreadPooler *
    Qt3DCore::AspectTaskRunnable::m_pooler'.
    """
    #  reads the data member QThreadPooler *
    #      Qt3DCore::AspectTaskRunnable::m_pooler
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore18AspectTaskRunnable8m_pooler',
    )
    return Qt3DCore.QThreadPooler._cuteAt(address)

  @m_id.GET
  def _getM_id(self) -> int:
    """
    Reads Qt's data member 'int Qt3DCore::AspectTaskRunnable::m_id'.
    """
    #  reads the data member int Qt3DCore::AspectTaskRunnable::m_id
    return self.uglySide.call(
        'ritual_get_8Qt3DCore18AspectTaskRunnable4m_id',
    )

  @m_reserved.GET
  def _getM_reserved(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DCore::AspectTaskRunnable::m_reserved'.
    """
    #  reads the data member bool Qt3DCore::AspectTaskRunnable::m_reserved
    return self.uglySide.call(
        'ritual_get_8Qt3DCore18AspectTaskRunnable10m_reserved',
    )

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::AspectTaskRunnable::isRequired() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-aspecttaskrunnable.html#isRequired
    """
    #  bool Qt3DCore::AspectTaskRunnable::isRequired() const
    ritual = 'ritual_ZNK8Qt3DCore18AspectTaskRunnable10isRequiredEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8Qt3DCore18AspectTaskRunnable10isRequiredEv'
    return self.uglySide.call(ritual)

  def type(self) -> Qt3DCore.RunnableInterface.RunnableType:
    """
    Calls Qt's 'RunnableType Qt3DCore::AspectTaskRunnable::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-aspecttaskrunnable.html#type

    Returns
    -------

    Qt3DCore.RunnableInterface.RunnableType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DCore.RunnableInterface.RunnableType(number)' gives.
    """
    #  RunnableType Qt3DCore::AspectTaskRunnable::type() const
    ritual = 'ritual_ZNK8Qt3DCore18AspectTaskRunnable4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8Qt3DCore18AspectTaskRunnable4typeEv'
    return Qt3DCore.RunnableInterface.RunnableType(self.uglySide.call(
        ritual,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dependers.SET
  def _setM_dependers(self, value: QList[AspectTaskRunnable]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::AspectTaskRunnable *>
    Qt3DCore::AspectTaskRunnable::m_dependers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[AspectTaskRunnable](value)
    if not isinstance(value, QList[AspectTaskRunnable]):
      raise TypeException('m_dependers', value, QList[AspectTaskRunnable])
    #  writes the data member QList<AspectTaskRunnable *>
    #      Qt3DCore::AspectTaskRunnable::m_dependers
    self.uglySide.call(
        'ritual_set_8Qt3DCore18AspectTaskRunnable11m_dependers',
        self._valueOf(value),
    )

  @m_dependerCount.SET
  def _setM_dependerCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::AspectTaskRunnable::m_dependerCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dependerCount', value, int)
    #  writes the data member int
    #      Qt3DCore::AspectTaskRunnable::m_dependerCount
    self.uglySide.call(
        'ritual_set_8Qt3DCore18AspectTaskRunnable15m_dependerCount', value,
    )

  @m_service.SET
  def _setM_service(self, value: Qt3DCore.QSystemInformationService) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QSystemInformationService *
    Qt3DCore::AspectTaskRunnable::m_service'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QSystemInformationService, NoneType)):
      raise TypeException(
          'm_service', value, Qt3DCore.QSystemInformationService, NoneType)
    #  writes the data member QSystemInformationService *
    #      Qt3DCore::AspectTaskRunnable::m_service
    self.uglySide.call(
        'ritual_set_8Qt3DCore18AspectTaskRunnable9m_service',
        self._addressOf(value),
    )

  @m_pooler.SET
  def _setM_pooler(self, value: Qt3DCore.QThreadPooler) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QThreadPooler *
    Qt3DCore::AspectTaskRunnable::m_pooler'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QThreadPooler, NoneType)):
      raise TypeException(
          'm_pooler', value, Qt3DCore.QThreadPooler, NoneType)
    #  writes the data member QThreadPooler *
    #      Qt3DCore::AspectTaskRunnable::m_pooler
    self.uglySide.call(
        'ritual_set_8Qt3DCore18AspectTaskRunnable8m_pooler',
        self._addressOf(value),
    )

  @m_id.SET
  def _setM_id(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DCore::AspectTaskRunnable::m_id'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_id', value, int)
    #  writes the data member int Qt3DCore::AspectTaskRunnable::m_id
    self.uglySide.call(
        'ritual_set_8Qt3DCore18AspectTaskRunnable4m_id', value,
    )

  @m_reserved.SET
  def _setM_reserved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DCore::AspectTaskRunnable::m_reserved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reserved', value, bool)
    #  writes the data member bool Qt3DCore::AspectTaskRunnable::m_reserved
    self.uglySide.call(
        'ritual_set_8Qt3DCore18AspectTaskRunnable10m_reserved', value,
    )

  @overload(WAIT['Qt3DCore.QThreadPooler'])
  @overload(NoneType)
  def setPooler(self, pooler: Optional[Qt3DCore.QThreadPooler]) -> None:
    """
    Calls Qt's 'void Qt3DCore::AspectTaskRunnable::setPooler(QThreadPooler
    *pooler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-aspecttaskrunnable.html#setPooler

    Parameters
    ----------

    pooler : Optional[Qt3DCore.QThreadPooler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::AspectTaskRunnable::setPooler(QThreadPooler *pooler)
    ritual = (
        'ritual_ZN8Qt3DCore18AspectTaskRunnable9setPoolerEPNS_13QThreadPool'
        'erE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8Qt3DCore18AspectTaskRunnable9setPoolerEPNS_13QThre'
          'adPoolerE')
    self.uglySide.call(ritual, self._addressOf(pooler))

  @overload(bool)
  def setReserved(self, reserved: bool) -> None:
    """
    Calls Qt's 'void Qt3DCore::AspectTaskRunnable::setReserved(bool
    reserved)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-aspecttaskrunnable.html#setReserved

    Parameters
    ----------

    reserved : bool
      Passed on as it is.
    """
    #  void Qt3DCore::AspectTaskRunnable::setReserved(bool reserved)
    ritual = 'ritual_ZN8Qt3DCore18AspectTaskRunnable11setReservedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore18AspectTaskRunnable11setReservedEb'
    self.uglySide.call(ritual, reserved)

  @overload(int)
  def setId(self, id: int) -> None:
    """
    Calls Qt's 'void Qt3DCore::AspectTaskRunnable::setId(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-aspecttaskrunnable.html#setId

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void Qt3DCore::AspectTaskRunnable::setId(int id)
    ritual = 'ritual_ZN8Qt3DCore18AspectTaskRunnable5setIdEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore18AspectTaskRunnable5setIdEi'
    self.uglySide.call(ritual, id)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DCore.QSystemInformationService'])
  @overload(NoneType)
  def __init__(
      self,
      service: Optional[Qt3DCore.QSystemInformationService],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::AspectTaskRunnable::AspectTaskRunnable(
    QSystemInformationService *service)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-aspecttaskrunnable.html

    Parameters
    ----------

    service : Optional[Qt3DCore.QSystemInformationService]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DCore::AspectTaskRunnable::AspectTaskRunnable(
    #      QSystemInformationService *service)
    self._noteCreation(AspectTaskRunnable, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore18AspectTaskRunnableC1EPNS_25QSystemInformationS'
        'erviceE',
        self._addressOf(service),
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

  def run(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::AspectTaskRunnable::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-aspecttaskrunnable.html#run
    """
    #  void Qt3DCore::AspectTaskRunnable::run()
    ritual = 'ritual_ZN8Qt3DCore18AspectTaskRunnable3runEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore18AspectTaskRunnable3runEv'
    self.uglySide.call(ritual)

  def reserved(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::AspectTaskRunnable::reserved()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-aspecttaskrunnable.html#reserved
    """
    #  bool Qt3DCore::AspectTaskRunnable::reserved()
    ritual = 'ritual_ZN8Qt3DCore18AspectTaskRunnable8reservedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore18AspectTaskRunnable8reservedEv'
    return self.uglySide.call(ritual)

  def id(self) -> int:
    """
    Calls Qt's 'int Qt3DCore::AspectTaskRunnable::id()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-aspecttaskrunnable.html#id
    """
    #  int Qt3DCore::AspectTaskRunnable::id()
    ritual = 'ritual_ZN8Qt3DCore18AspectTaskRunnable2idEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore18AspectTaskRunnable2idEv'
    return self.uglySide.call(ritual)


#  Qt's 'QList<Qt3DCore::AspectTaskRunnable *>': the list of
#  Qt3DCore::AspectTaskRunnable, which 'QList[AspectTaskRunnable]' gives. It
#  is made here, so that there is one as soon as there can be a
#  Qt3DCore::AspectTaskRunnable.
QList.createSpecialization(
    AspectTaskRunnable, 'address',
    make='ritual_list_make_Qt3DCore__AspectTaskRunnable_ptr',
    add='ritual_list_add_Qt3DCore__AspectTaskRunnable_ptr',
    size='ritual_list_size_Qt3DCore__AspectTaskRunnable_ptr',
    at='ritual_list_at_Qt3DCore__AspectTaskRunnable_ptr',
    drop='ritual_list_drop_Qt3DCore__AspectTaskRunnable_ptr',
)
