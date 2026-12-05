"""
QCtfTraceMetadata binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qctf_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QCtfTraceMetadata to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCtfTracePointProvider
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCtfTracePointProvider = WAIT['QCtfTracePointProvider']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCtfTraceMetadata(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCtfTraceMetadata: a plain Python object standing in
  front of one C++ QCtfTraceMetadata.

  C++ hands a QCtfTraceMetadata around as a copy, so every C++
  QCtfTraceMetadata behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCtfTraceMetadata yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCtfTraceMetadata that
  Python can read are attributes, 3 in all: 'name', 'metadata', 'next'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCtfTraceMetadata::~QCtfTraceMetadata()': the destructor: Python
    removes its C++ QCtfTraceMetadata by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCtfTraceMetadata is created at the first use, not by
    'QCtfTraceMetadata(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCtfTraceMetadata back gives a copy the ritual made
    for Python, in a new cute QCtfTraceMetadata.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCtfTraceMetadata'

  #  Qt's '~QCtfTraceMetadata()'. Naming it makes this a value class: Python
  #  owns every C++ QCtfTraceMetadata behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QCtfTraceMetadataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCtfTraceMetadata, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  metadata = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QCtfTraceMetadata::name'.
    """
    #  reads the data member const QString QCtfTraceMetadata::name
    return self.uglySide.call('ritual_get_17QCtfTraceMetadata4name')

  @metadata.GET
  def _getMetadata(self) -> str:
    """
    Reads Qt's data member 'QString QCtfTraceMetadata::metadata'.
    """
    #  reads the data member const QString QCtfTraceMetadata::metadata
    return self.uglySide.call('ritual_get_17QCtfTraceMetadata8metadata')

  @next.GET
  def _getNext(self) -> Optional[QCtfTraceMetadata]:
    """
    Reads Qt's data member 'QCtfTraceMetadata * QCtfTraceMetadata::next'.
    """
    #  reads the data member QCtfTraceMetadata * QCtfTraceMetadata::next
    address = self.uglySide.call('ritual_get_17QCtfTraceMetadata4next')
    return QCtfTraceMetadata._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: QCtfTraceMetadata) -> None:
    """
    Writes Qt's data member 'QCtfTraceMetadata * QCtfTraceMetadata::next'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QCtfTraceMetadata, NoneType)):
      raise TypeException('next', value, QCtfTraceMetadata, NoneType)
    #  writes the data member QCtfTraceMetadata * QCtfTraceMetadata::next
    self.uglySide.call(
        'ritual_set_17QCtfTraceMetadata4next', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCtfTraceMetadata:
    """
    Gives a new QCtfTraceMetadata made by Qt's copy constructor: a C++
    QCtfTraceMetadata of its own, which Python owns, holding what this one
    holds.
    """
    return QCtfTraceMetadata(self)

  def __deepcopy__(self, memo: dict) -> QCtfTraceMetadata:
    """As '__copy__': C++ copies a QCtfTraceMetadata whole."""
    return QCtfTraceMetadata(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QCtfTracePointProvider, str, str)
  def __init__(
      self,
      provider: QCtfTracePointProvider,
      name: str,
      metadata: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCtfTraceMetadata::QCtfTraceMetadata(QCtfTracePointProvider &provider,
    const QString &name, const QString &metadata)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qctftracemetadata.html#QCtfTraceMetadata

    Parameters
    ----------

    provider : QCtfTracePointProvider
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    metadata : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QCtfTraceMetadata::QCtfTraceMetadata(QCtfTracePointProvider &provider,
    #      const QString &name, const QString &metadata)
    self._noteCreation(QCtfTraceMetadata, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN17QCtfTraceMetadataC1ER22QCtfTracePointProviderRK7QString'
        'S4_',
        self._addressOf(provider), name, metadata,
    ))

  @overload(THIS)
  def __init__(self, other: QCtfTraceMetadata) -> None:
    """
    Notes what was given, for Qt's
    'QCtfTraceMetadata::QCtfTraceMetadata(const QCtfTraceMetadata &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qctftracemetadata.html#QCtfTraceMetadata

    Parameters
    ----------

    other : QCtfTraceMetadata
      Passed on as a value: Qt reads the C++ QCtfTraceMetadata, which stays
      Python's own.
    """
    #  QCtfTraceMetadata::QCtfTraceMetadata(const QCtfTraceMetadata &other)
    self._noteCreation(QCtfTraceMetadata, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QCtfTraceMetadataC1ERKS_',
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
