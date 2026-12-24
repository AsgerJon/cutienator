"""
QMediaMetaData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/qmediametadata.h, Qt 6.12.0. Changes made here are lost, save
#  'asKeyValueRange', written by hand on 2026-12-06, and 'NumMetaData',
#  written by hand on 2026-12-23, and '__getitem__', '__setitem__', written
#  by hand on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Never, Optional, Tuple

  from ..QtCore import QDebug, QMetaType, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']
  QVariant = WAIT['QVariant']


class QMediaMetaData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMediaMetaData: a plain Python object standing in
  front of one C++ QMediaMetaData.

  C++ hands a QMediaMetaData around as a copy, so every C++ QMediaMetaData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMediaMetaData that has a ritual and that Python can
  call so far, 13 names in all: 'value', 'insert', 'remove', 'keys',
  '__getitem__', 'clear', 'isEmpty', 'stringValue', 'metaDataKeyToString',
  '__rlshift__', '__eq__', '__ne__', 'keyType'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QMediaMetaData that
  Python can read are attributes, 1 in all: 'data'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMediaMetaData::~QMediaMetaData()': the destructor: Python removes
    its C++ QMediaMetaData by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 20 functions Qt declares: 3 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ QMediaMetaData is created at the first use, not by
    'QMediaMetaData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMediaMetaData back gives a copy the ritual made for
    Python, in a new cute QMediaMetaData.
  - Qt's template giving a range of C++, 'asKeyValueRange', is written by
    hand, in Python as Qt's inline line, on no ritual of its own: the
    range is a list of Python, each pair of it a tuple of the key and its
    value, as 'for key, value in data.asKeyValueRange()'.
  """

  #  The enums Qt writes inside QMediaMetaData, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Key(CuteNum):
    """
    The enum 'QMediaMetaData::Key' of Qt, with the 29 names Qt gives in it.
    """

    Title = Kee[int](0)
    Author = Kee[int](1)
    Comment = Kee[int](2)
    Description = Kee[int](3)
    Genre = Kee[int](4)
    Date = Kee[int](5)
    Language = Kee[int](6)
    Publisher = Kee[int](7)
    Copyright = Kee[int](8)
    Url = Kee[int](9)
    Duration = Kee[int](10)
    MediaType = Kee[int](11)
    FileFormat = Kee[int](12)
    AudioBitRate = Kee[int](13)
    AudioCodec = Kee[int](14)
    VideoBitRate = Kee[int](15)
    VideoCodec = Kee[int](16)
    VideoFrameRate = Kee[int](17)
    AlbumTitle = Kee[int](18)
    AlbumArtist = Kee[int](19)
    ContributingArtist = Kee[int](20)
    TrackNumber = Kee[int](21)
    Composer = Kee[int](22)
    LeadPerformer = Kee[int](23)
    ThumbnailImage = Kee[int](24)
    CoverArtImage = Kee[int](25)
    Orientation = Kee[int](26)
    Resolution = Kee[int](27)
    HasHdrContent = Kee[int](28)

  #  Qt's 'QList<QMediaMetaData::Key>': the list of QMediaMetaData::Key,
  #  which 'QList[Key]' gives. It is made here, so that there is one as soon
  #  as there can be a QMediaMetaData::Key.
  QList.createSpecialization(
      Key, 'enum',
      make='ritual_list_make_QMediaMetaData__Key',
      add='ritual_list_add_QMediaMetaData__Key',
      size='ritual_list_size_QMediaMetaData__Key',
      at='ritual_list_at_QMediaMetaData__Key',
      drop='ritual_list_drop_QMediaMetaData__Key',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(Key)
  def metaDataKeyToString(k: Key) -> str:
    """
    Calls Qt's 'QString QMediaMetaData::metaDataKeyToString(Key k)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmediametadata.html#metaDataKeyToString

    Parameters
    ----------

    k : Key
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMediaMetaData::metaDataKeyToString(Key k)
    return Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN14QMediaMetaData19metaDataKeyToStringENS_3KeyE',
        k.value,
    )

  @staticmethod
  @overload(Key)
  def keyType(key: Key) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMediaMetaData::keyType(Key key)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#keyType

    Parameters
    ----------

    key : Key
      Passed on as its number.

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMediaMetaData::keyType(Key key)
    address = Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN14QMediaMetaData7keyTypeENS_3KeyE',
        key.value,
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMediaMetaData'
  #  Qt's 'static constexpr int NumMetaData = HasHdrContent + 1', by hand on
  #  2026-12-23 (the ledger's P230).
  NumMetaData = 29  # type: int

  #  Qt's '~QMediaMetaData()'. Naming it makes this a value class: Python
  #  owns every C++ QMediaMetaData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QMediaMetaDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMediaMetaData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> QHash[Key, QVariant]:
    """
    Reads Qt's data member 'QHash<QMediaMetaData::Key, QVariant>
    QMediaMetaData::data' in place: what it gives stands for the member
    itself, and a change made through it changes this QMediaMetaData. It
    keeps this object alive while it is held.
    """
    #  reads the data member QHash<Key, QVariant> QMediaMetaData::data
    address = self.uglySide.call('ritual_get_14QMediaMetaData4data')
    from ..QtCore import QVariant
    return QHash[QMediaMetaData.Key, QVariant]._cuteInside(address, self)

  @overload(Key)
  def value(self, k: Key) -> QVariant:
    """
    Calls Qt's 'QVariant QMediaMetaData::value(Key k) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#value

    Parameters
    ----------

    k : Key
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMediaMetaData::value(Key k) const
    address = self.uglySide.call(
        'ritual_ZNK14QMediaMetaData5valueENS_3KeyE', k.value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def keys(self) -> QList[Key]:
    """
    Calls Qt's 'QList<Key> QMediaMetaData::keys() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#keys

    Returns
    -------

    QList[Key]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Key> QMediaMetaData::keys() const
    address = self.uglySide.call('ritual_ZNK14QMediaMetaData4keysEv')
    return QList[QMediaMetaData.Key]._cuteOwning(address)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QMediaMetaData::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#isEmpty
    """
    #  bool QMediaMetaData::isEmpty() const
    return self.uglySide.call('ritual_ZNK14QMediaMetaData7isEmptyEv')

  @overload(Key)
  def stringValue(self, k: Key) -> str:
    """
    Calls Qt's 'QString QMediaMetaData::stringValue(Key k) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#stringValue

    Parameters
    ----------

    k : Key
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMediaMetaData::stringValue(Key k) const
    return self.uglySide.call(
        'ritual_ZNK14QMediaMetaData11stringValueENS_3KeyE', k.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: QHash[Key, QVariant]) -> None:
    """
    Writes Qt's data member 'QHash<QMediaMetaData::Key, QVariant>
    QMediaMetaData::data'. Anything but what the member holds is refused with
    'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QHash[QMediaMetaData.Key, QVariant](value)
    if not isinstance(value, QHash[QMediaMetaData.Key, QVariant]):
      raise TypeException('data', value, QHash[QMediaMetaData.Key, QVariant])
    #  writes the data member QHash<Key, QVariant> QMediaMetaData::data
    self.uglySide.call(
        'ritual_set_14QMediaMetaData4data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMediaMetaData:
    """
    Gives a new QMediaMetaData made by Qt's copy constructor: a C++
    QMediaMetaData of its own, which Python owns, holding what this one
    holds.
    """
    return QMediaMetaData(self)

  def __deepcopy__(self, memo: dict) -> QMediaMetaData:
    """As '__copy__': C++ copies a QMediaMetaData whole."""
    return QMediaMetaData(self)

  @overload(Key)
  def __getitem__(self, k: Key) -> Optional[QVariant]:
    """
    Calls Qt's 'QVariant &QMediaMetaData::operator[](Key k)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#operator[]

    Parameters
    ----------

    k : Key
      Passed on as its number.

    Returns
    -------

    Optional[QVariant]
      A copy, as 'value' gives it. The operator of C++ gives a reference into
      the meta data, which was read once that was gone or had grown, and is
      there for 'data[key] = value'; see '__setitem__'. By hand on 2026-12-24
      (the ledger's P283).
    """
    return QMediaMetaData.value(self, k)

  def __setitem__(self, k: Key, value: Any) -> None:
    """
    What 'data[key] = value' of C++ does by 'QVariant
    &QMediaMetaData::operator[](Key k)': 'insert'. Written by hand on
    2026-12-24 (the ledger's P283).

    Parameters
    ----------

    k : Key
      What the value is of.

    value : Any
      What a QVariant can hold.
    """
    QMediaMetaData.insert(self, k, value)

  @overload(QDebug)
  def __rlshift__(self, a0: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug a0, const QMediaMetaData &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#operator<<

    Parameters
    ----------

    a0 : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug a0, const QMediaMetaData &a1)
    address = Rituals.callFrom(
        'QtMultimedia', 'ritual_Zls6QDebugRK14QMediaMetaData',
        CuteMixin._valueOf(a0), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, b: QMediaMetaData) -> bool:
    """
    Calls Qt's 'bool operator==(const QMediaMetaData &a, const QMediaMetaData
    &b)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#operator==

    Parameters
    ----------

    b : QMediaMetaData
      Passed on as a value: Qt reads the C++ QMediaMetaData, which stays
      Python's own.
    """
    #  bool operator==(const QMediaMetaData &a, const QMediaMetaData &b)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZeqRK14QMediaMetaDataS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, b: QMediaMetaData) -> bool:
    """
    Calls Qt's 'bool operator!=(const QMediaMetaData &a, const QMediaMetaData
    &b)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#operator!=

    Parameters
    ----------

    b : QMediaMetaData
      Passed on as a value: Qt reads the C++ QMediaMetaData, which stays
      Python's own.
    """
    #  bool operator!=(const QMediaMetaData &a, const QMediaMetaData &b)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZneRK14QMediaMetaDataS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMediaMetaData::QMediaMetaData()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#QMediaMetaData
    """
    #  QMediaMetaData::QMediaMetaData()
    self._noteCreation(QMediaMetaData, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN14QMediaMetaDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMediaMetaData) -> None:
    """
    Calls Qt's 'QMediaMetaData::QMediaMetaData(const QMediaMetaData &other)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#QMediaMetaData

    Parameters
    ----------

    other : QMediaMetaData
      Passed on as a value: Qt reads the C++ QMediaMetaData, which stays
      Python's own.
    """
    #  QMediaMetaData::QMediaMetaData(const QMediaMetaData &other)
    self._noteCreation(QMediaMetaData, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN14QMediaMetaDataC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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

  @overload(Key, QVariant)
  def insert(self, k: Key, value: QVariant) -> None:
    """
    Calls Qt's 'void QMediaMetaData::insert(Key k, const QVariant &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#insert

    Parameters
    ----------

    k : Key
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QMediaMetaData::insert(Key k, const QVariant &value)
    self.uglySide.call(
        'ritual_ZN14QMediaMetaData6insertENS_3KeyERK8QVariant',
        k.value, self._valueOf(value),
    )

  @overload(Key)
  def remove(self, k: Key) -> None:
    """
    Calls Qt's 'void QMediaMetaData::remove(Key k)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#remove

    Parameters
    ----------

    k : Key
      Passed on as its number.
    """
    #  void QMediaMetaData::remove(Key k)
    self.uglySide.call('ritual_ZN14QMediaMetaData6removeENS_3KeyE', k.value)

  def clear(self) -> None:
    """
    Calls Qt's 'void QMediaMetaData::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qmediametadata.html#clear
    """
    #  void QMediaMetaData::clear()
    self.uglySide.call('ritual_ZN14QMediaMetaData5clearEv')

  def asKeyValueRange(self) -> List[Tuple[Key, QVariant]]:
    """
    Gives each key with its value, as Qt's 'auto
    QMediaMetaData::asKeyValueRange() const', which gives the range of
    C++ its member 'data' gives ('QHash::asKeyValueRange()', a template):
    'for key, value in metaData.asKeyValueRange()' goes through the
    pairs, as 'for (auto [key, value] : metaData.asKeyValueRange())'
    does. Written by hand, in Python as Qt's inline line: it is
    'self.data.items()', on no ritual of its own.

    Qt's own words:
    https://doc.qt.io/qt-6/qmediametadata.html#asKeyValueRange

    Returns
    -------

    List[Tuple[Key, QVariant]]
      The pairs as a list of Python, in the order Qt keeps them, which is
      that of 'keys': each a tuple of the key and a new cute QVariant
      around a copy of its value, which Python owns. C++'s range reads
      the QMediaMetaData as it is gone through; the list holds what it
      held at the call, so the QMediaMetaData may be changed while the
      list is gone through.
    """
    #  auto QMediaMetaData::asKeyValueRange() const
    #      { return data.asKeyValueRange(); }
    return self.data.items()


#  Qt's 'QList<QMediaMetaData>': the list of QMediaMetaData, which
#  'QList[QMediaMetaData]' gives. It is made here, so that there is one as
#  soon as there can be a QMediaMetaData.
QList.createSpecialization(
    QMediaMetaData, 'value',
    make='ritual_list_make_QMediaMetaData',
    add='ritual_list_add_QMediaMetaData',
    size='ritual_list_size_QMediaMetaData',
    at='ritual_list_at_QMediaMetaData',
    drop='ritual_list_drop_QMediaMetaData',
)


#  Qt's 'QHash<QMediaMetaData::Key, QVariant>', which
#  'QHash[QMediaMetaData.Key, QVariant]' gives. It is completed here, in the
#  file of the class whose rituals it has.
from ..QtCore import QVariant
QHash.createSpecialization(
    QMediaMetaData.Key, QVariant, 'value',
    keyCrossing='enum',
    make='ritual_map_make_QHash_QMediaMetaData__Key_QVariant',
    put='ritual_map_put_QHash_QMediaMetaData__Key_QVariant',
    size='ritual_map_size_QHash_QMediaMetaData__Key_QVariant',
    key='ritual_map_key_QHash_QMediaMetaData__Key_QVariant',
    value='ritual_map_value_QHash_QMediaMetaData__Key_QVariant',
    has='ritual_map_has_QHash_QMediaMetaData__Key_QVariant',
    get='ritual_map_get_QHash_QMediaMetaData__Key_QVariant',
    drop='ritual_map_drop_QHash_QMediaMetaData__Key_QVariant',
)
