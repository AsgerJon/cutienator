"""
QGeoTiledMapReplyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeotiledmapreply_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoTiledMapReplyPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QGeoTiledMapReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QGeoTileSpec
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoTileSpec = WAIT['QGeoTileSpec']


class QGeoTiledMapReplyPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoTiledMapReplyPrivate: a plain Python object
  standing in front of one C++ QGeoTiledMapReplyPrivate.

  C++ hands a QGeoTiledMapReplyPrivate around as a copy, so every C++
  QGeoTiledMapReplyPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGeoTiledMapReplyPrivate yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QGeoTiledMapReplyPrivate that Python can read are attributes, 7 in all:
  'error', 'errorString', 'isFinished', 'isCached', 'spec', 'mapImageData',
  'mapImageFormat'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoTiledMapReplyPrivate::~QGeoTiledMapReplyPrivate()': the
    destructor: Python removes its C++ QGeoTiledMapReplyPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QGeoTiledMapReplyPrivate is created at the first use, not by
    'QGeoTiledMapReplyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoTiledMapReplyPrivate back gives a copy the ritual
    made for Python, in a new cute QGeoTiledMapReplyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoTiledMapReplyPrivate'

  #  What C++ makes a QGeoTiledMapReplyPrivate of, unasked, where a
  #  QGeoTiledMapReplyPrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QGeoTiledMapReplyPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QGeoTileSpec',)

  #  Qt's '~QGeoTiledMapReplyPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGeoTiledMapReplyPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QGeoTiledMapReplyPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoTiledMapReplyPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  error = Field()
  errorString = Field()
  isFinished = Field()
  isCached = Field()
  spec = Field()
  mapImageData = Field()
  mapImageFormat = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.GET
  def _getError(self) -> QGeoTiledMapReply.Error:
    """
    Reads Qt's data member 'QGeoTiledMapReply::Error
    QGeoTiledMapReplyPrivate::error'.
    """
    #  reads the data member QGeoTiledMapReply::Error
    #      QGeoTiledMapReplyPrivate::error
    return QGeoTiledMapReply.Error(self.uglySide.call(
        'ritual_get_24QGeoTiledMapReplyPrivate5error',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QGeoTiledMapReplyPrivate::errorString'.
    """
    #  reads the data member QString QGeoTiledMapReplyPrivate::errorString
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapReplyPrivate11errorString',
    )

  @isFinished.GET
  def _getIsFinished(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoTiledMapReplyPrivate::isFinished'.
    """
    #  reads the data member bool QGeoTiledMapReplyPrivate::isFinished
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapReplyPrivate10isFinished',
    )

  @isCached.GET
  def _getIsCached(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoTiledMapReplyPrivate::isCached'.
    """
    #  reads the data member bool QGeoTiledMapReplyPrivate::isCached
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapReplyPrivate8isCached',
    )

  @spec.GET
  def _getSpec(self) -> QGeoTileSpec:
    """
    Reads Qt's data member 'QGeoTileSpec QGeoTiledMapReplyPrivate::spec' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoTiledMapReplyPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QGeoTileSpec QGeoTiledMapReplyPrivate::spec
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapReplyPrivate4spec',
    )
    from . import QGeoTileSpec
    return QGeoTileSpec._cuteInside(address, self)

  @mapImageData.GET
  def _getMapImageData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QGeoTiledMapReplyPrivate::mapImageData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoTiledMapReplyPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QGeoTiledMapReplyPrivate::mapImageData
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapReplyPrivate12mapImageData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @mapImageFormat.GET
  def _getMapImageFormat(self) -> str:
    """
    Reads Qt's data member 'QString
    QGeoTiledMapReplyPrivate::mapImageFormat'.
    """
    #  reads the data member QString QGeoTiledMapReplyPrivate::mapImageFormat
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapReplyPrivate14mapImageFormat',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.SET
  def _setError(self, value: QGeoTiledMapReply.Error) -> None:
    """
    Writes Qt's data member 'QGeoTiledMapReply::Error
    QGeoTiledMapReplyPrivate::error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGeoTiledMapReply.Error):
      raise TypeException('error', value, QGeoTiledMapReply.Error)
    #  writes the data member QGeoTiledMapReply::Error
    #      QGeoTiledMapReplyPrivate::error
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapReplyPrivate5error', value.value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoTiledMapReplyPrivate::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QGeoTiledMapReplyPrivate::errorString
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapReplyPrivate11errorString', value,
    )

  @isFinished.SET
  def _setIsFinished(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoTiledMapReplyPrivate::isFinished'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isFinished', value, bool)
    #  writes the data member bool QGeoTiledMapReplyPrivate::isFinished
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapReplyPrivate10isFinished', value,
    )

  @isCached.SET
  def _setIsCached(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoTiledMapReplyPrivate::isCached'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isCached', value, bool)
    #  writes the data member bool QGeoTiledMapReplyPrivate::isCached
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapReplyPrivate8isCached', value,
    )

  @spec.SET
  def _setSpec(self, value: QGeoTileSpec) -> None:
    """
    Writes Qt's data member 'QGeoTileSpec QGeoTiledMapReplyPrivate::spec'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoTileSpec
    if not isinstance(value, QGeoTileSpec):
      raise TypeException('spec', value, QGeoTileSpec)
    #  writes the data member QGeoTileSpec QGeoTiledMapReplyPrivate::spec
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapReplyPrivate4spec', self._valueOf(value),
    )

  @mapImageData.SET
  def _setMapImageData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QGeoTiledMapReplyPrivate::mapImageData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('mapImageData', value, QByteArray)
    #  writes the data member QByteArray
    #      QGeoTiledMapReplyPrivate::mapImageData
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapReplyPrivate12mapImageData',
        self._valueOf(value),
    )

  @mapImageFormat.SET
  def _setMapImageFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoTiledMapReplyPrivate::mapImageFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('mapImageFormat', value, str)
    #  writes the data member QString
    #      QGeoTiledMapReplyPrivate::mapImageFormat
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapReplyPrivate14mapImageFormat', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoTiledMapReplyPrivate:
    """
    Gives a new QGeoTiledMapReplyPrivate made by Qt's copy constructor: a C++
    QGeoTiledMapReplyPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QGeoTiledMapReplyPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGeoTiledMapReplyPrivate:
    """As '__copy__': C++ copies a QGeoTiledMapReplyPrivate whole."""
    return QGeoTiledMapReplyPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QGeoTileSpec)
  def __init__(self, spec: QGeoTileSpec) -> None:
    """
    Notes what was given, for Qt's
    'QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(const QGeoTileSpec
    &spec)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapreplyprivate.html

    Parameters
    ----------

    spec : QGeoTileSpec
      Passed on as a value: Qt reads the C++ QGeoTileSpec, which stays
      Python's own.
    """
    #  QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(const QGeoTileSpec
    #      &spec)
    self._noteCreation(QGeoTiledMapReplyPrivate, lambda: Rituals.callFrom(
        'QtLocation',
        'ritual_ZN24QGeoTiledMapReplyPrivateC1ERK12QGeoTileSpec',
        self._valueOf(spec),
    ))

  @overload(QGeoTiledMapReply.Error, str)
  def __init__(
      self,
      error: QGeoTiledMapReply.Error,
      errorString: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(QGeoTiledMapReply::
    Error error, const QString &errorString)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapreplyprivate.html

    Parameters
    ----------

    error : QGeoTiledMapReply.Error
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(
    #      QGeoTiledMapReply::Error error, const QString &errorString)
    self._noteCreation(QGeoTiledMapReplyPrivate, lambda: Rituals.callFrom(
        'QtLocation',
        'ritual_ZN24QGeoTiledMapReplyPrivateC1EN17QGeoTiledMapReply5ErrorER'
        'K7QString',
        error.value, errorString,
    ))

  @overload(THIS)
  def __init__(self, other: QGeoTiledMapReplyPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(const
    QGeoTiledMapReplyPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapreplyprivate.html

    Parameters
    ----------

    other : QGeoTiledMapReplyPrivate
      Passed on as a value: Qt reads the C++ QGeoTiledMapReplyPrivate, which
      stays Python's own.
    """
    #  QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(const
    #      QGeoTiledMapReplyPrivate &other)
    self._noteCreation(QGeoTiledMapReplyPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN24QGeoTiledMapReplyPrivateC1ERKS_',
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
