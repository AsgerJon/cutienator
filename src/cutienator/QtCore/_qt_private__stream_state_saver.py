"""
QtPrivate::StreamStateSaver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qdatastream.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QDataStream

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class StreamStateSaver(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::StreamStateSaver: a plain Python object
  standing in front of one C++ QtPrivate::StreamStateSaver.

  What exists
  -----------

  No function of Qt's QtPrivate::StreamStateSaver yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QtPrivate::StreamStateSaver that Python can read are attributes, 2 in all:
  'stream', 'oldStatus'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::StreamStateSaver::~StreamStateSaver()': the destructor:
    Python never removes a C++ QtPrivate::StreamStateSaver.

  What has no ritual
  ------------------

  4 of the 6 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QtPrivate::StreamStateSaver is created at the first use, not by
    'QtPrivate::StreamStateSaver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtPrivate::StreamStateSaver.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::StreamStateSaver'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::StreamStateSaver, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  stream = Field()
  oldStatus = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stream.GET
  def _getStream(self) -> Optional[QDataStream]:
    """
    Reads Qt's data member 'QDataStream *
    QtPrivate::StreamStateSaver::stream'.
    """
    #  reads the data member QDataStream *
    #      QtPrivate::StreamStateSaver::stream
    address = self.uglySide.call(
        'ritual_get_9QtPrivate16StreamStateSaver6stream',
    )
    return QDataStream._cuteAt(address)

  @oldStatus.GET
  def _getOldStatus(self) -> QDataStream.Status:
    """
    Reads Qt's data member 'QDataStream::Status
    QtPrivate::StreamStateSaver::oldStatus'.
    """
    #  reads the data member QDataStream::Status
    #      QtPrivate::StreamStateSaver::oldStatus
    return QDataStream.Status(self.uglySide.call(
        'ritual_get_9QtPrivate16StreamStateSaver9oldStatus',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stream.SET
  def _setStream(self, value: QDataStream) -> None:
    """
    Writes Qt's data member 'QDataStream *
    QtPrivate::StreamStateSaver::stream'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QDataStream, NoneType)):
      raise TypeException('stream', value, QDataStream, NoneType)
    #  writes the data member QDataStream *
    #      QtPrivate::StreamStateSaver::stream
    self.uglySide.call(
        'ritual_set_9QtPrivate16StreamStateSaver6stream',
        self._addressOf(value),
    )

  @oldStatus.SET
  def _setOldStatus(self, value: QDataStream.Status) -> None:
    """
    Writes Qt's data member 'QDataStream::Status
    QtPrivate::StreamStateSaver::oldStatus'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDataStream.Status):
      raise TypeException('oldStatus', value, QDataStream.Status)
    #  writes the data member QDataStream::Status
    #      QtPrivate::StreamStateSaver::oldStatus
    self.uglySide.call(
        'ritual_set_9QtPrivate16StreamStateSaver9oldStatus', value.value,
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

  @overload(QDataStream)
  @overload(NoneType)
  def __init__(self, s: Optional[QDataStream]) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::StreamStateSaver::StreamStateSaver(QDataStream *s)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-streamstatesaver.html#StreamStateSaver

    Parameters
    ----------

    s : Optional[QDataStream]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QtPrivate::StreamStateSaver::StreamStateSaver(QDataStream *s)
    self._noteCreation(StreamStateSaver, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate16StreamStateSaverC1EP11QDataStream',
        self._addressOf(s),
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
