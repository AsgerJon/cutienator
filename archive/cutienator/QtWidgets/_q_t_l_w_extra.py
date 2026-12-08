"""
QTLWExtra binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qwidget_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTLWExtra to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTLWExtra(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTLWExtra: a plain Python object standing in front of
  one C++ QTLWExtra.

  What exists
  -----------

  No function of Qt's QTLWExtra yet. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QTLWExtra that Python can read are attributes, 20 in all:
  'backingStore', 'sharedPainter', 'window', 'caption', 'iconText', 'role',
  'filePath', 'incw', 'inch', 'basew', 'baseh', 'frameStrut',
  'normalGeometry', 'savedFlags', 'initialScreen', 'opacity',
  'posIncludesFrame', 'sizeAdjusted', 'embedded',
  'explicitContentsMarginsRespectsSafeArea'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QScreen> QTLWExtra::initialScreen':
    a data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 1 functions Qt declares: 1 the compiler refuses code it writes
  itself for the class, where the file stands, and names no line of the
  ritual.

  What to expect
  --------------

  - The C++ QTLWExtra is created at the first use, not by 'QTLWExtra(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTLWExtra.
  - Each name of Qt's QTLWExtra that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTLWExtra'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTLWExtra, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  backingStore = Field()
  sharedPainter = Field()
  window = Field()
  caption = Field()
  iconText = Field()
  role = Field()
  filePath = Field()
  incw = Field()
  inch = Field()
  basew = Field()
  baseh = Field()
  frameStrut = Field()
  normalGeometry = Field()
  savedFlags = Field()
  initialScreen = Field()
  opacity = Field()
  posIncludesFrame = Field()
  sizeAdjusted = Field()
  embedded = Field()
  explicitContentsMarginsRespectsSafeArea = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @backingStore.GET
  def _getBackingStore(self) -> Optional[QBackingStore]:
    """
    Reads Qt's data member 'QBackingStore * QTLWExtra::backingStore'.
    """
    #  reads the data member QBackingStore * QTLWExtra::backingStore
    address = self.uglySide.call('ritual_get_9QTLWExtra12backingStore')
    from ..QtGui import QBackingStore
    return QBackingStore._cuteAt(address)

  @sharedPainter.GET
  def _getSharedPainter(self) -> Optional[QPainter]:
    """
    Reads Qt's data member 'QPainter * QTLWExtra::sharedPainter'.
    """
    #  reads the data member QPainter * QTLWExtra::sharedPainter
    address = self.uglySide.call('ritual_get_9QTLWExtra13sharedPainter')
    from ..QtGui import QPainter
    return QPainter._cuteAt(address)

  @window.GET
  def _getWindow(self) -> Optional[QWidgetWindow]:
    """
    Reads Qt's data member 'QWidgetWindow * QTLWExtra::window'.
    """
    #  reads the data member QWidgetWindow * QTLWExtra::window
    address = self.uglySide.call('ritual_get_9QTLWExtra6window')
    from . import QWidgetWindow
    return QWidgetWindow._cuteAt(address)

  @caption.GET
  def _getCaption(self) -> str:
    """
    Reads Qt's data member 'QString QTLWExtra::caption'.
    """
    #  reads the data member QString QTLWExtra::caption
    return self.uglySide.call('ritual_get_9QTLWExtra7caption')

  @iconText.GET
  def _getIconText(self) -> str:
    """
    Reads Qt's data member 'QString QTLWExtra::iconText'.
    """
    #  reads the data member QString QTLWExtra::iconText
    return self.uglySide.call('ritual_get_9QTLWExtra8iconText')

  @role.GET
  def _getRole(self) -> str:
    """
    Reads Qt's data member 'QString QTLWExtra::role'.
    """
    #  reads the data member QString QTLWExtra::role
    return self.uglySide.call('ritual_get_9QTLWExtra4role')

  @filePath.GET
  def _getFilePath(self) -> str:
    """
    Reads Qt's data member 'QString QTLWExtra::filePath'.
    """
    #  reads the data member QString QTLWExtra::filePath
    return self.uglySide.call('ritual_get_9QTLWExtra8filePath')

  @incw.GET
  def _getIncw(self) -> int:
    """
    Reads Qt's data member 'short QTLWExtra::incw'.
    """
    #  reads the data member short QTLWExtra::incw
    return self.uglySide.call('ritual_get_9QTLWExtra4incw')

  @inch.GET
  def _getInch(self) -> int:
    """
    Reads Qt's data member 'short QTLWExtra::inch'.
    """
    #  reads the data member short QTLWExtra::inch
    return self.uglySide.call('ritual_get_9QTLWExtra4inch')

  @basew.GET
  def _getBasew(self) -> int:
    """
    Reads Qt's data member 'short QTLWExtra::basew'.
    """
    #  reads the data member short QTLWExtra::basew
    return self.uglySide.call('ritual_get_9QTLWExtra5basew')

  @baseh.GET
  def _getBaseh(self) -> int:
    """
    Reads Qt's data member 'short QTLWExtra::baseh'.
    """
    #  reads the data member short QTLWExtra::baseh
    return self.uglySide.call('ritual_get_9QTLWExtra5baseh')

  @frameStrut.GET
  def _getFrameStrut(self) -> QRect:
    """
    Reads Qt's data member 'QRect QTLWExtra::frameStrut' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTLWExtra. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QTLWExtra::frameStrut
    address = self.uglySide.call('ritual_get_9QTLWExtra10frameStrut')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @normalGeometry.GET
  def _getNormalGeometry(self) -> QRect:
    """
    Reads Qt's data member 'QRect QTLWExtra::normalGeometry' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QTLWExtra. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QTLWExtra::normalGeometry
    address = self.uglySide.call('ritual_get_9QTLWExtra14normalGeometry')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @savedFlags.GET
  def _getSavedFlags(self) -> Qt.WindowFlags:
    """
    Reads Qt's data member 'Qt::WindowFlags QTLWExtra::savedFlags'.
    """
    #  reads the data member Qt::WindowFlags QTLWExtra::savedFlags
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_get_9QTLWExtra10savedFlags',
    ))

  @initialScreen.GET
  def _getInitialScreen(self) -> Optional[QScreen]:
    """
    Reads Qt's data member 'QPointer<QScreen> QTLWExtra::initialScreen'.
    """
    #  reads the data member QPointer<QScreen> QTLWExtra::initialScreen
    address = self.uglySide.call('ritual_get_9QTLWExtra13initialScreen')
    from ..QtGui import QScreen
    return QScreen._cuteAt(address)

  @opacity.GET
  def _getOpacity(self) -> int:
    """
    Reads Qt's data member 'uint QTLWExtra::opacity'.
    """
    #  reads the data member uint QTLWExtra::opacity
    return self.uglySide.call('ritual_get_9QTLWExtra7opacity')

  @posIncludesFrame.GET
  def _getPosIncludesFrame(self) -> int:
    """
    Reads Qt's data member 'uint QTLWExtra::posIncludesFrame'.
    """
    #  reads the data member uint QTLWExtra::posIncludesFrame
    return self.uglySide.call('ritual_get_9QTLWExtra16posIncludesFrame')

  @sizeAdjusted.GET
  def _getSizeAdjusted(self) -> int:
    """
    Reads Qt's data member 'uint QTLWExtra::sizeAdjusted'.
    """
    #  reads the data member uint QTLWExtra::sizeAdjusted
    return self.uglySide.call('ritual_get_9QTLWExtra12sizeAdjusted')

  @embedded.GET
  def _getEmbedded(self) -> int:
    """
    Reads Qt's data member 'uint QTLWExtra::embedded'.
    """
    #  reads the data member uint QTLWExtra::embedded
    return self.uglySide.call('ritual_get_9QTLWExtra8embedded')

  @explicitContentsMarginsRespectsSafeArea.GET
  def _getExplicitContentsMarginsRespectsSafeArea(self) -> int:
    """
    Reads Qt's data member 'uint
    QTLWExtra::explicitContentsMarginsRespectsSafeArea'.
    """
    #  reads the data member uint
    #      QTLWExtra::explicitContentsMarginsRespectsSafeArea
    return self.uglySide.call(
        'ritual_get_9QTLWExtra39explicitContentsMarginsRespectsSafeArea',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @backingStore.SET
  def _setBackingStore(self, value: QBackingStore) -> None:
    """
    Writes Qt's data member 'QBackingStore * QTLWExtra::backingStore'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBackingStore
    if not isinstance(value, (QBackingStore, NoneType)):
      raise TypeException('backingStore', value, QBackingStore, NoneType)
    #  writes the data member QBackingStore * QTLWExtra::backingStore
    self.uglySide.call(
        'ritual_set_9QTLWExtra12backingStore', self._addressOf(value),
    )

  @sharedPainter.SET
  def _setSharedPainter(self, value: QPainter) -> None:
    """
    Writes Qt's data member 'QPainter * QTLWExtra::sharedPainter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainter
    if not isinstance(value, (QPainter, NoneType)):
      raise TypeException('sharedPainter', value, QPainter, NoneType)
    #  writes the data member QPainter * QTLWExtra::sharedPainter
    self.uglySide.call(
        'ritual_set_9QTLWExtra13sharedPainter', self._addressOf(value),
    )

  @window.SET
  def _setWindow(self, value: QWidgetWindow) -> None:
    """
    Writes Qt's data member 'QWidgetWindow * QTLWExtra::window'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QWidgetWindow
    if not isinstance(value, (QWidgetWindow, NoneType)):
      raise TypeException('window', value, QWidgetWindow, NoneType)
    #  writes the data member QWidgetWindow * QTLWExtra::window
    self.uglySide.call(
        'ritual_set_9QTLWExtra6window', self._addressOf(value),
    )

  @caption.SET
  def _setCaption(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTLWExtra::caption'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('caption', value, str)
    #  writes the data member QString QTLWExtra::caption
    self.uglySide.call('ritual_set_9QTLWExtra7caption', value)

  @iconText.SET
  def _setIconText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTLWExtra::iconText'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('iconText', value, str)
    #  writes the data member QString QTLWExtra::iconText
    self.uglySide.call('ritual_set_9QTLWExtra8iconText', value)

  @role.SET
  def _setRole(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTLWExtra::role'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('role', value, str)
    #  writes the data member QString QTLWExtra::role
    self.uglySide.call('ritual_set_9QTLWExtra4role', value)

  @filePath.SET
  def _setFilePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTLWExtra::filePath'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('filePath', value, str)
    #  writes the data member QString QTLWExtra::filePath
    self.uglySide.call('ritual_set_9QTLWExtra8filePath', value)

  @incw.SET
  def _setIncw(self, value: int) -> None:
    """
    Writes Qt's data member 'short QTLWExtra::incw'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('incw', value, int)
    #  writes the data member short QTLWExtra::incw
    self.uglySide.call('ritual_set_9QTLWExtra4incw', value)

  @inch.SET
  def _setInch(self, value: int) -> None:
    """
    Writes Qt's data member 'short QTLWExtra::inch'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inch', value, int)
    #  writes the data member short QTLWExtra::inch
    self.uglySide.call('ritual_set_9QTLWExtra4inch', value)

  @basew.SET
  def _setBasew(self, value: int) -> None:
    """
    Writes Qt's data member 'short QTLWExtra::basew'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('basew', value, int)
    #  writes the data member short QTLWExtra::basew
    self.uglySide.call('ritual_set_9QTLWExtra5basew', value)

  @baseh.SET
  def _setBaseh(self, value: int) -> None:
    """
    Writes Qt's data member 'short QTLWExtra::baseh'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('baseh', value, int)
    #  writes the data member short QTLWExtra::baseh
    self.uglySide.call('ritual_set_9QTLWExtra5baseh', value)

  @frameStrut.SET
  def _setFrameStrut(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QTLWExtra::frameStrut'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('frameStrut', value, QRect)
    #  writes the data member QRect QTLWExtra::frameStrut
    self.uglySide.call(
        'ritual_set_9QTLWExtra10frameStrut', self._valueOf(value),
    )

  @normalGeometry.SET
  def _setNormalGeometry(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QTLWExtra::normalGeometry'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('normalGeometry', value, QRect)
    #  writes the data member QRect QTLWExtra::normalGeometry
    self.uglySide.call(
        'ritual_set_9QTLWExtra14normalGeometry', self._valueOf(value),
    )

  @savedFlags.SET
  def _setSavedFlags(self, value: Qt.WindowFlags) -> None:
    """
    Writes Qt's data member 'Qt::WindowFlags QTLWExtra::savedFlags'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowFlags):
      raise TypeException('savedFlags', value, Qt.WindowFlags)
    #  writes the data member Qt::WindowFlags QTLWExtra::savedFlags
    self.uglySide.call('ritual_set_9QTLWExtra10savedFlags', value.value)

  @opacity.SET
  def _setOpacity(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTLWExtra::opacity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('opacity', value, int)
    #  writes the data member uint QTLWExtra::opacity
    self.uglySide.call('ritual_set_9QTLWExtra7opacity', value)

  @posIncludesFrame.SET
  def _setPosIncludesFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTLWExtra::posIncludesFrame'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('posIncludesFrame', value, int)
    #  writes the data member uint QTLWExtra::posIncludesFrame
    self.uglySide.call('ritual_set_9QTLWExtra16posIncludesFrame', value)

  @sizeAdjusted.SET
  def _setSizeAdjusted(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTLWExtra::sizeAdjusted'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sizeAdjusted', value, int)
    #  writes the data member uint QTLWExtra::sizeAdjusted
    self.uglySide.call('ritual_set_9QTLWExtra12sizeAdjusted', value)

  @embedded.SET
  def _setEmbedded(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTLWExtra::embedded'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('embedded', value, int)
    #  writes the data member uint QTLWExtra::embedded
    self.uglySide.call('ritual_set_9QTLWExtra8embedded', value)

  @explicitContentsMarginsRespectsSafeArea.SET
  def _setExplicitContentsMarginsRespectsSafeArea(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QTLWExtra::explicitContentsMarginsRespectsSafeArea'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException(
          'explicitContentsMarginsRespectsSafeArea', value, int)
    #  writes the data member uint
    #      QTLWExtra::explicitContentsMarginsRespectsSafeArea
    self.uglySide.call(
        'ritual_set_9QTLWExtra39explicitContentsMarginsRespectsSafeArea',
        value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QTLWExtra::QTLWExtra()': the compiler refuses code it writes itself
    for the class, where the file stands, and names no line of the ritual:
    invalid application of 'sizeof' to an incomplete type
    'QWidgetRepaintManager'.
    """
    raise NotImplementedError(
        "'QTLWExtra.__init__' has no cute function yet. Qt's "
        "'QTLWExtra::QTLWExtra()': the compiler refuses code it writes "
        "itself for the class, where the file stands, and names no line of "
        "the ritual: invalid application of 'sizeof' to an incomplete type "
        "'QWidgetRepaintManager'.")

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
