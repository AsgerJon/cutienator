"""
QWExtra binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qwidget_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QWExtra to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWExtra(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWExtra: a plain Python object standing in front of
  one C++ QWExtra.

  What exists
  -----------

  No function of Qt's QWExtra yet. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QWExtra that Python can read are attributes, 20 in all: 'glContext',
  'proxyWidget', 'style', 'focus_proxy', 'mask', 'styleSheet', 'minw',
  'minh', 'maxw', 'maxh', 'customDpiX', 'customDpiY', 'staticContentsSize',
  'explicitMinSize', 'explicitMaxSize', 'autoFillBackground',
  'nativeChildrenForced', 'inRenderWithPainter', 'hasMask',
  'hasWindowContainer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member void * QWExtra::glContext': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QStyle> QWExtra::style': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget> QWExtra::focus_proxy': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 1 functions Qt declares: 1 the compiler refuses code it writes
  itself for the class, where the file stands, and names no line of the
  ritual.

  What to expect
  --------------

  - The C++ QWExtra is created at the first use, not by 'QWExtra(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWExtra.
  - Each name of Qt's QWExtra that has no cute function yet, '__init__',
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
  __qt_class__ = 'QWExtra'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWExtra, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  glContext = Field()
  proxyWidget = Field()
  style = Field()
  focus_proxy = Field()
  mask = Field()
  styleSheet = Field()
  minw = Field()
  minh = Field()
  maxw = Field()
  maxh = Field()
  customDpiX = Field()
  customDpiY = Field()
  staticContentsSize = Field()
  explicitMinSize = Field()
  explicitMaxSize = Field()
  autoFillBackground = Field()
  nativeChildrenForced = Field()
  inRenderWithPainter = Field()
  hasMask = Field()
  hasWindowContainer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @glContext.GET
  def _getGlContext(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QWExtra::glContext'.
    """
    #  reads the data member void * QWExtra::glContext
    return self.uglySide.call('ritual_get_7QWExtra9glContext')

  @proxyWidget.GET
  def _getProxyWidget(self) -> Optional[QGraphicsProxyWidget]:
    """
    Reads Qt's data member 'QGraphicsProxyWidget * QWExtra::proxyWidget'.
    """
    #  reads the data member QGraphicsProxyWidget * QWExtra::proxyWidget
    address = self.uglySide.call('ritual_get_7QWExtra11proxyWidget')
    from . import QGraphicsProxyWidget
    return QGraphicsProxyWidget._cuteAt(address)

  @style.GET
  def _getStyle(self) -> Optional[QStyle]:
    """
    Reads Qt's data member 'QPointer<QStyle> QWExtra::style'.
    """
    #  reads the data member QPointer<QStyle> QWExtra::style
    address = self.uglySide.call('ritual_get_7QWExtra5style')
    from . import QStyle
    return QStyle._cuteAt(address)

  @focus_proxy.GET
  def _getFocus_proxy(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget> QWExtra::focus_proxy'.
    """
    #  reads the data member QPointer<QWidget> QWExtra::focus_proxy
    address = self.uglySide.call('ritual_get_7QWExtra11focus_proxy')
    from . import QWidget
    return QWidget._cuteAt(address)

  @mask.GET
  def _getMask(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QWExtra::mask' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWExtra. It keeps this object alive while it is held.
    """
    #  reads the data member QRegion QWExtra::mask
    address = self.uglySide.call('ritual_get_7QWExtra4mask')
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @styleSheet.GET
  def _getStyleSheet(self) -> str:
    """
    Reads Qt's data member 'QString QWExtra::styleSheet'.
    """
    #  reads the data member QString QWExtra::styleSheet
    return self.uglySide.call('ritual_get_7QWExtra10styleSheet')

  @minw.GET
  def _getMinw(self) -> int:
    """
    Reads Qt's data member 'qint32 QWExtra::minw'.
    """
    #  reads the data member qint32 QWExtra::minw
    return self.uglySide.call('ritual_get_7QWExtra4minw')

  @minh.GET
  def _getMinh(self) -> int:
    """
    Reads Qt's data member 'qint32 QWExtra::minh'.
    """
    #  reads the data member qint32 QWExtra::minh
    return self.uglySide.call('ritual_get_7QWExtra4minh')

  @maxw.GET
  def _getMaxw(self) -> int:
    """
    Reads Qt's data member 'qint32 QWExtra::maxw'.
    """
    #  reads the data member qint32 QWExtra::maxw
    return self.uglySide.call('ritual_get_7QWExtra4maxw')

  @maxh.GET
  def _getMaxh(self) -> int:
    """
    Reads Qt's data member 'qint32 QWExtra::maxh'.
    """
    #  reads the data member qint32 QWExtra::maxh
    return self.uglySide.call('ritual_get_7QWExtra4maxh')

  @customDpiX.GET
  def _getCustomDpiX(self) -> int:
    """
    Reads Qt's data member 'quint16 QWExtra::customDpiX'.
    """
    #  reads the data member quint16 QWExtra::customDpiX
    return self.uglySide.call('ritual_get_7QWExtra10customDpiX')

  @customDpiY.GET
  def _getCustomDpiY(self) -> int:
    """
    Reads Qt's data member 'quint16 QWExtra::customDpiY'.
    """
    #  reads the data member quint16 QWExtra::customDpiY
    return self.uglySide.call('ritual_get_7QWExtra10customDpiY')

  @staticContentsSize.GET
  def _getStaticContentsSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QWExtra::staticContentsSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWExtra. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QWExtra::staticContentsSize
    address = self.uglySide.call('ritual_get_7QWExtra18staticContentsSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @explicitMinSize.GET
  def _getExplicitMinSize(self) -> int:
    """
    Reads Qt's data member 'uint QWExtra::explicitMinSize'.
    """
    #  reads the data member uint QWExtra::explicitMinSize
    return self.uglySide.call('ritual_get_7QWExtra15explicitMinSize')

  @explicitMaxSize.GET
  def _getExplicitMaxSize(self) -> int:
    """
    Reads Qt's data member 'uint QWExtra::explicitMaxSize'.
    """
    #  reads the data member uint QWExtra::explicitMaxSize
    return self.uglySide.call('ritual_get_7QWExtra15explicitMaxSize')

  @autoFillBackground.GET
  def _getAutoFillBackground(self) -> int:
    """
    Reads Qt's data member 'uint QWExtra::autoFillBackground'.
    """
    #  reads the data member uint QWExtra::autoFillBackground
    return self.uglySide.call('ritual_get_7QWExtra18autoFillBackground')

  @nativeChildrenForced.GET
  def _getNativeChildrenForced(self) -> int:
    """
    Reads Qt's data member 'uint QWExtra::nativeChildrenForced'.
    """
    #  reads the data member uint QWExtra::nativeChildrenForced
    return self.uglySide.call('ritual_get_7QWExtra20nativeChildrenForced')

  @inRenderWithPainter.GET
  def _getInRenderWithPainter(self) -> int:
    """
    Reads Qt's data member 'uint QWExtra::inRenderWithPainter'.
    """
    #  reads the data member uint QWExtra::inRenderWithPainter
    return self.uglySide.call('ritual_get_7QWExtra19inRenderWithPainter')

  @hasMask.GET
  def _getHasMask(self) -> int:
    """
    Reads Qt's data member 'uint QWExtra::hasMask'.
    """
    #  reads the data member uint QWExtra::hasMask
    return self.uglySide.call('ritual_get_7QWExtra7hasMask')

  @hasWindowContainer.GET
  def _getHasWindowContainer(self) -> int:
    """
    Reads Qt's data member 'uint QWExtra::hasWindowContainer'.
    """
    #  reads the data member uint QWExtra::hasWindowContainer
    return self.uglySide.call('ritual_get_7QWExtra18hasWindowContainer')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @proxyWidget.SET
  def _setProxyWidget(self, value: QGraphicsProxyWidget) -> None:
    """
    Writes Qt's data member 'QGraphicsProxyWidget * QWExtra::proxyWidget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphicsProxyWidget
    if not isinstance(value, (QGraphicsProxyWidget, NoneType)):
      raise TypeException(
          'proxyWidget', value, QGraphicsProxyWidget, NoneType)
    #  writes the data member QGraphicsProxyWidget * QWExtra::proxyWidget
    self.uglySide.call(
        'ritual_set_7QWExtra11proxyWidget', self._addressOf(value),
    )

  @mask.SET
  def _setMask(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QWExtra::mask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('mask', value, QRegion)
    #  writes the data member QRegion QWExtra::mask
    self.uglySide.call('ritual_set_7QWExtra4mask', self._valueOf(value))

  @styleSheet.SET
  def _setStyleSheet(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWExtra::styleSheet'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('styleSheet', value, str)
    #  writes the data member QString QWExtra::styleSheet
    self.uglySide.call('ritual_set_7QWExtra10styleSheet', value)

  @minw.SET
  def _setMinw(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QWExtra::minw'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minw', value, int)
    #  writes the data member qint32 QWExtra::minw
    self.uglySide.call('ritual_set_7QWExtra4minw', value)

  @minh.SET
  def _setMinh(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QWExtra::minh'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minh', value, int)
    #  writes the data member qint32 QWExtra::minh
    self.uglySide.call('ritual_set_7QWExtra4minh', value)

  @maxw.SET
  def _setMaxw(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QWExtra::maxw'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxw', value, int)
    #  writes the data member qint32 QWExtra::maxw
    self.uglySide.call('ritual_set_7QWExtra4maxw', value)

  @maxh.SET
  def _setMaxh(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QWExtra::maxh'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxh', value, int)
    #  writes the data member qint32 QWExtra::maxh
    self.uglySide.call('ritual_set_7QWExtra4maxh', value)

  @customDpiX.SET
  def _setCustomDpiX(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QWExtra::customDpiX'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('customDpiX', value, int)
    #  writes the data member quint16 QWExtra::customDpiX
    self.uglySide.call('ritual_set_7QWExtra10customDpiX', value)

  @customDpiY.SET
  def _setCustomDpiY(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QWExtra::customDpiY'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('customDpiY', value, int)
    #  writes the data member quint16 QWExtra::customDpiY
    self.uglySide.call('ritual_set_7QWExtra10customDpiY', value)

  @staticContentsSize.SET
  def _setStaticContentsSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QWExtra::staticContentsSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('staticContentsSize', value, QSize)
    #  writes the data member QSize QWExtra::staticContentsSize
    self.uglySide.call(
        'ritual_set_7QWExtra18staticContentsSize', self._valueOf(value),
    )

  @explicitMinSize.SET
  def _setExplicitMinSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWExtra::explicitMinSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('explicitMinSize', value, int)
    #  writes the data member uint QWExtra::explicitMinSize
    self.uglySide.call('ritual_set_7QWExtra15explicitMinSize', value)

  @explicitMaxSize.SET
  def _setExplicitMaxSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWExtra::explicitMaxSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('explicitMaxSize', value, int)
    #  writes the data member uint QWExtra::explicitMaxSize
    self.uglySide.call('ritual_set_7QWExtra15explicitMaxSize', value)

  @autoFillBackground.SET
  def _setAutoFillBackground(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWExtra::autoFillBackground'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoFillBackground', value, int)
    #  writes the data member uint QWExtra::autoFillBackground
    self.uglySide.call('ritual_set_7QWExtra18autoFillBackground', value)

  @nativeChildrenForced.SET
  def _setNativeChildrenForced(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWExtra::nativeChildrenForced'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nativeChildrenForced', value, int)
    #  writes the data member uint QWExtra::nativeChildrenForced
    self.uglySide.call('ritual_set_7QWExtra20nativeChildrenForced', value)

  @inRenderWithPainter.SET
  def _setInRenderWithPainter(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWExtra::inRenderWithPainter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inRenderWithPainter', value, int)
    #  writes the data member uint QWExtra::inRenderWithPainter
    self.uglySide.call('ritual_set_7QWExtra19inRenderWithPainter', value)

  @hasMask.SET
  def _setHasMask(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWExtra::hasMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasMask', value, int)
    #  writes the data member uint QWExtra::hasMask
    self.uglySide.call('ritual_set_7QWExtra7hasMask', value)

  @hasWindowContainer.SET
  def _setHasWindowContainer(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWExtra::hasWindowContainer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasWindowContainer', value, int)
    #  writes the data member uint QWExtra::hasWindowContainer
    self.uglySide.call('ritual_set_7QWExtra18hasWindowContainer', value)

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
    Qt's 'QWExtra::QWExtra()': the compiler refuses code it writes itself for
    the class, where the file stands, and names no line of the ritual:
    invalid application of 'sizeof' to an incomplete type
    'QWidgetRepaintManager'.
    """
    raise NotImplementedError(
        "'QWExtra.__init__' has no cute function yet. Qt's "
        "'QWExtra::QWExtra()': the compiler refuses code it writes itself "
        "for the class, where the file stands, and names no line of the "
        "ritual: invalid application of 'sizeof' to an incomplete type "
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
