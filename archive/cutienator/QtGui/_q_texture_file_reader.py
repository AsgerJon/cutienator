"""
QTextureFileReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtexturefilereader_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTextureFileReader to be private: it declares the class in a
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
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice
  from . import QTextureFileData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextureFileReader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextureFileReader: a plain Python object standing in
  front of one C++ QTextureFileReader.

  C++ hands a QTextureFileReader around as a copy, so every C++
  QTextureFileReader behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextureFileReader that has a ritual and that Python
  can call so far, 4 names in all: 'canRead', 'read', 'supportedFileFormats',
  'init'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QTextureFileReader that Python can read are attributes, 4
  in all: 'm_device', 'm_fileName', 'm_handler', 'checked'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextureFileReader::~QTextureFileReader()': the destructor: Python
    removes its C++ QTextureFileReader by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTextureFileReader is created at the first use, not by
    'QTextureFileReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextureFileReader back gives a copy the ritual made
    for Python, in a new cute QTextureFileReader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def supportedFileFormats() -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray>
    QTextureFileReader::supportedFileFormats()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexturefilereader.html#supportedFileFormats

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QTextureFileReader::supportedFileFormats()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN18QTextureFileReader20supportedFileFormatsEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextureFileReader'

  #  What C++ makes a QTextureFileReader of, unasked, where a
  #  QTextureFileReader is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QTextureFileReader is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QIODevice',)

  #  Qt's '~QTextureFileReader()'. Naming it makes this a value class: Python
  #  owns every C++ QTextureFileReader behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QTextureFileReaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextureFileReader, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_device = Field()
  m_fileName = Field()
  m_handler = Field()
  checked = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_device.GET
  def _getM_device(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QTextureFileReader::m_device'.
    """
    #  reads the data member QIODevice * QTextureFileReader::m_device
    address = self.uglySide.call('ritual_get_18QTextureFileReader8m_device')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_fileName.GET
  def _getM_fileName(self) -> str:
    """
    Reads Qt's data member 'QString QTextureFileReader::m_fileName'.
    """
    #  reads the data member QString QTextureFileReader::m_fileName
    return self.uglySide.call('ritual_get_18QTextureFileReader10m_fileName')

  @m_handler.GET
  def _getM_handler(self) -> Optional[QTextureFileHandler]:
    """
    Reads Qt's data member 'QTextureFileHandler *
    QTextureFileReader::m_handler'.
    """
    #  reads the data member QTextureFileHandler *
    #      QTextureFileReader::m_handler
    address = self.uglySide.call('ritual_get_18QTextureFileReader9m_handler')
    from . import QTextureFileHandler
    return QTextureFileHandler._cuteAt(address)

  @checked.GET
  def _getChecked(self) -> bool:
    """
    Reads Qt's data member 'bool QTextureFileReader::checked'.
    """
    #  reads the data member bool QTextureFileReader::checked
    return self.uglySide.call('ritual_get_18QTextureFileReader7checked')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_device.SET
  def _setM_device(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QTextureFileReader::m_device'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('m_device', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QTextureFileReader::m_device
    self.uglySide.call(
        'ritual_set_18QTextureFileReader8m_device', self._addressOf(value),
    )

  @m_fileName.SET
  def _setM_fileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextureFileReader::m_fileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_fileName', value, str)
    #  writes the data member QString QTextureFileReader::m_fileName
    self.uglySide.call('ritual_set_18QTextureFileReader10m_fileName', value)

  @m_handler.SET
  def _setM_handler(self, value: QTextureFileHandler) -> None:
    """
    Writes Qt's data member 'QTextureFileHandler *
    QTextureFileReader::m_handler'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTextureFileHandler
    if not isinstance(value, (QTextureFileHandler, NoneType)):
      raise TypeException('m_handler', value, QTextureFileHandler, NoneType)
    #  writes the data member QTextureFileHandler *
    #      QTextureFileReader::m_handler
    self.uglySide.call(
        'ritual_set_18QTextureFileReader9m_handler', self._addressOf(value),
    )

  @checked.SET
  def _setChecked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextureFileReader::checked'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('checked', value, bool)
    #  writes the data member bool QTextureFileReader::checked
    self.uglySide.call('ritual_set_18QTextureFileReader7checked', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextureFileReader:
    """
    Gives a new QTextureFileReader made by Qt's copy constructor: a C++
    QTextureFileReader of its own, which Python owns, holding what this one
    holds.
    """
    return QTextureFileReader(self)

  def __deepcopy__(self, memo: dict) -> QTextureFileReader:
    """As '__copy__': C++ copies a QTextureFileReader whole."""
    return QTextureFileReader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, str)
  @overload(NoneType, str)
  def __init__(
      self,
      device: Optional[QIODevice],
      fileName: str = '',
  ) -> None:
    """
    Notes what was given, for Qt's
    'QTextureFileReader::QTextureFileReader(QIODevice *device, const QString
    &fileName)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexturefilereader.html#QTextureFileReader

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fileName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  QTextureFileReader::QTextureFileReader(QIODevice *device, const
    #      QString &fileName)
    self._noteCreation(QTextureFileReader, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QTextureFileReaderC1EP9QIODeviceRK7QString',
        self._addressOf(device), fileName,
    ))

  @overload(THIS)
  def __init__(self, other: QTextureFileReader) -> None:
    """
    Notes what was given, for Qt's
    'QTextureFileReader::QTextureFileReader(const QTextureFileReader
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexturefilereader.html#QTextureFileReader

    Parameters
    ----------

    other : QTextureFileReader
      Passed on as a value: Qt reads the C++ QTextureFileReader, which stays
      Python's own.
    """
    #  QTextureFileReader::QTextureFileReader(const QTextureFileReader
    #      &other)
    self._noteCreation(QTextureFileReader, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QTextureFileReaderC1ERKS_',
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

  def canRead(self) -> bool:
    """
    Calls Qt's 'bool QTextureFileReader::canRead()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexturefilereader.html#canRead
    """
    #  bool QTextureFileReader::canRead()
    return self.uglySide.call('ritual_ZN18QTextureFileReader7canReadEv')

  def read(self) -> QTextureFileData:
    """
    Calls Qt's 'QTextureFileData QTextureFileReader::read()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexturefilereader.html#read

    Returns
    -------

    QTextureFileData
      A new cute QTextureFileData around the copy Qt gave back. Python owns
      it.
    """
    #  QTextureFileData QTextureFileReader::read()
    address = self.uglySide.call('ritual_ZN18QTextureFileReader4readEv')
    from . import QTextureFileData
    return QTextureFileData._cuteOwning(address)

  def init(self) -> bool:
    """
    Calls Qt's 'bool QTextureFileReader::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexturefilereader.html#init
    """
    #  bool QTextureFileReader::init()
    return self.uglySide.call('ritual_ZN18QTextureFileReader4initEv')
