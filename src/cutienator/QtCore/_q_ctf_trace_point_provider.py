"""
QCtfTracePointProvider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qctf_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QCtfTracePointProvider to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCtfTracePointProvider(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCtfTracePointProvider: a plain Python object
  standing in front of one C++ QCtfTracePointProvider.

  C++ hands a QCtfTracePointProvider around as a copy, so every C++
  QCtfTracePointProvider behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCtfTracePointProvider yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QCtfTracePointProvider
  that Python can read are attributes, 2 in all: 'provider', 'metadata'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCtfTracePointProvider::~QCtfTracePointProvider()': the destructor:
    Python removes its C++ QCtfTracePointProvider by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QCtfTracePointProvider is created at the first use, not by
    'QCtfTracePointProvider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCtfTracePointProvider back gives a copy the ritual
    made for Python, in a new cute QCtfTracePointProvider.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCtfTracePointProvider'

  #  What C++ makes a QCtfTracePointProvider of, unasked, where a
  #  QCtfTracePointProvider is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QCtfTracePointProvider is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Qt's '~QCtfTracePointProvider()'. Naming it makes this a value class:
  #  Python owns every C++ QCtfTracePointProvider behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QCtfTracePointProviderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCtfTracePointProvider, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  provider = Field()
  metadata = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @provider.GET
  def _getProvider(self) -> str:
    """
    Reads Qt's data member 'QString QCtfTracePointProvider::provider'.
    """
    #  reads the data member const QString QCtfTracePointProvider::provider
    return self.uglySide.call('ritual_get_22QCtfTracePointProvider8provider')

  @metadata.GET
  def _getMetadata(self) -> Optional[QCtfTraceMetadata]:
    """
    Reads Qt's data member 'QCtfTraceMetadata *
    QCtfTracePointProvider::metadata'.
    """
    #  reads the data member QCtfTraceMetadata *
    #      QCtfTracePointProvider::metadata
    address = self.uglySide.call(
        'ritual_get_22QCtfTracePointProvider8metadata',
    )
    from . import QCtfTraceMetadata
    return QCtfTraceMetadata._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metadata.SET
  def _setMetadata(self, value: QCtfTraceMetadata) -> None:
    """
    Writes Qt's data member 'QCtfTraceMetadata *
    QCtfTracePointProvider::metadata'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCtfTraceMetadata
    if not isinstance(value, (QCtfTraceMetadata, NoneType)):
      raise TypeException('metadata', value, QCtfTraceMetadata, NoneType)
    #  writes the data member QCtfTraceMetadata *
    #      QCtfTracePointProvider::metadata
    self.uglySide.call(
        'ritual_set_22QCtfTracePointProvider8metadata',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCtfTracePointProvider:
    """
    Gives a new QCtfTracePointProvider made by Qt's copy constructor: a C++
    QCtfTracePointProvider of its own, which Python owns, holding what this
    one holds.
    """
    return QCtfTracePointProvider(self)

  def __deepcopy__(self, memo: dict) -> QCtfTracePointProvider:
    """As '__copy__': C++ copies a QCtfTracePointProvider whole."""
    return QCtfTracePointProvider(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, provider: str) -> None:
    """
    Notes what was given, for Qt's
    'QCtfTracePointProvider::QCtfTracePointProvider(const QString
    &provider)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qctftracepointprovider.html#QCtfTracePointProvider

    Parameters
    ----------

    provider : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QCtfTracePointProvider::QCtfTracePointProvider(const QString
    #      &provider)
    self._noteCreation(QCtfTracePointProvider, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QCtfTracePointProviderC1ERK7QString', provider,
    ))

  @overload(THIS)
  def __init__(self, other: QCtfTracePointProvider) -> None:
    """
    Notes what was given, for Qt's
    'QCtfTracePointProvider::QCtfTracePointProvider(const
    QCtfTracePointProvider &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qctftracepointprovider.html#QCtfTracePointProvider

    Parameters
    ----------

    other : QCtfTracePointProvider
      Passed on as a value: Qt reads the C++ QCtfTracePointProvider, which
      stays Python's own.
    """
    #  QCtfTracePointProvider::QCtfTracePointProvider(const
    #      QCtfTracePointProvider &other)
    self._noteCreation(QCtfTracePointProvider, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QCtfTracePointProviderC1ERKS_',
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
