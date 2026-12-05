"""
QCacheItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkdiskcache_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCacheItem to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QFileDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFileDevice = WAIT['QFileDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCacheItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCacheItem: a plain Python object standing in front
  of one C++ QCacheItem.

  What exists
  -----------

  Every function of Qt's QCacheItem that has a ritual and that Python can
  call so far, 6 names in all: 'size', 'reset', 'writeHeader',
  'writeCompressedData', 'read', 'canCompress'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QCacheItem that Python
  can read are attributes, 2 in all: 'metaData', 'file'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCacheItem::~QCacheItem()': the destructor: Python never removes a
    C++ QCacheItem.

  What to expect
  --------------

  - The C++ QCacheItem is created at the first use, not by 'QCacheItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCacheItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCacheItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCacheItem, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  metaData = Field()
  file = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaData.GET
  def _getMetaData(self) -> QNetworkCacheMetaData:
    """
    Reads Qt's data member 'QNetworkCacheMetaData QCacheItem::metaData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCacheItem. It keeps this object alive while it
    is held.
    """
    #  reads the data member QNetworkCacheMetaData QCacheItem::metaData
    address = self.uglySide.call('ritual_get_10QCacheItem8metaData')
    from . import QNetworkCacheMetaData
    return QNetworkCacheMetaData._cuteInside(address, self)

  @file.GET
  def _getFile(self) -> Optional[QSaveFile]:
    """
    Reads Qt's data member 'QSaveFile * QCacheItem::file'.
    """
    #  reads the data member QSaveFile * QCacheItem::file
    address = self.uglySide.call('ritual_get_10QCacheItem4file')
    from ..QtCore import QSaveFile
    return QSaveFile._cuteAt(address)

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QCacheItem::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcacheitem.html#size
    """
    #  qint64 QCacheItem::size() const
    return self.uglySide.call('ritual_ZNK10QCacheItem4sizeEv')

  def canCompress(self) -> bool:
    """
    Calls Qt's 'bool QCacheItem::canCompress() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcacheitem.html#canCompress
    """
    #  bool QCacheItem::canCompress() const
    return self.uglySide.call('ritual_ZNK10QCacheItem11canCompressEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaData.SET
  def _setMetaData(self, value: QNetworkCacheMetaData) -> None:
    """
    Writes Qt's data member 'QNetworkCacheMetaData QCacheItem::metaData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QNetworkCacheMetaData
    if not isinstance(value, QNetworkCacheMetaData):
      raise TypeException('metaData', value, QNetworkCacheMetaData)
    #  writes the data member QNetworkCacheMetaData QCacheItem::metaData
    self.uglySide.call(
        'ritual_set_10QCacheItem8metaData', self._valueOf(value),
    )

  @file.SET
  def _setFile(self, value: QSaveFile) -> None:
    """
    Writes Qt's data member 'QSaveFile * QCacheItem::file'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSaveFile
    if not isinstance(value, (QSaveFile, NoneType)):
      raise TypeException('file', value, QSaveFile, NoneType)
    #  writes the data member QSaveFile * QCacheItem::file
    self.uglySide.call(
        'ritual_set_10QCacheItem4file', self._addressOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCacheItem::QCacheItem()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcacheitem.html#QCacheItem
    """
    #  QCacheItem::QCacheItem()
    self._noteCreation(QCacheItem, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN10QCacheItemC1Ev',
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QCacheItem::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qcacheitem.html#reset
    """
    #  void QCacheItem::reset()
    self.uglySide.call('ritual_ZN10QCacheItem5resetEv')

  @overload(QFileDevice)
  @overload(NoneType)
  def writeHeader(self, device: Optional[QFileDevice]) -> None:
    """
    Calls Qt's 'void QCacheItem::writeHeader(QFileDevice *device) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcacheitem.html#writeHeader

    Parameters
    ----------

    device : Optional[QFileDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCacheItem::writeHeader(QFileDevice *device) const
    self.uglySide.call(
        'ritual_ZNK10QCacheItem11writeHeaderEP11QFileDevice',
        self._addressOf(device),
    )

  @overload(QFileDevice)
  @overload(NoneType)
  def writeCompressedData(self, device: Optional[QFileDevice]) -> None:
    """
    Calls Qt's 'void QCacheItem::writeCompressedData(QFileDevice *device)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcacheitem.html#writeCompressedData

    Parameters
    ----------

    device : Optional[QFileDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCacheItem::writeCompressedData(QFileDevice *device) const
    self.uglySide.call(
        'ritual_ZNK10QCacheItem19writeCompressedDataEP11QFileDevice',
        self._addressOf(device),
    )

  @overload(QFileDevice, bool)
  @overload(NoneType, bool)
  def read(self, device: Optional[QFileDevice], readData: bool) -> bool:
    """
    Calls Qt's 'bool QCacheItem::read(QFileDevice *device, bool readData)'.

    Qt's own words: https://doc.qt.io/qt-6/qcacheitem.html#read

    Parameters
    ----------

    device : Optional[QFileDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    readData : bool
      Passed on as it is.
    """
    #  bool QCacheItem::read(QFileDevice *device, bool readData)
    return self.uglySide.call(
        'ritual_ZN10QCacheItem4readEP11QFileDeviceb',
        self._addressOf(device), readData,
    )


#  Qt's 'QHash<QIODevice *, QCacheItem *>', which 'QHash[QIODevice,
#  QCacheItem]' gives. It is completed here, in the file of the class whose
#  rituals it has.
from ..QtCore import QIODevice
QHash.createSpecialization(
    QIODevice, QCacheItem, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_QIODevice_ptr_QCacheItem_ptr',
    put='ritual_map_put_QHash_QIODevice_ptr_QCacheItem_ptr',
    size='ritual_map_size_QHash_QIODevice_ptr_QCacheItem_ptr',
    key='ritual_map_key_QHash_QIODevice_ptr_QCacheItem_ptr',
    value='ritual_map_value_QHash_QIODevice_ptr_QCacheItem_ptr',
    has='ritual_map_has_QHash_QIODevice_ptr_QCacheItem_ptr',
    get='ritual_map_get_QHash_QIODevice_ptr_QCacheItem_ptr',
    drop='ritual_map_drop_QHash_QIODevice_ptr_QCacheItem_ptr',
)
