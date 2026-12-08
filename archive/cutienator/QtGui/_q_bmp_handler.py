"""
QBmpHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qbmphandler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QBmpHandler to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QImageIOHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QIODevice, QVariant
  from . import QImage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QImage = WAIT['QImage']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBmpHandler(QImageIOHandler):
  """
  The cute side of Qt's QBmpHandler: a plain Python object standing in front
  of one C++ QBmpHandler.

  It is built on the cute 'QImageIOHandler', as Qt's QBmpHandler is built on
  Qt's QImageIOHandler, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBmpHandler that has a ritual and that Python can
  call so far, 7 names in all: 'canRead', 'read', 'write', 'option',
  'setOption', 'supportsOption', 'formatName'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QBmpHandler that Python can read are attributes, 5 in all:
  'm_format', 'state', 'fileHeader', 'infoHeader', 'startpos'; see the
  section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QBmpHandler.

  What to expect
  --------------

  - The C++ QBmpHandler is created at the first use, not by
    'QBmpHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBmpHandler.
  - Each name of Qt's QBmpHandler that has no cute function yet, '__init__',
    'readHeader', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  - Qt's QBmpHandler has static functions beside functions of the object at
    'canRead'. Through an object, as in C++, a call only a static function
    takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QBmpHandler, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class InternalFormat(CuteNum):
    """
    The enum 'QBmpHandler::InternalFormat' of Qt, with the 2 names Qt gives
    in it.
    """

    DibFormat = Kee[int](0)
    BmpFormat = Kee[int](1)

  class State(CuteNum):
    """
    The enum 'QBmpHandler::State' of Qt, with the 3 names Qt gives in it.
    """

    Ready = Kee[int](0)
    ReadHeader = Kee[int](1)
    Error = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBmpHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBmpHandler, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_format = Field()
  state = Field()
  fileHeader = Field()
  infoHeader = Field()
  startpos = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_format.GET
  def _getM_format(self) -> InternalFormat:
    """
    Reads Qt's data member 'QBmpHandler::InternalFormat
    QBmpHandler::m_format'.
    """
    #  reads the data member const InternalFormat QBmpHandler::m_format
    return QBmpHandler.InternalFormat(self.uglySide.call(
        'ritual_get_11QBmpHandler8m_format',
    ))

  @state.GET
  def _getState(self) -> State:
    """
    Reads Qt's data member 'QBmpHandler::State QBmpHandler::state'.
    """
    #  reads the data member State QBmpHandler::state
    return QBmpHandler.State(self.uglySide.call(
        'ritual_get_11QBmpHandler5state',
    ))

  @fileHeader.GET
  def _getFileHeader(self) -> BMP_FILEHDR:
    """
    Reads Qt's data member 'BMP_FILEHDR QBmpHandler::fileHeader' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBmpHandler. It keeps this object alive while it is held.
    """
    #  reads the data member BMP_FILEHDR QBmpHandler::fileHeader
    address = self.uglySide.call('ritual_get_11QBmpHandler10fileHeader')
    from . import BMP_FILEHDR
    return BMP_FILEHDR._cuteInside(address, self)

  @infoHeader.GET
  def _getInfoHeader(self) -> BMP_INFOHDR:
    """
    Reads Qt's data member 'BMP_INFOHDR QBmpHandler::infoHeader' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBmpHandler. It keeps this object alive while it is held.
    """
    #  reads the data member BMP_INFOHDR QBmpHandler::infoHeader
    address = self.uglySide.call('ritual_get_11QBmpHandler10infoHeader')
    from . import BMP_INFOHDR
    return BMP_INFOHDR._cuteInside(address, self)

  @startpos.GET
  def _getStartpos(self) -> int:
    """
    Reads Qt's data member 'qint64 QBmpHandler::startpos'.
    """
    #  reads the data member qint64 QBmpHandler::startpos
    return self.uglySide.call('ritual_get_11QBmpHandler8startpos')

  @overload()
  def canRead(self) -> bool:
    """
    Calls Qt's 'bool QBmpHandler::canRead() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbmphandler.html#canRead
    """
    #  bool QBmpHandler::canRead() const
    ritual = 'ritual_ZNK11QBmpHandler7canReadEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QBmpHandler7canReadEv'
    return self.uglySide.call(ritual)

  @staticmethod
  @overload(QIODevice)
  @overload(NoneType)
  def canRead(device: Optional[QIODevice]) -> bool:
    """
    Calls Qt's 'bool QBmpHandler::canRead(QIODevice *device)'.

    Qt's own words: https://doc.qt.io/qt-6/qbmphandler.html#canRead

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QBmpHandler::canRead(QIODevice *device)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN11QBmpHandler7canReadEP9QIODevice',
        CuteMixin._addressOf(device),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def canRead(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QBmpHandler.canRead(...)', which
    calls Qt's 'static bool QBmpHandler::canRead(QIODevice *device)'.
    """
    return QBmpHandler.canRead(*args, **kwargs)

  @overload(QImageIOHandler.ImageOption)
  def option(self, option: QImageIOHandler.ImageOption) -> QVariant:
    """
    Calls Qt's 'QVariant QBmpHandler::option(ImageOption option) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbmphandler.html#option

    Parameters
    ----------

    option : QImageIOHandler.ImageOption
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QBmpHandler::option(ImageOption option) const
    address = self.uglySide.call(
        'ritual_ZNK11QBmpHandler6optionEN15QImageIOHandler11ImageOptionE',
        option.value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QImageIOHandler.ImageOption)
  def supportsOption(self, option: QImageIOHandler.ImageOption) -> bool:
    """
    Calls Qt's 'bool QBmpHandler::supportsOption(ImageOption option) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbmphandler.html#supportsOption

    Parameters
    ----------

    option : QImageIOHandler.ImageOption
      Passed on as its number.
    """
    #  bool QBmpHandler::supportsOption(ImageOption option) const
    ritual = (
        'ritual_ZNK11QBmpHandler14supportsOptionEN15QImageIOHandler11ImageO'
        'ptionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QBmpHandler14supportsOptionEN15QImageIOHandler11'
          'ImageOptionE')
    return self.uglySide.call(ritual, option.value)

  def formatName(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QBmpHandler::formatName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbmphandler.html#formatName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QBmpHandler::formatName() const
    address = self.uglySide.call('ritual_ZNK11QBmpHandler10formatNameEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: State) -> None:
    """
    Writes Qt's data member 'QBmpHandler::State QBmpHandler::state'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QBmpHandler.State):
      raise TypeException('state', value, QBmpHandler.State)
    #  writes the data member State QBmpHandler::state
    self.uglySide.call('ritual_set_11QBmpHandler5state', value.value)

  @fileHeader.SET
  def _setFileHeader(self, value: BMP_FILEHDR) -> None:
    """
    Writes Qt's data member 'BMP_FILEHDR QBmpHandler::fileHeader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import BMP_FILEHDR
    if not isinstance(value, BMP_FILEHDR):
      raise TypeException('fileHeader', value, BMP_FILEHDR)
    #  writes the data member BMP_FILEHDR QBmpHandler::fileHeader
    self.uglySide.call(
        'ritual_set_11QBmpHandler10fileHeader', self._valueOf(value),
    )

  @infoHeader.SET
  def _setInfoHeader(self, value: BMP_INFOHDR) -> None:
    """
    Writes Qt's data member 'BMP_INFOHDR QBmpHandler::infoHeader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import BMP_INFOHDR
    if not isinstance(value, BMP_INFOHDR):
      raise TypeException('infoHeader', value, BMP_INFOHDR)
    #  writes the data member BMP_INFOHDR QBmpHandler::infoHeader
    self.uglySide.call(
        'ritual_set_11QBmpHandler10infoHeader', self._valueOf(value),
    )

  @startpos.SET
  def _setStartpos(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QBmpHandler::startpos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startpos', value, int)
    #  writes the data member qint64 QBmpHandler::startpos
    self.uglySide.call('ritual_set_11QBmpHandler8startpos', value)

  @overload(QImageIOHandler.ImageOption, QVariant)
  def setOption(
      self,
      option: QImageIOHandler.ImageOption,
      value: QVariant,
  ) -> None:
    """
    Calls Qt's 'void QBmpHandler::setOption(ImageOption option, const
    QVariant &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qbmphandler.html#setOption

    Parameters
    ----------

    option : QImageIOHandler.ImageOption
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QBmpHandler::setOption(ImageOption option, const QVariant &value)
    ritual = (
        'ritual_ZN11QBmpHandler9setOptionEN15QImageIOHandler11ImageOptionER'
        'K8QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QBmpHandler9setOptionEN15QImageIOHandler11ImageOp'
          'tionERK8QVariant')
    self.uglySide.call(ritual, option.value, self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QBmpHandler::QBmpHandler(InternalFormat fmt)': leans on
    'QBmpHandler::write(QImage const&)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBmpHandler.__init__' has no cute function yet. Qt's "
        "'QBmpHandler::QBmpHandler(InternalFormat fmt)': leans on "
        "'QBmpHandler::write(QImage const&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(QImage)
  @overload(NoneType)
  def read(self, image: Optional[QImage]) -> bool:
    """
    Calls Qt's 'bool QBmpHandler::read(QImage *image)'.

    Qt's own words: https://doc.qt.io/qt-6/qbmphandler.html#read

    Parameters
    ----------

    image : Optional[QImage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QBmpHandler::read(QImage *image)
    return self.uglySide.call(
        'ritual_ZN11QBmpHandler4readEP6QImage', self._addressOf(image),
    )

  @overload(QImage)
  def write(self, image: QImage) -> bool:
    """
    Calls Qt's 'bool QBmpHandler::write(const QImage &image)'.

    Qt's own words: https://doc.qt.io/qt-6/qbmphandler.html#write

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  bool QBmpHandler::write(const QImage &image)
    return self.uglySide.call(
        'ritual_ZN11QBmpHandler5writeERK6QImage', self._valueOf(image),
    )

  @staticmethod
  def readHeader(*__, **_) -> Never:
    """
    Qt's 'bool QBmpHandler::readHeader()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'read_dib_fileheader'; did you mean
    'read_dib_infoheader'?.
    """
    raise NotImplementedError(
        "'QBmpHandler.readHeader' has no cute function yet. Qt's 'bool "
        "QBmpHandler::readHeader()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'read_dib_fileheader'; did you mean "
        "'read_dib_infoheader'?.")
