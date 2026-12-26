"""
TestAskedAsQtDoes calls what Qt calls of the program, of a style, of a
splash screen and of what a reader of the screen asks, the way it goes for
those Qt made itself: Python asks C++, and C++ asks the object. By hand:
Charon leaves the program itself alone, and has no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCore import QByteArray, QCoreApplication, QDataStream
from cutienator.QtCore import QEvent, QFileInfo, QIODevice, QList, QPoint
from cutienator.QtCore import QPointF, QRect, QSize, Qt
from cutienator.QtGui import QAbstractFileIconProvider
from cutienator.QtGui import QAbstractTextDocumentLayout, QAccessible, QColor
from cutienator.QtGui import QFontMetrics, QIcon, QImage, QMouseEvent
from cutienator.QtGui import QPainter, QPaintEvent, QPixmap, QResizeEvent
from cutienator.QtGui import QTextDocument
from cutienator.QtWidgets import QAccessibleWidget, QAccessibleWidgetV2
from cutienator.QtWidgets import QApplication, QFileIconProvider
from cutienator.QtWidgets import QGraphicsSceneMouseEvent, QGraphicsTextItem
from cutienator.QtWidgets import QLabel, QPlainTextDocumentLayout
from cutienator.QtWidgets import QProgressBar, QProgressDialog, QProxyStyle
from cutienator.QtWidgets import QRhiWidget, QSizePolicy, QSplashScreen
from cutienator.QtWidgets import QStyle, QStyleFactory, QStyleHintReturnMask
from cutienator.QtWidgets import QStyleOption, QSystemTrayIcon, QWidget

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts, written

KIND, HINT = QEvent.Type, QStyle.StyleHint
LEFT, FREE = Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier


class TestAskedAsQtDoes(AskedThroughCpp):
  """The program, two styles' worth of questions, and small widgets."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_program(self) -> None:
    """The program hands on an event, and tells its windows of others."""
    heard, base = [], QApplication  # type: Any

    class Own(QWidget):
      """Notes its events."""

      def event(self, event: QEvent) -> bool:
        """Takes one of them."""
        heard.append(event.type())
        return event.type() == KIND.User or super().event(event)

    one = Own()
    with asQts(self.app):
      del heard[:]
      self.assertIs(base.notify(self.app, one, QEvent(KIND.User)), True)
      self.assertEqual(heard, [KIND.User])
      del heard[:]
      #  It takes none of them for its own: QObject knows no more either.
      self.assertIs(
          base.event(self.app, QEvent(KIND.LanguageChange)), False)
      QCoreApplication.sendPostedEvents(one)
    #  A widget that was never shown is made ready on the way.
    self.assertEqual(heard.count(KIND.LanguageChange), 1)

  def test_style(self) -> None:
    """QProxyStyle asks the style it stands before."""
    base, rect = QProxyStyle, QRect(3, 4, 200, 100)
    metrics = QFontMetrics(self.app.font())
    middle = (Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap).value
    said = (metrics, rect, middle, True, 'hay and needle')
    fusion = QStyleFactory.create('Fusion')
    one = QProxyStyle('Fusion')
    with asQts(one):
      place = one.itemTextRect(*said)
      self.assertEqual(place, fusion.itemTextRect(*said))
      self.assertTrue(rect.contains(place))
      other = one.itemTextRect(
          metrics, rect, Qt.AlignmentFlag.AlignLeft.value, True, 'hay')
      self.assertEqual(other.topLeft(), QPoint(3, 4))
      self.assertNotEqual(place, other)
      hint, option = HINT.SH_FocusFrame_Mask, QStyleOption()
      widget = QWidget()
      widget.resize(40, 30)
      mask, other = QStyleHintReturnMask(), QStyleHintReturnMask()
      self.assertEqual(one.styleHint(hint, option, widget, mask), 1)
      fusion.styleHint(hint, option, widget, other)
      #  It is written into what was handed over: a frame with a hole in it.
      self.assertEqual(mask.region, other.region)
      self.assertEqual(mask.region.boundingRect(), QRect(0, 0, 40, 30))
      self.assertFalse(mask.region.contains(QPoint(20, 15)))
    self.asked(base, 'itemTextRect', *said, answer=QRect(1, 2, 3, 4))
    self.asked(base, 'styleHint', hint, option, widget, mask, answer=77)

  def test_style_put_on(self) -> None:
    """QProxyStyle hands the program to the style it stands before."""
    base = QProxyStyle
    below = written(base, polish=None, unpolish=None)
    one = base(below())
    for name in ('polish', 'unpolish'):
      with self.subTest(name=name):
        self.asked(base, name, self.app)
        del below.heard[:]
        with asQts(one):
          getattr(one, name)(self.app)
        (said, (given,)), = below.heard
        self.assertEqual(said, name)
        self.assertIs(given, self.app)

  def test_card(self) -> None:
    """QRhiWidget is told of its size, and that it is to paint."""
    base = QRhiWidget
    self.asked(base, 'releaseResources')
    self.asked(base, 'resizeEvent', QResizeEvent(QSize(7, 8), QSize(5, 6)))
    self.asked(base, 'paintEvent', QPaintEvent(QRect(1, 2, 3, 4)))
    self.asked(base, 'event', QEvent(KIND.Show), answer=True)
    with asQts(written(base)()) as one:
      self.assertIs(base.event(one, QEvent(KIND.User)), True)
      self.assertIs(
          base.event(one, QEvent(KIND.HideToParent)), False)

  def test_read_aloud(self) -> None:
    """What a reader of the screen asks of a widget."""
    base, widget = QAccessibleWidget, QWidget()
    first, second = QLabel('hay', widget), QLabel('needle', widget)
    widget.setObjectName('stack')
    ask = QAccessible.queryAccessibleInterface
    one = base(widget, QAccessible.Role.Grouping, 'stack')
    with asQts(one):
      self.assertEqual(
          [one.indexOfChild(ask(each)) for each in (first, second)], [0, 1])
      self.assertEqual(one.indexOfChild(ask(QLabel())), -1)
      state = one.state()
      self.assertTrue(state.invisible)
      self.assertFalse(state.disabled)
      widget.setEnabled(False)
      self.assertTrue(one.state().disabled)
      kinds = QAccessible.InterfaceType
      self.assertIsNone(one.interface_cast(kinds.TableInterface))
      self.assertTrue(one.interface_cast(kinds.ActionInterface))
    make = (widget,)
    self.asked(base, 'indexOfChild', ask(second), answer=5, make=make)
    state = QAccessible.State()
    state.busy = True
    kind = written(base, state=state)
    with asQts(kind(widget)) as one:
      self.assertTrue(base.state(one).busy)
      self.assertFalse(base.state(one).invisible)
    kinds = QAccessible.Attribute
    keys = QList[QAccessible.Attribute]([kinds.Level, kinds.Locale])
    self.asked(QAccessibleWidgetV2, 'attributeKeys', answer=keys, make=make)
    with asQts(QAccessibleWidgetV2(widget)) as one:
      self.assertEqual([*one.attributeKeys()], [kinds.Locale])

  def test_splash(self) -> None:
    """A splash screen shows its words, and goes at a click."""
    base, picture = QSplashScreen, QPixmap(80, 40)
    picture.fill(QColor('white'))
    one = base(picture)
    one.showMessage(
        '####', Qt.AlignmentFlag.AlignCenter.value, QColor('red'))
    image = QImage(80, 40, QImage.Format.Format_RGB32)
    image.fill(QColor('white'))
    painter = QPainter(image)
    with asQts(one):
      one.drawContents(painter)
      painter.end()
      dots = [image.pixelColor(x, y) for x in range(80) for y in range(40)]
      self.assertTrue([dot for dot in dots if dot.green() < 200])
      self.assertFalse([dot for dot in dots if dot.red() < 200])
      one.show()
      self.assertTrue(one.isVisible())
      at = QPointF(2., 2.)
      one.mousePressEvent(QMouseEvent(
          KIND.MouseButtonPress, at, at, LEFT, LEFT, FREE))
      self.assertFalse(one.isVisible())
      self.assertIs(one.event(QEvent(KIND.HideToParent)), False)
    self.asked(base, 'event', QEvent(KIND.Show), answer=True)
    painter = QPainter(image)
    self.asked(base, 'drawContents', painter)
    painter.end()
    self.asked(base, 'mousePressEvent', QMouseEvent(
        KIND.MouseButtonPress, at, at, LEFT, LEFT, FREE))

  def test_pictures_of_files(self) -> None:
    """A picture for a sort of file, and for one of them."""
    base, picture = QFileIconProvider, QPixmap(8, 8)
    icon = QIcon(picture)
    where = QFileInfo('/hay/needle.txt')
    kind = QAbstractFileIconProvider.IconType.Folder
    own = written(base, icon=icon)
    with asQts(own()) as one:
      for each in (kind, where):
        with self.subTest(each=each):
          self.assertEqual(
              base.icon(one, each).cacheKey(), icon.cacheKey())
    self.assertEqual([args for _, args in own.heard], [(kind,), (where,)])
    kinds, names = type(kind), QStyle.StandardPixmap
    #  Qt's own takes them of the style, one for each sort.
    with asQts(base()) as one:
      for kind, name in ((kinds.Folder, names.SP_DirIcon),
                         (kinds.File, names.SP_FileIcon)):
        with self.subTest(kind=kind):
          drawn = [icon.pixmap(QSize(16, 16)).toImage() for icon in (
              one.icon(kind), self.app.style().standardIcon(name))]
          self.assertEqual(*drawn)

  def test_text_in_a_scene(self) -> None:
    """The mouse goes down on a text, once and twice."""
    for name, kind in (
        ('mousePressEvent', KIND.GraphicsSceneMousePress),
        ('mouseDoubleClickEvent', KIND.GraphicsSceneMouseDoubleClick)):
      event = QGraphicsSceneMouseEvent(kind)
      event.setPos(QPointF(3., 4.))
      self.asked(QGraphicsTextItem, name, event, make=('hay',))

  def test_text_drawn(self) -> None:
    """The layout of a plain text is drawn by its widget, not by itself."""
    document = QTextDocument('hay')
    image = QImage(80, 40, QImage.Format.Format_RGB32)
    image.fill(QColor('white'))
    before, painter = QImage(image), QPainter(image)
    context = QAbstractTextDocumentLayout.PaintContext()
    self.asked(QPlainTextDocumentLayout, 'draw', painter, context,
               make=(document,))
    with asQts(QPlainTextDocumentLayout(document)) as one:
      one.draw(painter, context)
    painter.end()
    self.assertEqual(image, before)

  def test_size_of_a_progress(self) -> None:
    """As large as what is in it, and no less than 200 wide."""
    one, label, bar = QProgressDialog(), QLabel('hay ' * 90), QProgressBar()
    one.setCancelButton(None)
    one.setLabel(label)
    one.setBar(bar)
    metric, style = QStyle.PixelMetric, one.style()
    left, right, below, between = [
        style.pixelMetric(each, None, one) for each in (
            metric.PM_LayoutLeftMargin, metric.PM_LayoutRightMargin,
            metric.PM_LayoutBottomMargin, metric.PM_LayoutVerticalSpacing)]
    with asQts(one):
      found = one.sizeHint()
      label.setText('hay')
      self.assertEqual(one.sizeHint().width(), 200)
      label.setText('hay ' * 90)
    #  'QProgressDialog::sizeHint' counts the margin below twice.
    self.assertEqual(found, QSize(
        label.sizeHint().width() + left + right, 2 * below + between +
        label.sizeHint().height() + bar.sizeHint().height()))
    self.asked(QProgressDialog, 'sizeHint', answer=QSize(5, 6))

  def test_policy_written(self) -> None:
    """All that a QSizePolicy holds goes into one number."""
    kinds = QSizePolicy.Policy
    one = QSizePolicy(kinds.Preferred, kinds.Fixed)
    one.setHorizontalStretch(3)
    one.setVerticalStretch(7)
    one.setHeightForWidth(True)
    out = QByteArray()
    stream = QDataStream(out, QIODevice.OpenModeFlag.WriteOnly)
    self.assertIs(stream << one, stream)
    #  'operator<<' of Qt's qsizepolicy.cpp: each part has its bits.
    wanted = (kinds.Preferred.value | kinds.Fixed.value << 4 | 1 << 8 |
              7 << 16 | 3 << 24)
    self.assertEqual(int.from_bytes(bytes(out), 'big'), wanted)
    #  The stream has a way of its own for all values; this is the class's.
    self.assertIs(one.__rlshift__(stream), stream)
    self.assertEqual(bytes(out)[4:], bytes(out)[:4])

  def test_tray(self) -> None:
    """The icon beside the clock hears an event."""
    self.asked(QSystemTrayIcon, 'event', QEvent(KIND.Show), answer=True)
    with asQts(QSystemTrayIcon()) as one:
      self.assertIs(one.event(QEvent(KIND.User)), True)
      self.assertIs(one.event(QEvent(KIND.Show)), False)
