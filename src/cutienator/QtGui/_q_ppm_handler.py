"""
QPpmHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qppmhandler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPpmHandler to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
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
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']
  QImage = WAIT['QImage']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPpmHandler(QImageIOHandler):
  """
  The cute side of Qt's QPpmHandler: a plain Python object standing in front
  of one C++ QPpmHandler.

  It is built on the cute 'QImageIOHandler', as Qt's QPpmHandler is built on
  Qt's QImageIOHandler, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPpmHandler that has a ritual and that Python can
  call so far, 6 names in all: 'canRead', 'read', 'write', 'option',
  'setOption', 'supportsOption'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's QPpmHandler that Python can read are attributes, 4 in all: 'width',
  'height', 'mcc', 'subType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'reads the data member State QPpmHandler::state': gives the enum
    'QPpmHandler::State', whose class cannot be named here.
  - Qt's 'reads the data member char QPpmHandler::type': gives a single
    letter as C has it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QPpmHandler.

  What to expect
  --------------

  - The C++ QPpmHandler is created at the first use, not by
    'QPpmHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPpmHandler.
  - Each name of Qt's QPpmHandler that has no cute function yet, '__init__',
    'readHeader', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QPpmHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPpmHandler, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  width = Field()
  height = Field()
  mcc = Field()
  subType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QPpmHandler::width'.
    """
    #  reads the data member int QPpmHandler::width
    return self.uglySide.call('ritual_get_11QPpmHandler5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QPpmHandler::height'.
    """
    #  reads the data member int QPpmHandler::height
    return self.uglySide.call('ritual_get_11QPpmHandler6height')

  @mcc.GET
  def _getMcc(self) -> int:
    """
    Reads Qt's data member 'quint16 QPpmHandler::mcc'.
    """
    #  reads the data member quint16 QPpmHandler::mcc
    return self.uglySide.call('ritual_get_11QPpmHandler3mcc')

  @subType.GET
  def _getSubType(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QPpmHandler::subType' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPpmHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QPpmHandler::subType
    address = self.uglySide.call('ritual_get_11QPpmHandler7subType')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @overload()
  def canRead(self) -> bool:
    """
    Calls Qt's 'bool QPpmHandler::canRead() const'.

    Qt's own words: https://doc.qt.io/qt-6/qppmhandler.html#canRead
    """
    #  bool QPpmHandler::canRead() const
    ritual = 'ritual_ZNK11QPpmHandler7canReadEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QPpmHandler7canReadEv'
    return self.uglySide.call(ritual)

  @staticmethod
  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, QByteArray)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QByteArray)
  @overload(NoneType, NoneType)
  def canRead(
      device: Optional[QIODevice],
      subType: Optional[QByteArray] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QPpmHandler::canRead(QIODevice *device, QByteArray
    *subType)'.

    Qt's own words: https://doc.qt.io/qt-6/qppmhandler.html#canRead

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    subType : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QPpmHandler::canRead(QIODevice *device, QByteArray *subType)
    return Rituals.call(
        'ritual_ZN11QPpmHandler7canReadEP9QIODeviceP10QByteArray',
        CuteMixin._addressOf(device), CuteMixin._addressOf(subType),
    )

  @overload(QImageIOHandler.ImageOption)
  def option(self, option: QImageIOHandler.ImageOption) -> QVariant:
    """
    Calls Qt's 'QVariant QPpmHandler::option(ImageOption option) const'.

    Qt's own words: https://doc.qt.io/qt-6/qppmhandler.html#option

    Parameters
    ----------

    option : QImageIOHandler.ImageOption
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QPpmHandler::option(ImageOption option) const
    address = self.uglySide.call(
        'ritual_ZNK11QPpmHandler6optionEN15QImageIOHandler11ImageOptionE',
        option.value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QImageIOHandler.ImageOption)
  def supportsOption(self, option: QImageIOHandler.ImageOption) -> bool:
    """
    Calls Qt's 'bool QPpmHandler::supportsOption(ImageOption option) const'.

    Qt's own words: https://doc.qt.io/qt-6/qppmhandler.html#supportsOption

    Parameters
    ----------

    option : QImageIOHandler.ImageOption
      Passed on as its number.
    """
    #  bool QPpmHandler::supportsOption(ImageOption option) const
    ritual = (
        'ritual_ZNK11QPpmHandler14supportsOptionEN15QImageIOHandler11ImageO'
        'ptionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QPpmHandler14supportsOptionEN15QImageIOHandler11'
          'ImageOptionE')
    return self.uglySide.call(ritual, option.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPpmHandler::width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QPpmHandler::width
    self.uglySide.call('ritual_set_11QPpmHandler5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPpmHandler::height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QPpmHandler::height
    self.uglySide.call('ritual_set_11QPpmHandler6height', value)

  @mcc.SET
  def _setMcc(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QPpmHandler::mcc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mcc', value, int)
    #  writes the data member quint16 QPpmHandler::mcc
    self.uglySide.call('ritual_set_11QPpmHandler3mcc', value)

  @subType.SET
  def _setSubType(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QPpmHandler::subType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('subType', value, QByteArray)
    #  writes the data member QByteArray QPpmHandler::subType
    self.uglySide.call(
        'ritual_set_11QPpmHandler7subType', self._valueOf(value),
    )

  @overload(QImageIOHandler.ImageOption, QVariant)
  def setOption(
      self,
      option: QImageIOHandler.ImageOption,
      value: QVariant,
  ) -> None:
    """
    Calls Qt's 'void QPpmHandler::setOption(ImageOption option, const
    QVariant &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qppmhandler.html#setOption

    Parameters
    ----------

    option : QImageIOHandler.ImageOption
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QPpmHandler::setOption(ImageOption option, const QVariant &value)
    ritual = (
        'ritual_ZN11QPpmHandler9setOptionEN15QImageIOHandler11ImageOptionER'
        'K8QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QPpmHandler9setOptionEN15QImageIOHandler11ImageOp'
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
    Qt's 'QPpmHandler::QPpmHandler()': leans on 'QPpmHandler::read(QImage*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QPpmHandler.__init__' has no cute function yet. Qt's "
        "'QPpmHandler::QPpmHandler()': leans on "
        "'QPpmHandler::read(QImage*)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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
    Calls Qt's 'bool QPpmHandler::read(QImage *image)'.

    Qt's own words: https://doc.qt.io/qt-6/qppmhandler.html#read

    Parameters
    ----------

    image : Optional[QImage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPpmHandler::read(QImage *image)
    return self.uglySide.call(
        'ritual_ZN11QPpmHandler4readEP6QImage', self._addressOf(image),
    )

  @overload(QImage)
  def write(self, image: QImage) -> bool:
    """
    Calls Qt's 'bool QPpmHandler::write(const QImage &image)'.

    Qt's own words: https://doc.qt.io/qt-6/qppmhandler.html#write

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  bool QPpmHandler::write(const QImage &image)
    ritual = 'ritual_ZN11QPpmHandler5writeERK6QImage'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QPpmHandler5writeERK6QImage'
    return self.uglySide.call(ritual, self._valueOf(image))

  @staticmethod
  def readHeader(*__, **_) -> Never:
    """
    Qt's 'bool QPpmHandler::readHeader()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'read_pbm_header'.
    """
    raise NotImplementedError(
        "'QPpmHandler.readHeader' has no cute function yet. Qt's 'bool "
        "QPpmHandler::readHeader()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'read_pbm_header'.")
