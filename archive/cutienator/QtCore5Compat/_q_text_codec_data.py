"""
QTextCodecData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qtextcodec_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QTextCodecData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QTextCodecData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextCodecData: a plain Python object standing in
  front of one C++ QTextCodecData.

  C++ hands a QTextCodecData around as a copy, so every C++ QTextCodecData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTextCodecData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QTextCodecData that Python
  can read are attributes, 2 in all: 'allCodecs', 'codecCache'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextCodecData::~QTextCodecData()': the destructor: Python removes
    its C++ QTextCodecData by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QTextCodecData is created at the first use, not by
    'QTextCodecData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextCodecData back gives a copy the ritual made for
    Python, in a new cute QTextCodecData.
  - Each name of Qt's QTextCodecData that has no cute function yet,
    'instance', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextCodecData'

  #  Qt's '~QTextCodecData()'. Naming it makes this a value class: Python
  #  owns every C++ QTextCodecData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QTextCodecDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextCodecData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  allCodecs = Field()
  codecCache = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @allCodecs.GET
  def _getAllCodecs(self) -> QList[QTextCodec]:
    """
    Reads Qt's data member 'QList<QTextCodec *> QTextCodecData::allCodecs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextCodecData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QTextCodec *> QTextCodecData::allCodecs
    address = self.uglySide.call('ritual_get_14QTextCodecData9allCodecs')
    from . import QTextCodec
    return QList[QTextCodec]._cuteInside(address, self)

  @codecCache.GET
  def _getCodecCache(self) -> QHash[QByteArray, QTextCodec]:
    """
    Reads Qt's data member 'QTextCodecCache QTextCodecData::codecCache' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextCodecData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QTextCodecCache QTextCodecData::codecCache
    address = self.uglySide.call('ritual_get_14QTextCodecData10codecCache')
    from . import QTextCodec
    return QHash[QByteArray, QTextCodec]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @allCodecs.SET
  def _setAllCodecs(self, value: QList[QTextCodec]) -> None:
    """
    Writes Qt's data member 'QList<QTextCodec *> QTextCodecData::allCodecs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextCodec
    if isinstance(value, (list, tuple)):
      value = QList[QTextCodec](value)
    if not isinstance(value, QList[QTextCodec]):
      raise TypeException('allCodecs', value, QList[QTextCodec])
    #  writes the data member QList<QTextCodec *> QTextCodecData::allCodecs
    self.uglySide.call(
        'ritual_set_14QTextCodecData9allCodecs', self._valueOf(value),
    )

  @codecCache.SET
  def _setCodecCache(self, value: QHash[QByteArray, QTextCodec]) -> None:
    """
    Writes Qt's data member 'QTextCodecCache QTextCodecData::codecCache'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextCodec
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, QTextCodec](value)
    if not isinstance(value, QHash[QByteArray, QTextCodec]):
      raise TypeException('codecCache', value, QHash[QByteArray, QTextCodec])
    #  writes the data member QTextCodecCache QTextCodecData::codecCache
    self.uglySide.call(
        'ritual_set_14QTextCodecData10codecCache', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextCodecData:
    """
    Gives a new QTextCodecData made by Qt's copy constructor: a C++
    QTextCodecData of its own, which Python owns, holding what this one
    holds.
    """
    return QTextCodecData(self)

  def __deepcopy__(self, memo: dict) -> QTextCodecData:
    """As '__copy__': C++ copies a QTextCodecData whole."""
    return QTextCodecData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextCodecData::QTextCodecData()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodecdata.html#QTextCodecData
    """
    #  QTextCodecData::QTextCodecData()
    self._noteCreation(QTextCodecData, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN14QTextCodecDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextCodecData) -> None:
    """
    Notes what was given, for Qt's 'QTextCodecData::QTextCodecData(const
    QTextCodecData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodecdata.html#QTextCodecData

    Parameters
    ----------

    other : QTextCodecData
      Passed on as a value: Qt reads the C++ QTextCodecData, which stays
      Python's own.
    """
    #  QTextCodecData::QTextCodecData(const QTextCodecData &other)
    self._noteCreation(QTextCodecData, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN14QTextCodecDataC1ERKS_',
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

  @staticmethod
  def instance(*__, **_) -> Never:
    """
    Qt's 'QTextCodecData *QTextCodecData::instance()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'textCodecData'; did you mean
    'QTextCodecData'?.
    """
    raise NotImplementedError(
        "'QTextCodecData.instance' has no cute function yet. Qt's "
        "'QTextCodecData *QTextCodecData::instance()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'textCodecData'; did "
        "you mean 'QTextCodecData'?.")
