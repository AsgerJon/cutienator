"""
QFormDataPartBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qformdatabuilder.h, Qt 6.12.0. Changes made here are lost, save
#  '__kept_builder__', '_needBuilder', '_samePart', 'setBody',
#  'setBodyDevice', 'setHeaders', '__init__' and 'swap', written by hand on
#  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArrayView, QIODevice
  from . import QHttpHeaders
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QHttpHeaders = WAIT['QHttpHeaders']
  QIODevice = WAIT['QIODevice']


class QFormDataPartBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFormDataPartBuilder: a plain Python object standing
  in front of one C++ QFormDataPartBuilder.

  C++ hands a QFormDataPartBuilder around as a copy, so every C++
  QFormDataPartBuilder behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFormDataPartBuilder that has a ritual and that
  Python can call so far, 4 names in all: 'swap', 'setBody', 'setBodyDevice',
  'setHeaders'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFormDataPartBuilder::~QFormDataPartBuilder()': the destructor:
    Python removes its C++ QFormDataPartBuilder by it, and has no other use
    for it.

  What has no ritual
  ------------------

  5 of the 12 functions Qt declares: 4 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ QFormDataPartBuilder is created by 'QFormDataPartBuilder(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QFormDataPartBuilder back gives a copy the ritual
    made for Python, in a new cute QFormDataPartBuilder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFormDataPartBuilder'

  #  Qt's '~QFormDataPartBuilder()'. Naming it makes this a value class:
  #  Python owns every C++ QFormDataPartBuilder behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QFormDataPartBuilderD1Ev'

  #  The QFormDataBuilder this is a part of, which holds what is written
  #  here, or None. Written by hand on 2026-12-23 (the ledger's P247).
  __kept_builder__ = None

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _needBuilder(self) -> None:
    """
    Refuses to write where there is no form. Written by hand on 2026-12-23
    (the ledger's P247).

    Raises
    ------

    RuntimeError
      This is a part of no QFormDataBuilder, as 'QFormDataPartBuilder()'
      makes one: Qt writes through nothing.
    """
    if self.__kept_builder__ is None:
      info = """A QFormDataPartBuilder writes into the QFormDataBuilder whose
      'part(name)' gave it, and this one is of none."""
      raise RuntimeError(' '.join(info.split()))

  def _samePart(self, address: int) -> QFormDataPartBuilder:
    """Gives the cute object around what Qt gave back: this very part, of the
    same builder. Written by hand on 2026-12-23 (the ledger's P247)."""
    part = QFormDataPartBuilder._cuteOwning(address)
    part.__kept_builder__ = self.__kept_builder__
    return part

  @overload(QByteArrayView)
  @overload(QByteArrayView, str)
  @overload(QByteArrayView, str, str)
  def setBody(
      self,
      data: QByteArrayView,
      fileName: Optional[str] = None,
      mimeType: Optional[str] = None,
  ) -> QFormDataPartBuilder:
    """
    Calls Qt's 'QFormDataPartBuilder
    QFormDataPartBuilder::setBody(QByteArrayView data, QAnyStringView
    fileName, QAnyStringView mimeType)'.

    Qt's own words: https://doc.qt.io/qt-6/qformdatapartbuilder.html#setBody

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    fileName : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    mimeType : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    Returns
    -------

    QFormDataPartBuilder
      A new cute QFormDataPartBuilder around the copy Qt gave back. Python
      owns it.
    """
    #  QFormDataPartBuilder QFormDataPartBuilder::setBody(QByteArrayView
    #      data, QAnyStringView fileName, QAnyStringView mimeType)
    self._needBuilder()
    address = self.uglySide.call(
        'ritual_ZN20QFormDataPartBuilder7setBodyE14QByteArrayView14QAnyStri'
        'ngViewS1_',
        self._valueOf(data), fileName, mimeType,
    )
    return self._samePart(address)

  @overload(QIODevice)
  @overload(QIODevice, str)
  @overload(QIODevice, str, str)
  def setBodyDevice(
      self,
      body: QIODevice,
      fileName: Optional[str] = None,
      mimeType: Optional[str] = None,
  ) -> QFormDataPartBuilder:
    """
    Calls Qt's 'QFormDataPartBuilder
    QFormDataPartBuilder::setBodyDevice(QIODevice *body, QAnyStringView
    fileName, QAnyStringView mimeType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformdatapartbuilder.html#setBodyDevice

    Parameters
    ----------

    body : QIODevice
      Passed on as the address of its C++ object.

    fileName : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    mimeType : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    Returns
    -------

    QFormDataPartBuilder
      A new cute QFormDataPartBuilder around the copy Qt gave back. Python
      owns it.
    """
    #  QFormDataPartBuilder QFormDataPartBuilder::setBodyDevice(QIODevice
    #      *body, QAnyStringView fileName, QAnyStringView mimeType)
    self._needBuilder()
    address = self.uglySide.call(
        'ritual_ZN20QFormDataPartBuilder13setBodyDeviceEP9QIODevice14QAnySt'
        'ringViewS2_',
        self._addressOf(body), fileName, mimeType,
    )
    return self._samePart(address)

  @overload(QHttpHeaders)
  def setHeaders(self, headers: QHttpHeaders) -> QFormDataPartBuilder:
    """
    Calls Qt's 'QFormDataPartBuilder QFormDataPartBuilder::setHeaders(const
    QHttpHeaders &headers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformdatapartbuilder.html#setHeaders

    Parameters
    ----------

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    Returns
    -------

    QFormDataPartBuilder
      A new cute QFormDataPartBuilder around the copy Qt gave back. Python
      owns it.
    """
    #  QFormDataPartBuilder QFormDataPartBuilder::setHeaders(const
    #      QHttpHeaders &headers)
    self._needBuilder()
    address = self.uglySide.call(
        'ritual_ZN20QFormDataPartBuilder10setHeadersERK12QHttpHeaders',
        self._valueOf(headers),
    )
    return self._samePart(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFormDataPartBuilder:
    """
    Gives a new QFormDataPartBuilder made by Qt's copy constructor: a C++
    QFormDataPartBuilder of its own, which Python owns, holding what this one
    holds.
    """
    return QFormDataPartBuilder(self)

  def __deepcopy__(self, memo: dict) -> QFormDataPartBuilder:
    """As '__copy__': C++ copies a QFormDataPartBuilder whole."""
    return QFormDataPartBuilder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QFormDataPartBuilder::QFormDataPartBuilder()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qformdatapartbuilder.html#QFormDataPartBuilder
    """
    #  QFormDataPartBuilder::QFormDataPartBuilder()
    self._noteCreation(QFormDataPartBuilder, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN20QFormDataPartBuilderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFormDataPartBuilder) -> None:
    """
    Calls Qt's 'QFormDataPartBuilder::QFormDataPartBuilder(const
    QFormDataPartBuilder &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qformdatapartbuilder.html#QFormDataPartBuilder

    Parameters
    ----------

    other : QFormDataPartBuilder
      Passed on as a value: Qt reads the C++ QFormDataPartBuilder, which
      stays Python's own.
    """
    #  QFormDataPartBuilder::QFormDataPartBuilder(const QFormDataPartBuilder
    #      &other)
    self._noteCreation(QFormDataPartBuilder, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN20QFormDataPartBuilderC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()
    self.__kept_builder__ = other.__kept_builder__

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

  @overload(THIS)
  def swap(self, other: QFormDataPartBuilder) -> None:
    """
    Calls Qt's 'void QFormDataPartBuilder::swap(QFormDataPartBuilder
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qformdatapartbuilder.html#swap

    Parameters
    ----------

    other : QFormDataPartBuilder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QFormDataPartBuilder::swap(QFormDataPartBuilder &other)
    self.uglySide.call(
        'ritual_ZN20QFormDataPartBuilder4swapERS_', self._valueOf(other),
    )
    self.__kept_builder__, other.__kept_builder__ = (
        other.__kept_builder__, self.__kept_builder__)
