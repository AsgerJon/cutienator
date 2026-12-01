"""
QXbmHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qxbmhandler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QXbmHandler to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from . import QImageIOHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant
  from . import QImage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QXbmHandler(QImageIOHandler):
  """
  The cute side of Qt's QXbmHandler: a plain Python object standing in front
  of one C++ QXbmHandler.

  It is built on the cute 'QImageIOHandler', as Qt's QXbmHandler is built on
  Qt's QImageIOHandler, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QXbmHandler that has a ritual and that Python can
  call so far, 6 names in all: 'canRead', 'read', 'write', 'option',
  'setOption', 'supportsOption'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's QXbmHandler that Python can read are attributes, 4 in all: 'state',
  'width', 'height', 'fileName'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QXbmHandler.

  What to expect
  --------------

  - The C++ QXbmHandler is created at the first use, not by
    'QXbmHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXbmHandler.
  - Each name of Qt's QXbmHandler that has no cute function yet, '__init__',
    'readHeader', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QXbmHandler, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class State(CuteNum):
    """
    The enum 'QXbmHandler::State' of Qt, with the 3 names Qt gives in it.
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
  __qt_class__ = 'QXbmHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXbmHandler, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  state = Field()
  width = Field()
  height = Field()
  fileName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.GET
  def _getState(self) -> State:
    """
    Reads Qt's data member 'QXbmHandler::State QXbmHandler::state'.
    """
    #  reads the data member State QXbmHandler::state
    return QXbmHandler.State(self.uglySide.call(
        'ritual_get_11QXbmHandler5state',
    ))

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QXbmHandler::width'.
    """
    #  reads the data member int QXbmHandler::width
    return self.uglySide.call('ritual_get_11QXbmHandler5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QXbmHandler::height'.
    """
    #  reads the data member int QXbmHandler::height
    return self.uglySide.call('ritual_get_11QXbmHandler6height')

  @fileName.GET
  def _getFileName(self) -> str:
    """
    Reads Qt's data member 'QString QXbmHandler::fileName'.
    """
    #  reads the data member QString QXbmHandler::fileName
    return self.uglySide.call('ritual_get_11QXbmHandler8fileName')

  def canRead(self) -> bool:
    """
    Calls Qt's 'bool QXbmHandler::canRead() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxbmhandler.html#canRead
    """
    #  bool QXbmHandler::canRead() const
    return self.uglySide.call('ritual_ZNK11QXbmHandler7canReadEv')

  @overload(QImageIOHandler.ImageOption)
  def option(self, option: QImageIOHandler.ImageOption) -> QVariant:
    """
    Calls Qt's 'QVariant QXbmHandler::option(ImageOption option) const'.

    Qt's own words: https://doc.qt.io/qt-6/qxbmhandler.html#option

    Parameters
    ----------

    option : QImageIOHandler.ImageOption
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QXbmHandler::option(ImageOption option) const
    address = self.uglySide.call(
        'ritual_ZNK11QXbmHandler6optionEN15QImageIOHandler11ImageOptionE',
        option.value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QImageIOHandler.ImageOption)
  def supportsOption(self, option: QImageIOHandler.ImageOption) -> bool:
    """
    Calls Qt's 'bool QXbmHandler::supportsOption(ImageOption option) const'.

    Qt's own words: https://doc.qt.io/qt-6/qxbmhandler.html#supportsOption

    Parameters
    ----------

    option : QImageIOHandler.ImageOption
      Passed on as its number.
    """
    #  bool QXbmHandler::supportsOption(ImageOption option) const
    ritual = (
        'ritual_ZNK11QXbmHandler14supportsOptionEN15QImageIOHandler11ImageO'
        'ptionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QXbmHandler14supportsOptionEN15QImageIOHandler11'
          'ImageOptionE')
    return self.uglySide.call(ritual, option.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: State) -> None:
    """
    Writes Qt's data member 'QXbmHandler::State QXbmHandler::state'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QXbmHandler.State):
      raise TypeException('state', value, QXbmHandler.State)
    #  writes the data member State QXbmHandler::state
    self.uglySide.call('ritual_set_11QXbmHandler5state', value.value)

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXbmHandler::width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QXbmHandler::width
    self.uglySide.call('ritual_set_11QXbmHandler5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXbmHandler::height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QXbmHandler::height
    self.uglySide.call('ritual_set_11QXbmHandler6height', value)

  @fileName.SET
  def _setFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXbmHandler::fileName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileName', value, str)
    #  writes the data member QString QXbmHandler::fileName
    self.uglySide.call('ritual_set_11QXbmHandler8fileName', value)

  @overload(QImageIOHandler.ImageOption, QVariant)
  def setOption(
      self,
      option: QImageIOHandler.ImageOption,
      value: QVariant,
  ) -> None:
    """
    Calls Qt's 'void QXbmHandler::setOption(ImageOption option, const
    QVariant &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qxbmhandler.html#setOption

    Parameters
    ----------

    option : QImageIOHandler.ImageOption
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QXbmHandler::setOption(ImageOption option, const QVariant &value)
    ritual = (
        'ritual_ZN11QXbmHandler9setOptionEN15QImageIOHandler11ImageOptionER'
        'K8QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QXbmHandler9setOptionEN15QImageIOHandler11ImageOp'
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
    Qt's 'QXbmHandler::QXbmHandler()': leans on 'QXbmHandler::readHeader()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QXbmHandler.__init__' has no cute function yet. Qt's "
        "'QXbmHandler::QXbmHandler()': leans on "
        "'QXbmHandler::readHeader()', which Qt's source does not mark for "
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
    Calls Qt's 'bool QXbmHandler::read(QImage *image)'.

    Qt's own words: https://doc.qt.io/qt-6/qxbmhandler.html#read

    Parameters
    ----------

    image : Optional[QImage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QXbmHandler::read(QImage *image)
    return self.uglySide.call(
        'ritual_ZN11QXbmHandler4readEP6QImage', self._addressOf(image),
    )

  @overload(QImage)
  def write(self, image: QImage) -> bool:
    """
    Calls Qt's 'bool QXbmHandler::write(const QImage &image)'.

    Qt's own words: https://doc.qt.io/qt-6/qxbmhandler.html#write

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  bool QXbmHandler::write(const QImage &image)
    ritual = 'ritual_ZN11QXbmHandler5writeERK6QImage'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QXbmHandler5writeERK6QImage'
    return self.uglySide.call(ritual, self._valueOf(image))

  @staticmethod
  def readHeader(*__, **_) -> Never:
    """
    Qt's 'bool QXbmHandler::readHeader()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'read_xbm_header'.
    """
    raise NotImplementedError(
        "'QXbmHandler.readHeader' has no cute function yet. Qt's 'bool "
        "QXbmHandler::readHeader()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'read_xbm_header'.")
