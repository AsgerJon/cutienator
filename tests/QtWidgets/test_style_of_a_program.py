"""
TestStyleOfAProgram builds a style on QStyle itself, the class below them
all, which has Fusion do the work: everything has to look as Fusion draws
it. What a style does to a widget, to the colours and to the program is
asked too. By hand: Charon can make no QStyle, and changes nothing the whole
program shares.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Callable, List, Tuple

from cutienator.QtCore import QPoint, QRect, QSize, Qt
from cutienator.QtGui import QColor, QIcon, QImage, QPainter, QPalette
from cutienator.QtGui import QPixmap
from cutienator.QtWidgets import QApplication, QCheckBox, QCommonStyle
from cutienator.QtWidgets import QComboBox, QLineEdit, QProxyStyle
from cutienator.QtWidgets import QPushButton, QRubberBand, QScrollBar
from cutienator.QtWidgets import QSizePolicy, QSlider, QSpinBox, QStyle
from cutienator.QtWidgets import QStyleFactory, QStyleHintReturnMask
from cutienator.QtWidgets import QStyleOption, QStyleOptionButton
from cutienator.QtWidgets import QStyleOptionRubberBand
from cutienator.QtWidgets import QStyleOptionSpinBox, QStylePainter
from cutienator.QtWidgets import QStylePlugin, QTreeWidget, QVBoxLayout
from cutienator.QtWidgets import QWidget

from tests.called_by_name import asQts
from tests.kept_test import KeptTest

#  What a style has to write.
WRITTEN = (
    'drawPrimitive', 'drawControl', 'drawComplexControl', 'subElementRect',
    'subControlRect', 'hitTestComplexControl', 'pixelMetric',
    'sizeFromContents', 'styleHint', 'standardPixmap', 'standardIcon',
    'generatedIconPixmap', 'layoutSpacing')


def handing(name: str) -> Callable:
  """Gives a function that notes the call and has Fusion do it."""

  def own(self, *args: Any) -> Any:
    """Asks Fusion by the function QStyle has."""
    self.taken.add(name)
    return getattr(QStyle, name)(self.other, *args)

  own.__name__ = name
  return own


def noting(base: type, *args: Any) -> type:
  """Gives a style built on 'base' that notes what it is told to polish, and
  colours the words of the program red."""

  def __init__(self) -> None:
    """It has Fusion behind it."""
    super(made, self).__init__(*args)
    self.taken, self.polished = set(), []
    self.other = QStyleFactory.create('Fusion')

  def polish(self, what: Any) -> None:
    """Notes it, and hands it on."""
    self.polished.append(('polish', what))
    super(made, self).polish(what)
    if isinstance(what, QPalette):
      what.setColor(QPalette.ColorRole.Text, QColor('red'))
    elif isinstance(what, QWidget):
      #  Fusion draws only a part of a bar, and says so to the widget here.
      QStyle.polish(self.other, what)

  def unpolish(self, what: Any) -> None:
    """Notes it, and hands it on."""
    self.polished.append(('unpolish', what))
    super(made, self).unpolish(what)

  def itemTextRect(self, *asked: Any) -> QRect:
    """Notes it, and hands it on."""
    self.taken.add('itemTextRect')
    return super(made, self).itemTextRect(*asked)

  space = {'__module__': __name__, '__qualname__': 'Own', 'polish': polish,
           '__init__': __init__, 'unpolish': unpolish,
           'itemTextRect': itemTextRect}
  if base is QStyle:
    space.update({name: handing(name) for name in WRITTEN})
  made = type(base)('Own%s' % base.__name__, (base,), space)
  return made


class Plugin(QStylePlugin):
  """What gives styles of a program by their names."""

  def create(self, key: str) -> Any:
    """Gives the one it has."""
    return QStyleFactory.create('Fusion') if key == 'mine' else None


class TestStyleOfAProgram(KeptTest):
  """QStyle, QCommonStyle, QProxyStyle, QStylePainter and QStylePlugin."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    cls.app.setCursorFlashTime(0)

  def window(self, style: QStyle) -> Tuple[QImage, List[QSize]]:
    """Gives how some widgets look in a style, and how large they are."""
    out, line = QWidget(), QLineEdit('hay')
    box, tree = QComboBox(), QTreeWidget()
    box.addItem('needle')
    bar = QScrollBar(Qt.Orientation.Horizontal)
    bar.setValue(30)
    tree.setHeaderLabel('straws')
    parts = [QPushButton('press'), QCheckBox('check'), line, box, bar,
             QSlider(Qt.Orientation.Horizontal), QSpinBox(), tree]
    layout = QVBoxLayout(out)
    out.setStyle(style)
    for one in parts:
      one.setStyle(style)
      layout.addWidget(one)
    out.resize(200, 400)
    out.show()
    self.app.processEvents()
    look = out.grab().toImage()
    out.close()
    return look, [one.sizeHint() for one in parts]

  @staticmethod
  def drawn(draw: Callable[[QPainter], None]) -> QImage:
    """Gives a picture of what something draws."""
    out = QImage(90, 40, QImage.Format.Format_RGB32)
    out.fill(QColor('white'))
    painter = QPainter(out)
    draw(painter)
    painter.end()
    return out

  def test_drawn(self) -> None:
    """A window in the style of the program looks as it does in Fusion."""
    own, fusion = noting(QStyle)(), QStyleFactory.create('Fusion')
    look, sizes = self.window(own)
    wanted, given = self.window(fusion)
    self.assertEqual(sizes, given)
    self.assertTrue(look == wanted, 'it looks otherwise')
    self.assertLessEqual({
        'drawPrimitive', 'drawControl', 'drawComplexControl',
        'subElementRect', 'subControlRect', 'pixelMetric', 'styleHint',
        'sizeFromContents', 'itemTextRect'}, own.taken)

  def test_asked(self) -> None:
    """Each question, by the function QStyle has, by that of the style
    itself and by the style of the program."""
    fusion, own = QStyleFactory.create('Fusion'), noting(QStyle)()
    spin, box = QStyleOptionSpinBox(), QSpinBox()
    spin.initFrom(box)
    spin.rect = QRect(0, 0, 80, 30)
    spin.subControls = QStyle.SubControl.SC_All
    spin.stepEnabled = QSpinBox.StepEnabledFlag.StepUpEnabled
    push, plain = QStyleOptionButton(), QStyleOption()
    push.rect, push.text = QRect(0, 0, 80, 30), 'needle'
    plain.rect = QRect(0, 0, 20, 20)
    control, part = QStyle.ComplexControl.CC_SpinBox, QStyle.SubControl
    up = fusion.subControlRect(control, spin, part.SC_SpinBoxUp)
    self.assertTrue(up.isValid())
    kinds, picture = QSizePolicy.ControlType, QPixmap(8, 8)
    picture.fill(QColor('red'))
    for name, args in (
        ('subElementRect', (
            QStyle.SubElement.SE_PushButtonContents, push)),
        ('subControlRect', (control, spin, part.SC_SpinBoxDown)),
        ('hitTestComplexControl', (control, spin, up.center(), None)),
        ('pixelMetric', (QStyle.PixelMetric.PM_ScrollBarExtent,)),
        ('sizeFromContents', (
            QStyle.ContentsType.CT_PushButton, push, QSize(70, 12))),
        ('styleHint', (QStyle.StyleHint.SH_EtchDisabledText,)),
        ('styleHint', (QStyle.StyleHint.SH_ScrollBar_ContextMenu,)),
        ('layoutSpacing', (kinds.PushButton, kinds.PushButton,
                           Qt.Orientation.Horizontal, None, None))):
      with self.subTest(name=name):
        wanted = getattr(fusion, name)(*args)
        self.assertEqual(getattr(QStyle, name)(fusion, *args), wanted)
        self.assertEqual(getattr(own, name)(*args), wanted)
    self.assertEqual(QStyle.hitTestComplexControl(
        fusion, control, spin, up.center()), part.SC_SpinBoxUp)
    size = QSize(16, 16)
    kind = QStyle.StandardPixmap.SP_MessageBoxWarning
    for name, args in (
        ('standardPixmap', (kind, None, None)),
        ('standardIcon', (kind, None, None)),
        ('generatedIconPixmap', (QIcon.Mode.Disabled, picture, plain))):
      with self.subTest(name=name):
        looks = [
            (one.pixmap(size) if isinstance(one, QIcon) else one).toImage()
            for one in (getattr(fusion, name)(*args),
                        getattr(QStyle, name)(fusion, *args),
                        getattr(own, name)(*args))]
        self.assertFalse(looks[0].isNull())
        self.assertTrue(looks[1] == looks[0])
        self.assertTrue(looks[2] == looks[0])
    self.assertFalse(QStyle.generatedIconPixmap(
        fusion, QIcon.Mode.Disabled, picture, plain).toImage()
        == picture.toImage())
    blank = self.drawn(lambda pen: None)
    for name, args in (
        ('drawPrimitive', (
            QStyle.PrimitiveElement.PE_IndicatorArrowUp, plain)),
        ('drawControl', (QStyle.ControlElement.CE_PushButton, push)),
        ('drawComplexControl', (control, spin))):
      with self.subTest(name=name):
        looks = [self.drawn(lambda pen, one=one: one(*args, pen))
                 for one in (
                     getattr(fusion, name), getattr(own, name),
                     lambda *all: getattr(QStyle, name)(fusion, *all))]
        self.assertFalse(looks[0] == blank)
        self.assertTrue(looks[1] == looks[0])
        self.assertTrue(looks[2] == looks[0])

  def test_painter(self) -> None:
    """A painter that has the style of a widget draws as the style."""
    window = QWidget()
    fusion = QStyleFactory.create('Fusion')
    window.setStyle(fusion)
    spin, picture = QStyleOptionSpinBox(), QPixmap(8, 8)
    spin.rect = QRect(0, 0, 80, 30)
    spin.subControls = QStyle.SubControl.SC_All
    picture.fill(QColor('red'))
    box, middle = QRect(0, 0, 90, 40), Qt.AlignmentFlag.AlignCenter.value
    colours, words = QPalette(), QPalette.ColorRole.WindowText
    colours.setColor(words, QColor('blue'))
    for name, args, style in (
        ('drawComplexControl', (QStyle.ComplexControl.CC_SpinBox, spin),
         lambda pen: fusion.drawComplexControl(
             QStyle.ComplexControl.CC_SpinBox, spin, pen, window)),
        ('drawItemText', (box, middle, colours, True, 'needle', words),
         lambda pen: fusion.drawItemText(
             pen, box, middle, colours, True, 'needle', words)),
        ('drawItemPixmap', (box, middle, picture),
         lambda pen: fusion.drawItemPixmap(pen, box, middle, picture))):
      with self.subTest(name=name):
        out = QImage(90, 40, QImage.Format.Format_RGB32)
        out.fill(QColor('white'))
        painter = QStylePainter(out, window)
        self.assertIs(painter.style(), fusion)
        getattr(painter, name)(*args)
        painter.end()
        self.assertTrue(out == self.drawn(style))
        self.assertFalse(out == self.drawn(lambda pen: None))
    self.assertEqual(out.pixelColor(45, 20), QColor('red'))
    self.assertEqual(out.pixelColor(35, 20), QColor('white'))

  def test_words(self) -> None:
    """The room a word takes."""
    fusion, box = QStyleFactory.create('Fusion'), QRect(3, 4, 90, 40)
    sizes, flag = self.app.fontMetrics(), Qt.AlignmentFlag
    flags = flag.AlignRight.value | flag.AlignBottom.value
    wanted = sizes.boundingRect(box, flags, 'hay')
    for one in (QStyle.itemTextRect, QCommonStyle.itemTextRect):
      self.assertEqual(one(fusion, sizes, box, flags, True, 'hay'), wanted)
      self.assertEqual(one(fusion, sizes, box, flags, True, ''), box)
    self.assertLessEqual(abs(wanted.right() - box.right()), 2)

  def test_masks(self) -> None:
    """A hint that gives more than a number: a frame is hollow."""
    option = QStyleOptionRubberBand()
    option.shape = QRubberBand.Shape.Rectangle
    option.rect = QRect(0, 0, 60, 50)
    hint, regions = QStyle.StyleHint.SH_RubberBand_Mask, []
    windows = QStyleFactory.create('Windows')
    if windows is None:
      self.skipTest('this Qt has no style of that name')
    own = self.hinting(QProxyStyle, 'Windows')
    common = self.hinting(QCommonStyle)
    for one, ask in (
        (windows, QStyle.styleHint), (windows, QCommonStyle.styleHint),
        (own, type(own).styleHint), (common, type(common).styleHint)):
      mask = QStyleHintReturnMask()
      self.assertTrue(mask.region.isEmpty())
      answer = ask(one, hint, option, None, mask)
      regions.append((answer, mask.region))
    for answer, region in regions:
      self.assertEqual(answer, 1)
      self.assertTrue(region.contains(QPoint(0, 0)))
      self.assertFalse(region.contains(QPoint(30, 25)))
    self.assertEqual(regions[1], regions[0])
    self.assertEqual(regions[2], regions[0])
    #  That of 'Windows' is a line, that of the style below it is wider.
    self.assertEqual([region.contains(QPoint(2, 2)) for _, region in (
        regions)], [False, False, False, True])
    self.assertEqual((own.hinted, common.hinted), ([hint], [hint]))

  @staticmethod
  def hinting(base: type, *args: Any) -> Any:
    """Gives a style that notes the hints it is asked for."""

    class Own(base):
      """Notes, and hands on."""

      hinted = []  # type: List[Any]

      def styleHint(self, hint: Any, option: Any = None, widget: Any = None,
                    more: Any = None) -> int:
        """Notes it, and hands it on."""
        self.hinted.append(hint)
        return super().styleHint(hint, option, widget, more)

    out = Own(*args)
    del out.hinted[:]
    return out

  def test_a_widget_polished(self) -> None:
    """A widget is made ready for a style, and freed of it."""
    fusion, one = QStyleFactory.create('Fusion'), QPushButton('press')
    hover = Qt.WidgetAttribute.WA_Hover
    for base in (QStyle, QCommonStyle):
      base.polish(fusion, one)
      self.assertTrue(one.testAttribute(hover))
      base.unpolish(fusion, one)
      self.assertFalse(one.testAttribute(hover))
    for base in (QStyle, QCommonStyle, QProxyStyle):
      with self.subTest(base=base.__name__):
        own, button = noting(base)(), QPushButton('press')
        button.setStyle(own)
        button.ensurePolished()
        self.assertIn(('polish', button), own.polished)
        self.assertNotIn(('unpolish', button), own.polished)
        button.setStyle(fusion)
        self.assertIn(('unpolish', button), own.polished)

  def test_a_program_polished(self) -> None:
    """The style of the program is told of it, of its colours, and as it
    goes; also through the style Qt puts over it for a sheet."""
    app, before = self.app, self.app.style().objectName()
    self.addCleanup(app.setStyle, before or 'Fusion')
    self.addCleanup(app.setStyleSheet, '')
    role = QPalette.ColorRole.Text
    for base in (QStyle, QCommonStyle, QProxyStyle):
      with self.subTest(base=base.__name__):
        own = noting(base)()
        told = own.polished
        app.setStyle(own)
        self.assertIs(app.style(), own)
        self.assertIn(('polish', app), told)
        self.assertEqual(app.palette().color(role), QColor('red'))
        app.setStyleSheet('QLabel { color: red; }')
        sheet = app.style()
        self.assertIsNot(sheet, own)
        #  Qt's own style hands these on to the one below it.
        for through in (QStyle, QCommonStyle):
          del told[:]
          colours = QPalette(QColor('blue'))
          through.polish(sheet, colours)
          self.assertEqual(colours.color(role), QColor('red'))
          through.polish(sheet, app)
          through.unpolish(sheet, app)
          self.assertEqual(told[1:], [('polish', app), ('unpolish', app)])
        app.setStyleSheet('')
        del told[:]
        app.setStyle('Fusion')
        self.assertIn(('unpolish', app), told)

  def test_plugin(self) -> None:
    """What gives a style by its name; the factory has no parts."""
    one = Plugin()
    self.assertIsInstance(one.create('mine'), QStyle)
    self.assertIsNone(one.create('other'))
    self.assertTrue(one.inherits('QStylePlugin'))
    with asQts(one):
      self.assertIsInstance(QStylePlugin.create(one, 'mine'), QStyle)
      self.assertIsNone(QStylePlugin.create(one, 'other'))
    self.assertIn('Fusion', [*QStyleFactory(QStyleFactory()).keys()])
