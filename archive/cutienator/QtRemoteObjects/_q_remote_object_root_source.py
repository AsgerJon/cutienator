"""
QRemoteObjectRootSource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectsource_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectRootSource to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QHash, QMap
from . import QRemoteObjectSourceBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QRemoteObjectRootSource(QRemoteObjectSourceBase):
  """
  The cute side of Qt's QRemoteObjectRootSource: a plain Python object
  standing in front of one C++ QRemoteObjectRootSource.

  It is built on the cute 'QRemoteObjectSourceBase', as Qt's
  QRemoteObjectRootSource is built on Qt's QRemoteObjectSourceBase, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QRemoteObjectRootSource that has a ritual and that
  Python can call so far, 2 names in all: 'isRoot', 'name'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QRemoteObjectRootSource that Python can read
  are attributes, 1 in all: 'm_name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectRootSource::~QRemoteObjectRootSource()': the
    destructor: Python never removes a C++ QRemoteObjectRootSource.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 2 leans on 'QRemoteObjectPackets; 1 leans
  on 'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray const&)', which
  Qt's source does not mark for use from outside Qt and has no code for that
  could be taken.

  What to expect
  --------------

  - The C++ QRemoteObjectRootSource is created at the first use, not by
    'QRemoteObjectRootSource(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectRootSource.
  - Qt tells when it has removed the C++ QRemoteObjectRootSource. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QRemoteObjectRootSource that has no cute function yet,
    '__init__', 'addListener', 'removeListener', holds a function that raises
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
  __qt_class__ = 'QRemoteObjectRootSource'

  #  A C++ QRemoteObjectRootSource Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRemoteObjectRootSource'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectRootSource, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString QRemoteObjectRootSource::m_name'.
    """
    #  reads the data member QString QRemoteObjectRootSource::m_name
    return self.uglySide.call('ritual_get_23QRemoteObjectRootSource6m_name')

  def isRoot(self) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectRootSource::isRoot() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectrootsource.html#isRoot
    """
    #  bool QRemoteObjectRootSource::isRoot() const
    ritual = 'ritual_ZNK23QRemoteObjectRootSource6isRootEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QRemoteObjectRootSource6isRootEv'
    return self.uglySide.call(ritual)

  def name(self) -> str:
    """
    Calls Qt's 'QString QRemoteObjectRootSource::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectrootsource.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QRemoteObjectRootSource::name() const
    ritual = 'ritual_ZNK23QRemoteObjectRootSource4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QRemoteObjectRootSource4nameEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QRemoteObjectRootSource::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString QRemoteObjectRootSource::m_name
    self.uglySide.call('ritual_set_23QRemoteObjectRootSource6m_name', value)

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
    Qt's 'QRemoteObjectRootSource::QRemoteObjectRootSource(QObject *object,
    const SourceApiMap *a1, QObject *adapter, QRemoteObjectSourceIo
    *sourceIo)': leans on
    'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray const&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectRootSource.__init__' has no cute function yet. Qt's "
        "'QRemoteObjectRootSource::QRemoteObjectRootSource(QObject *object, "
        "const SourceApiMap *a1, QObject *adapter, QRemoteObjectSourceIo "
        "*sourceIo)': leans on "
        "'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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
  def addListener(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectRootSource::addListener(QtROIoDeviceBase *io,
    bool dynamic)': leans on
    'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectRootSource.addListener' has no cute function yet. "
        "Qt's 'void QRemoteObjectRootSource::addListener(QtROIoDeviceBase "
        "*io, bool dynamic)': leans on "
        "'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def removeListener(*__, **_) -> Never:
    """
    Qt's 'int QRemoteObjectRootSource::removeListener(QtROIoDeviceBase *io,
    bool shouldSendRemove)': leans on
    'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectRootSource.removeListener' has no cute function yet. "
        "Qt's 'int QRemoteObjectRootSource::removeListener(QtROIoDeviceBase "
        "*io, bool shouldSendRemove)': leans on "
        "'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")


#  Qt's 'QHash<QObject *, QRemoteObjectRootSource *>', which 'QHash[QObject,
#  QRemoteObjectRootSource]' gives. It is completed here, in the file of the
#  class whose rituals it has.
from ..QtCore import QObject
QHash.createSpecialization(
    QObject, QRemoteObjectRootSource, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_QObject_ptr_QRemoteObjectRootSource_ptr',
    put='ritual_map_put_QHash_QObject_ptr_QRemoteObjectRootSource_ptr',
    size='ritual_map_size_QHash_QObject_ptr_QRemoteObjectRootSource_ptr',
    key='ritual_map_key_QHash_QObject_ptr_QRemoteObjectRootSource_ptr',
    value='ritual_map_value_QHash_QObject_ptr_QRemoteObjectRootSource_ptr',
    has='ritual_map_has_QHash_QObject_ptr_QRemoteObjectRootSource_ptr',
    get='ritual_map_get_QHash_QObject_ptr_QRemoteObjectRootSource_ptr',
    drop='ritual_map_drop_QHash_QObject_ptr_QRemoteObjectRootSource_ptr',
)


#  Qt's 'QMap<QString, QRemoteObjectRootSource *>', which 'QMap[str,
#  QRemoteObjectRootSource]' gives. It is completed here, in the file of the
#  class whose rituals it has.
QMap.createSpecialization(
    str, QRemoteObjectRootSource, 'address',
    make='ritual_map_make_QMap_QString_QRemoteObjectRootSource_ptr',
    put='ritual_map_put_QMap_QString_QRemoteObjectRootSource_ptr',
    size='ritual_map_size_QMap_QString_QRemoteObjectRootSource_ptr',
    key='ritual_map_key_QMap_QString_QRemoteObjectRootSource_ptr',
    value='ritual_map_value_QMap_QString_QRemoteObjectRootSource_ptr',
    has='ritual_map_has_QMap_QString_QRemoteObjectRootSource_ptr',
    get='ritual_map_get_QMap_QString_QRemoteObjectRootSource_ptr',
    drop='ritual_map_drop_QMap_QString_QRemoteObjectRootSource_ptr',
)
