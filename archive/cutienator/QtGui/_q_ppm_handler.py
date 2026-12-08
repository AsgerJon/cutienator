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
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QImageIOHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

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
  call so far, 7 names in all: 'canRead', 'read', 'write', 'option',
  'setOption', 'supportsOption', 'readHeader'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QPpmHandler that Python can
  read are attributes, 6 in all: 'state', 'type', 'width', 'height', 'mcc',
  'subType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member char QPpmHandler::type': a data member of a
    type Python has no way to hand over yet.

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
  - Qt's QPpmHandler has static functions beside functions of the object at
    'canRead'. Through an object, as in C++, a call only a static function
    takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QPpmHandler, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class State(CuteNum):
    """
    The enum 'QPpmHandler::State' of Qt, with the 3 names Qt gives in it.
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
  __qt_class__ = 'QPpmHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPpmHandler, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  state = Field()
  type = Field()
  width = Field()
  height = Field()
  mcc = Field()
  subType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.GET
  def _getState(self) -> State:
    """
    Reads Qt's data member 'QPpmHandler::State QPpmHandler::state'.
    """
    #  reads the data member State QPpmHandler::state
    return QPpmHandler.State(self.uglySide.call(
        'ritual_get_11QPpmHandler5state',
    ))

  @type.GET
  def _getType(self) -> str:
    """
    Reads Qt's data member 'char QPpmHandler::type'.
    """
    #  reads the data member char QPpmHandler::type
    letter = self.uglySide.call('ritual_get_11QPpmHandler4type')
    return letter.decode('latin-1')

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
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPpmHandler7canReadEP9QIODeviceP10QByteArray',
        CuteMixin._addressOf(device), CuteMixin._addressOf(subType),
    )

  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, QByteArray)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QByteArray)
  @overload(NoneType, NoneType)
  def canRead(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QPpmHandler.canRead(...)', which
    calls Qt's 'static bool QPpmHandler::canRead(QIODevice *device,
    QByteArray *subType)'.
    """
    return QPpmHandler.canRead(*args, **kwargs)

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
    ritual = (
        'ritual_ZNK11QPpmHandler6optionEN15QImageIOHandler11ImageOptionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QPpmHandler6optionEN15QImageIOHandler11ImageOpti'
          'onE')
    address = self.uglySide.call(ritual, option.value)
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

  @state.SET
  def _setState(self, value: State) -> None:
    """
    Writes Qt's data member 'QPpmHandler::State QPpmHandler::state'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPpmHandler.State):
      raise TypeException('state', value, QPpmHandler.State)
    #  writes the data member State QPpmHandler::state
    self.uglySide.call('ritual_set_11QPpmHandler5state', value.value)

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPpmHandler::QPpmHandler()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qppmhandler.html#QPpmHandler
    """
    #  QPpmHandler::QPpmHandler()
    self._noteCreation(QPpmHandler, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPpmHandlerC1Ev',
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
    ritual = 'ritual_ZN11QPpmHandler4readEP6QImage'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QPpmHandler4readEP6QImage'
    return self.uglySide.call(ritual, self._addressOf(image))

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

  def readHeader(self) -> bool:
    """
    Calls Qt's 'bool QPpmHandler::readHeader()'.

    Qt's own words: https://doc.qt.io/qt-6/qppmhandler.html#readHeader
    """
    #  bool QPpmHandler::readHeader()
    return self.uglySide.call('ritual_ZN11QPpmHandler10readHeaderEv')
