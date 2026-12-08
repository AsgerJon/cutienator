"""
QGlyphLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QGlyphLayout to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QFixed

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGlyphLayout(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGlyphLayout: a plain Python object standing in front
  of one C++ QGlyphLayout.

  C++ hands a QGlyphLayout around as a copy, so every C++ QGlyphLayout behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGlyphLayout that has a ritual and that Python can
  call so far, 6 names in all: 'mid', 'effectiveAdvance', 'clear', 'data',
  'copy', 'grow'. It can be made from Python, in 3 ways; see '__init__'. The
  data members of Qt's QGlyphLayout that Python can read are attributes, 5 in
  all: 'offsets', 'advances', 'justifications', 'attributes', 'numGlyphs';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGlyphLayout::~QGlyphLayout()': the destructor: Python removes its
    C++ QGlyphLayout by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGlyphLayout is created at the first use, not by
    'QGlyphLayout(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGlyphLayout back gives a copy the ritual made for
    Python, in a new cute QGlyphLayout.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGlyphLayout'

  #  Qt's '~QGlyphLayout()'. Naming it makes this a value class: Python owns
  #  every C++ QGlyphLayout behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QGlyphLayoutD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGlyphLayout, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  offsets = Field()
  advances = Field()
  justifications = Field()
  attributes = Field()
  numGlyphs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offsets.GET
  def _getOffsets(self) -> Optional[QFixedPoint]:
    """
    Reads Qt's data member 'QFixedPoint * QGlyphLayout::offsets'.
    """
    #  reads the data member QFixedPoint * QGlyphLayout::offsets
    address = self._callAs(
        'QGlyphLayout', 'ritual_get_12QGlyphLayout7offsets',
    )
    from . import QFixedPoint
    return QFixedPoint._cuteAt(address)

  @advances.GET
  def _getAdvances(self) -> Optional[QFixed]:
    """
    Reads Qt's data member 'QFixed * QGlyphLayout::advances'.
    """
    #  reads the data member QFixed * QGlyphLayout::advances
    address = self._callAs(
        'QGlyphLayout', 'ritual_get_12QGlyphLayout8advances',
    )
    from . import QFixed
    return QFixed._cuteAt(address)

  @justifications.GET
  def _getJustifications(self) -> Optional[QGlyphJustification]:
    """
    Reads Qt's data member 'QGlyphJustification *
    QGlyphLayout::justifications'.
    """
    #  reads the data member QGlyphJustification *
    #      QGlyphLayout::justifications
    address = self._callAs(
        'QGlyphLayout', 'ritual_get_12QGlyphLayout14justifications',
    )
    from . import QGlyphJustification
    return QGlyphJustification._cuteAt(address)

  @attributes.GET
  def _getAttributes(self) -> Optional[QGlyphAttributes]:
    """
    Reads Qt's data member 'QGlyphAttributes * QGlyphLayout::attributes'.
    """
    #  reads the data member QGlyphAttributes * QGlyphLayout::attributes
    address = self._callAs(
        'QGlyphLayout', 'ritual_get_12QGlyphLayout10attributes',
    )
    from . import QGlyphAttributes
    return QGlyphAttributes._cuteAt(address)

  @numGlyphs.GET
  def _getNumGlyphs(self) -> int:
    """
    Reads Qt's data member 'int QGlyphLayout::numGlyphs'.
    """
    #  reads the data member int QGlyphLayout::numGlyphs
    return self._callAs(
        'QGlyphLayout', 'ritual_get_12QGlyphLayout9numGlyphs',
    )

  @overload(int)
  @overload(int, int)
  def mid(self, position: int, n: int = -1) -> QGlyphLayout:
    """
    Calls Qt's 'QGlyphLayout QGlyphLayout::mid(int position, int n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphlayout.html#mid

    Parameters
    ----------

    position : int
      Passed on as it is.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QGlyphLayout
      A new cute QGlyphLayout around the copy Qt gave back. Python owns it.
    """
    #  QGlyphLayout QGlyphLayout::mid(int position, int n) const
    address = self._callAs(
        'QGlyphLayout', 'ritual_ZNK12QGlyphLayout3midEii', position, n,
    )
    return QGlyphLayout._cuteOwning(address)

  @overload(int)
  def effectiveAdvance(self, item: int) -> QFixed:
    """
    Calls Qt's 'QFixed QGlyphLayout::effectiveAdvance(int item) const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphlayout.html#effectiveAdvance

    Parameters
    ----------

    item : int
      Passed on as it is.

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QGlyphLayout::effectiveAdvance(int item) const
    address = self._callAs(
        'QGlyphLayout', 'ritual_ZNK12QGlyphLayout16effectiveAdvanceEi', item,
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offsets.SET
  def _setOffsets(self, value: QFixedPoint) -> None:
    """
    Writes Qt's data member 'QFixedPoint * QGlyphLayout::offsets'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QFixedPoint
    if not isinstance(value, (QFixedPoint, NoneType)):
      raise TypeException('offsets', value, QFixedPoint, NoneType)
    #  writes the data member QFixedPoint * QGlyphLayout::offsets
    self._callAs(
        'QGlyphLayout', 'ritual_set_12QGlyphLayout7offsets',
        self._addressOf(value),
    )

  @advances.SET
  def _setAdvances(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed * QGlyphLayout::advances'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, (QFixed, NoneType)):
      raise TypeException('advances', value, QFixed, NoneType)
    #  writes the data member QFixed * QGlyphLayout::advances
    self._callAs(
        'QGlyphLayout', 'ritual_set_12QGlyphLayout8advances',
        self._addressOf(value),
    )

  @justifications.SET
  def _setJustifications(self, value: QGlyphJustification) -> None:
    """
    Writes Qt's data member 'QGlyphJustification *
    QGlyphLayout::justifications'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGlyphJustification
    if not isinstance(value, (QGlyphJustification, NoneType)):
      raise TypeException(
          'justifications', value, QGlyphJustification, NoneType)
    #  writes the data member QGlyphJustification *
    #      QGlyphLayout::justifications
    self._callAs(
        'QGlyphLayout', 'ritual_set_12QGlyphLayout14justifications',
        self._addressOf(value),
    )

  @attributes.SET
  def _setAttributes(self, value: QGlyphAttributes) -> None:
    """
    Writes Qt's data member 'QGlyphAttributes * QGlyphLayout::attributes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGlyphAttributes
    if not isinstance(value, (QGlyphAttributes, NoneType)):
      raise TypeException('attributes', value, QGlyphAttributes, NoneType)
    #  writes the data member QGlyphAttributes * QGlyphLayout::attributes
    self._callAs(
        'QGlyphLayout', 'ritual_set_12QGlyphLayout10attributes',
        self._addressOf(value),
    )

  @numGlyphs.SET
  def _setNumGlyphs(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGlyphLayout::numGlyphs'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numGlyphs', value, int)
    #  writes the data member int QGlyphLayout::numGlyphs
    self._callAs(
        'QGlyphLayout', 'ritual_set_12QGlyphLayout9numGlyphs', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGlyphLayout:
    """
    Gives a new QGlyphLayout made by Qt's copy constructor: a C++
    QGlyphLayout of its own, which Python owns, holding what this one holds.
    """
    return QGlyphLayout(self)

  def __deepcopy__(self, memo: dict) -> QGlyphLayout:
    """As '__copy__': C++ copies a QGlyphLayout whole."""
    return QGlyphLayout(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QGlyphLayout::QGlyphLayout()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qglyphlayout.html#QGlyphLayout
    """
    #  QGlyphLayout::QGlyphLayout()
    self._noteCreation(QGlyphLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QGlyphLayoutC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGlyphLayout) -> None:
    """
    Notes what was given, for Qt's 'QGlyphLayout::QGlyphLayout(const
    QGlyphLayout &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qglyphlayout.html#QGlyphLayout

    Parameters
    ----------

    other : QGlyphLayout
      Passed on as a value: Qt reads the C++ QGlyphLayout, which stays
      Python's own.
    """
    #  QGlyphLayout::QGlyphLayout(const QGlyphLayout &other)
    self._noteCreation(QGlyphLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QGlyphLayoutC1ERKS_',
        self._valueOf(other, 'QGlyphLayout'),
    ))

  @overload(object, int)
  def __init__(self, address: object, totalGlyphs: int) -> None:
    """
    Notes what was given, for Qt's 'QGlyphLayout::QGlyphLayout(char *address,
    int totalGlyphs)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qglyphlayout.html#QGlyphLayout

    Parameters
    ----------

    address : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    totalGlyphs : int
      Passed on as it is.
    """
    #  QGlyphLayout::QGlyphLayout(char *address, int totalGlyphs)
    address = self._memoryOf(address, ctypes.c_char, True)
    self._noteCreation(QGlyphLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QGlyphLayoutC1EPci', address[0], totalGlyphs,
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

  @overload()
  @overload(int)
  @overload(int, int)
  def clear(self, first: int = 0, last: int = -1) -> None:
    """
    Calls Qt's 'void QGlyphLayout::clear(int first, int last)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphlayout.html#clear

    Parameters
    ----------

    first : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    last : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QGlyphLayout::clear(int first, int last)
    self._callAs(
        'QGlyphLayout', 'ritual_ZN12QGlyphLayout5clearEii', first, last,
    )

  def data(self) -> Optional[int]:
    """
    Calls Qt's 'char *QGlyphLayout::data()'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphlayout.html#data

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QGlyphLayout::data()
    return self._callAs('QGlyphLayout', 'ritual_ZN12QGlyphLayout4dataEv')

  @overload(THIS)
  @overload(NoneType)
  def copy(self, other: Optional[QGlyphLayout]) -> None:
    """
    Calls Qt's 'void QGlyphLayout::copy(QGlyphLayout *other)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphlayout.html#copy

    Parameters
    ----------

    other : Optional[QGlyphLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGlyphLayout::copy(QGlyphLayout *other)
    self._callAs(
        'QGlyphLayout', 'ritual_ZN12QGlyphLayout4copyEPS_',
        self._addressOf(other, 'QGlyphLayout'),
    )

  @overload(object, int)
  def grow(self, address: object, totalGlyphs: int) -> None:
    """
    Calls Qt's 'void QGlyphLayout::grow(char *address, int totalGlyphs)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphlayout.html#grow

    Parameters
    ----------

    address : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    totalGlyphs : int
      Passed on as it is.
    """
    #  void QGlyphLayout::grow(char *address, int totalGlyphs)
    address = self._memoryOf(address, ctypes.c_char, True)
    self._callAs(
        'QGlyphLayout', 'ritual_ZN12QGlyphLayout4growEPci',
        address[0], totalGlyphs,
    )
