"""
QSpiObjectReference binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSpiObjectReference to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtDBus import QDBusConnection, QDBusObjectPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusConnection = WAIT['QDBusConnection']
  QDBusObjectPath = WAIT['QDBusObjectPath']


class QSpiObjectReference(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSpiObjectReference: a plain Python object standing
  in front of one C++ QSpiObjectReference.

  C++ hands a QSpiObjectReference around as a copy, so every C++
  QSpiObjectReference behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSpiObjectReference yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSpiObjectReference that
  Python can read are attributes, 2 in all: 'service', 'path'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSpiObjectReference::~QSpiObjectReference()': the destructor:
    Python removes its C++ QSpiObjectReference by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QSpiObjectReference is created at the first use, not by
    'QSpiObjectReference(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSpiObjectReference back gives a copy the ritual made
    for Python, in a new cute QSpiObjectReference.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpiObjectReference'

  #  Qt's '~QSpiObjectReference()'. Naming it makes this a value class:
  #  Python owns every C++ QSpiObjectReference behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSpiObjectReferenceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpiObjectReference, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  service = Field()
  path = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @service.GET
  def _getService(self) -> str:
    """
    Reads Qt's data member 'QString QSpiObjectReference::service'.
    """
    #  reads the data member QString QSpiObjectReference::service
    return self.uglySide.call('ritual_get_19QSpiObjectReference7service')

  @path.GET
  def _getPath(self) -> QDBusObjectPath:
    """
    Reads Qt's data member 'QDBusObjectPath QSpiObjectReference::path' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSpiObjectReference. It keeps this object alive
    while it is held.
    """
    #  reads the data member QDBusObjectPath QSpiObjectReference::path
    address = self.uglySide.call('ritual_get_19QSpiObjectReference4path')
    from ..QtDBus import QDBusObjectPath
    return QDBusObjectPath._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @service.SET
  def _setService(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSpiObjectReference::service'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('service', value, str)
    #  writes the data member QString QSpiObjectReference::service
    self.uglySide.call('ritual_set_19QSpiObjectReference7service', value)

  @path.SET
  def _setPath(self, value: QDBusObjectPath) -> None:
    """
    Writes Qt's data member 'QDBusObjectPath QSpiObjectReference::path'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtDBus import QDBusObjectPath
    if not isinstance(value, QDBusObjectPath):
      raise TypeException('path', value, QDBusObjectPath)
    #  writes the data member QDBusObjectPath QSpiObjectReference::path
    self.uglySide.call(
        'ritual_set_19QSpiObjectReference4path', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSpiObjectReference:
    """
    Gives a new QSpiObjectReference made by Qt's copy constructor: a C++
    QSpiObjectReference of its own, which Python owns, holding what this one
    holds.
    """
    return QSpiObjectReference(self)

  def __deepcopy__(self, memo: dict) -> QSpiObjectReference:
    """As '__copy__': C++ copies a QSpiObjectReference whole."""
    return QSpiObjectReference(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDBusConnection, QDBusObjectPath)
  def __init__(
      self,
      connection: QDBusConnection,
      path: QDBusObjectPath,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSpiObjectReference::QSpiObjectReference(const QDBusConnection
    &connection, const QDBusObjectPath &path)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspiobjectreference.html#QSpiObjectReference

    Parameters
    ----------

    connection : QDBusConnection
      Passed on as a value: Qt reads the C++ QDBusConnection, which stays
      Python's own.

    path : QDBusObjectPath
      Passed on as a value: Qt reads the C++ QDBusObjectPath, which stays
      Python's own.
    """
    #  QSpiObjectReference::QSpiObjectReference(const QDBusConnection
    #      &connection, const QDBusObjectPath &path)
    self._noteCreation(QSpiObjectReference, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN19QSpiObjectReferenceC1ERK15QDBusConnectionRK15QDBusObjec'
        'tPath',
        self._valueOf(connection), self._valueOf(path),
    ))

  @overload(THIS)
  def __init__(self, other: QSpiObjectReference) -> None:
    """
    Notes what was given, for Qt's
    'QSpiObjectReference::QSpiObjectReference(const QSpiObjectReference
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspiobjectreference.html#QSpiObjectReference

    Parameters
    ----------

    other : QSpiObjectReference
      Passed on as a value: Qt reads the C++ QSpiObjectReference, which stays
      Python's own.
    """
    #  QSpiObjectReference::QSpiObjectReference(const QSpiObjectReference
    #      &other)
    self._noteCreation(QSpiObjectReference, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QSpiObjectReferenceC1ERKS_',
        self._valueOf(other),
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


#  Qt's 'QList<QSpiObjectReference>': the list of QSpiObjectReference, which
#  'QList[QSpiObjectReference]' gives. It is made here, so that there is one
#  as soon as there can be a QSpiObjectReference. Qt has a name of its own
#  for it.
QSpiObjectReferenceArray = QList.createSpecialization(
    QSpiObjectReference, 'value',
    name='QSpiObjectReferenceArray',
    make='ritual_list_make_QSpiObjectReference',
    add='ritual_list_add_QSpiObjectReference',
    size='ritual_list_size_QSpiObjectReference',
    at='ritual_list_at_QSpiObjectReference',
    drop='ritual_list_drop_QSpiObjectReference',
)
