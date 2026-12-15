"""
QGraphicsEffectSource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QGraphicsEffectSource in
#  'QtWidgets/private/qgraphicseffect_p.h', a header ClassGenerator writes
#  no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import Qt, QObject
from . import QGraphicsEffect

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint, QRectF
  from ..QtGui import QPainter, QPixmap
  from . import QGraphicsItem, QStyleOptionGraphicsItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPoint = WAIT['QPoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsEffectSource(QObject):
  """
  The cute side of Qt's QGraphicsEffectSource: what a QGraphicsEffect is put
  on, as the effect sees it. 'QGraphicsEffect.source()' gives it, or None
  for an effect that is on nothing yet. It tells an effect which widget or
  which item that is:

    class Shade(QGraphicsEffect):
      def draw(self, painter: QPainter) -> None:
        source = self.source()
        painter.setOpacity(1.0 if source.widget().isEnabled() else 0.3)
        source.draw(painter)

  It is built on the cute 'QObject', as Qt's QGraphicsEffectSource is built
  on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  its public 'QGraphicsEffect.source()'.

  What exists
  -----------

  Every function Qt's QGraphicsEffectSource offers a program, 8 in all:
  'graphicsItem', 'widget', 'styleOption', 'isPixmap', 'draw', 'update',
  'boundingRect' and 'pixmap'.

  What is left out, and why
  -------------------------

  - 'deviceRect': Qt declares it and defines it nowhere.

  What to expect
  --------------

  - 'widget()' gives the widget and 'graphicsItem()' None, or the other way
    round for an item of a QGraphicsScene.
  - 'draw', 'styleOption', and whatever is asked in the coordinates of the
    device, is for the time Qt draws the effect: inside the 'draw' of the
    effect. Qt answers with nothing at any other time. 'pixmap' of a widget
    raises 'RuntimeError' then, see there.
  - Qt removes it when the effect is put on another widget or item, and
    with the effect, which goes with its widget or item. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++. A program does not remove it:
    'deleteLater' raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsEffectSource'

  #  A program may use a QGraphicsEffectSource and may not make one: Qt
  #  makes it as an effect is put on a widget or an item. So calling the
  #  class raises 'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'the effect'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def graphicsItem(self) -> Optional[QGraphicsItem]:
    """
    Calls Qt's 'const QGraphicsItem *QGraphicsEffectSource::graphicsItem()
    const': the item the effect is put on.

    Returns
    -------

    Optional[QGraphicsItem]
      The cute object standing for what Qt gave back. None when the effect
      is put on a widget.
    """
    #  const QGraphicsItem *QGraphicsEffectSource::graphicsItem() const
    address = self.uglySide.call(
        'ritual_cute_graphics_effect_source_graphics_item')
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  def widget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'const QWidget *QGraphicsEffectSource::widget() const': the
    widget the effect is put on.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when the effect
      is put on an item.
    """
    #  const QWidget *QGraphicsEffectSource::widget() const
    address = self.uglySide.call('ritual_cute_graphics_effect_source_widget')
    from . import QWidget
    return QWidget._cuteAt(address)

  def styleOption(self) -> Optional[QStyleOptionGraphicsItem]:
    """
    Calls Qt's 'const QStyleOption *QGraphicsEffectSource::styleOption()
    const': what an item is being drawn with. Qt fills in which part of it
    shows, 'exposedRect', as the source is drawn.

    Returns
    -------

    Optional[QStyleOptionGraphicsItem]
      A new cute QStyleOptionGraphicsItem around a copy of Qt's own, which
      lives for the drawing alone. Python owns it. None for a widget, and
      for an item that is not being drawn.
    """
    #  const QStyleOption *QGraphicsEffectSource::styleOption() const
    address = self.uglySide.call(
        'ritual_cute_graphics_effect_source_style_option')
    if address is None:
      return None
    from . import QStyleOptionGraphicsItem
    return QStyleOptionGraphicsItem._cuteOwning(address)

  def isPixmap(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsEffectSource::isPixmap() const': whether the
    effect is put on a picture, as a QGraphicsPixmapItem with nothing inside
    it.
    """
    #  bool QGraphicsEffectSource::isPixmap() const
    return self.uglySide.call(
        'ritual_cute_graphics_effect_source_is_pixmap')

  @overload()
  @overload(Qt.CoordinateSystem)
  def boundingRect(
      self,
      system: Qt.CoordinateSystem = Qt.CoordinateSystem.LogicalCoordinates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF
    QGraphicsEffectSource::boundingRect(Qt::CoordinateSystem) const': how
    large the widget or the item is, without the effect.

    Parameters
    ----------

    system : Qt.CoordinateSystem
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CoordinateSystem.LogicalCoordinates.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it. An
      empty one in the coordinates of the device outside of a drawing.
    """
    #  QRectF QGraphicsEffectSource::boundingRect(Qt::CoordinateSystem
    #      coordinateSystem) const
    address = self.uglySide.call(
        'ritual_cute_graphics_effect_source_bounding_rect', system.value)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload()
  @overload(Qt.CoordinateSystem)
  @overload(Qt.CoordinateSystem, QPoint)
  @overload(Qt.CoordinateSystem, NoneType)
  @overload(Qt.CoordinateSystem, QPoint, QGraphicsEffect.PixmapPadMode)
  @overload(Qt.CoordinateSystem, NoneType, QGraphicsEffect.PixmapPadMode)
  def pixmap(
      self,
      system: Qt.CoordinateSystem = Qt.CoordinateSystem.LogicalCoordinates,
      offset: Optional[QPoint] = None,
      mode: QGraphicsEffect.PixmapPadMode =
      QGraphicsEffect.PixmapPadMode.PadToEffectiveBoundingRect,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QGraphicsEffectSource::pixmap(Qt::CoordinateSystem
    system, QPoint *offset, QGraphicsEffect::PixmapPadMode mode) const': the
    widget or the item drawn into a picture, without the effect.

    Parameters
    ----------

    system : Qt.CoordinateSystem
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CoordinateSystem.LogicalCoordinates.

    offset : Optional[QPoint]
      Qt writes into it where the picture belongs. It stays Python's own.
      None for a program that does not ask. May be left out, as in Qt: it
      is then None.

    mode : QGraphicsEffect.PixmapPadMode
      Passed on as its number: how much room is left around. May be left
      out, as in Qt: it is then
      QGraphicsEffect.PixmapPadMode.PadToEffectiveBoundingRect.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      The effect is put on a widget and Qt is not drawing it: Qt reads the
      painter of the drawing without looking, which ended the program.
      'widget().grab()' gives a picture at any time, with the effect.
    """
    #  QPixmap QGraphicsEffectSource::pixmap(Qt::CoordinateSystem system,
    #      QPoint *offset, QGraphicsEffect::PixmapPadMode mode) const
    QGraphicsEffect._checkDrawing(self.uglySide.getAddress(), system)
    address = self.uglySide.call(
        'ritual_cute_graphics_effect_source_pixmap', system.value,
        self._lentAddressOf(offset), mode.value)
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(QPainter)
  def draw(self, painter: QPainter) -> None:
    """
    Calls Qt's 'void QGraphicsEffectSource::draw(QPainter *painter)': draws
    the widget or the item as it is without the effect, as
    'QGraphicsEffect.drawSource' does. For the 'draw' of the effect: at any
    other time an item is not drawn, and a widget is drawn with its effect.

    Parameters
    ----------

    painter : QPainter
      Passed on as the address of its C++ object, which stays Python's own.
    """
    #  void QGraphicsEffectSource::draw(QPainter *painter)
    self.uglySide.call(
        'ritual_cute_graphics_effect_source_draw',
        self._lentAddressOf(painter))

  def update(self) -> None:
    """
    Calls Qt's 'void QGraphicsEffectSource::update()': has the widget or the
    item drawn again soon.
    """
    #  void QGraphicsEffectSource::update()
    self.uglySide.call('ritual_cute_graphics_effect_source_update')
