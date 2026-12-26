"""
TestQPlatformScreen asks each function of QPlatformScreen what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPoint, QPointF, QRect, Qt
from cutienator.QtGui import QColorSpace, QGuiApplication, QImage
from cutienator.QtGui import QPlatformScreen, QScreen, QTransform, QWindow

from tests.charon_test import CharonTest


class TestQPlatformScreen(CharonTest):
  """The functions of QPlatformScreen."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGuiApplication.primaryScreen().handle()
    self.other = QGuiApplication.primaryScreen().handle()

  def test_platform_screen_for_window(self) -> None:
    """What 'platformScreenForWindow' answers."""
    #  QPlatformScreen *QPlatformScreen::platformScreenForWindow(const
    #      QWindow *window)
    window = QWindow()
    self.assertIsNotNone(QPlatformScreen.platformScreenForWindow(window))
    window2 = QWindow()
    self.assertIsNotNone(QPlatformScreen.platformScreenForWindow(window2))

  def test_angle_between(self) -> None:
    """What 'angleBetween' answers."""
    #  int QPlatformScreen::angleBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b)
    self.assertAnswer(
        QPlatformScreen.angleBetween(
            Qt.ScreenOrientation.PortraitOrientation,
            Qt.ScreenOrientation.InvertedLandscapeOrientation),
        90)
    self.assertAnswer(
        QPlatformScreen.angleBetween(
            Qt.ScreenOrientation.InvertedLandscapeOrientation,
            Qt.ScreenOrientation.InvertedPortraitOrientation),
        90)

  def test_transform_between(self) -> None:
    """What 'transformBetween' answers."""
    #  QTransform QPlatformScreen::transformBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b, const QRect &target)
    self.assertAnswer(
        QPlatformScreen.transformBetween(
            Qt.ScreenOrientation.PortraitOrientation,
            Qt.ScreenOrientation.InvertedLandscapeOrientation,
            QRect(2, 3, 40, 30)),
        QTransform(0.0, 1.0, 0.0, -1.0, 0.0, 0.0, 40.0, 0.0, 1.0))
    self.assertAnswer(
        QPlatformScreen.transformBetween(
            Qt.ScreenOrientation.InvertedLandscapeOrientation,
            Qt.ScreenOrientation.InvertedPortraitOrientation,
            QRect(-5, 10, 25, 15)),
        QTransform(0.0, 1.0, 0.0, -1.0, 0.0, 0.0, 25.0, 0.0, 1.0))

  def test_map_between(self) -> None:
    """What 'mapBetween' answers."""
    #  QRect QPlatformScreen::mapBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b, const QRect &rect)
    self.assertAnswer(
        QPlatformScreen.mapBetween(
            Qt.ScreenOrientation.PortraitOrientation,
            Qt.ScreenOrientation.InvertedLandscapeOrientation,
            QRect(2, 3, 40, 30)),
        QRect(3, 2, 30, 40))
    self.assertAnswer(
        QPlatformScreen.mapBetween(
            Qt.ScreenOrientation.InvertedLandscapeOrientation,
            Qt.ScreenOrientation.InvertedPortraitOrientation,
            QRect(-5, 10, 25, 15)),
        QRect(10, -5, 15, 25))

  def test_is_placeholder(self) -> None:
    """What 'isPlaceholder' answers."""
    one, other = self.one, self.other
    #  bool QPlatformScreen::isPlaceholder() const
    self.assertAnswer(one.isPlaceholder(), False)
    self.assertAnswer(other.isPlaceholder(), False)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QImage::Format QPlatformScreen::format() const
    self.assertAnswer(one.format(), QImage.Format.Format_RGB32)
    self.assertAnswer(other.format(), QImage.Format.Format_RGB32)

  def test_color_space(self) -> None:
    """What 'colorSpace' answers."""
    one, other = self.one, self.other
    #  QColorSpace QPlatformScreen::colorSpace() const
    given = one.colorSpace()
    self.assertIs(type(given), QColorSpace)
    self.assertAnswer(given.primaries(), QColorSpace.Primaries.SRgb)
    self.assertAnswer(
        given.transferFunction(), QColorSpace.TransferFunction.SRgb)
    self.assertAnswer(given.gamma(), 2.309999942779541)
    self.assertAnswer(given.description(), 'sRGB')
    self.assertAnswer(
        given.whitePoint(), QPointF(0.3127100169658661, 0.32902002334594727))
    self.assertAnswer(given.colorModel(), QColorSpace.ColorModel.Rgb)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.isValidTarget(), True)
    self.assertAnswer(
        given.iccProfile(),
        QByteArray(
            b'\x00\x00\x01\xe0\x00\x00\x00\x00\x04@\x00\x00mntrRGB XYZ '
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00acsp\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xf6\xd6'
            b'\x00\x01\x00\x00\x00\x00\xd3-Qt\x06\x0c\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\nrXYZ\x00'
            b'\x00\x00\xfc\x00\x00\x00\x14gXYZ\x00\x00\x01\x10\x00\x00\x00'
            b'\x14bXYZ\x00\x00\x01$\x00\x00\x00\x14wtpt\x00\x00\x018\x00'
            b'\x00\x00\x14cprt\x00\x00\x01L\x00\x00\x00"chad\x00\x00\x01p'
            b'\x00\x00\x00,rTRC\x00\x00\x01\x9c\x00\x00\x00 gTRC\x00\x00'
            b'\x01\x9c\x00\x00\x00 bTRC\x00\x00\x01\x9c\x00\x00\x00 desc'
            b'\x00\x00\x01\xbc\x00\x00\x00$XYZ \x00\x00\x00\x00\x00\x00o'
            b'\x9f\x00\x008\xf4\x00\x00\x03\x91XYZ \x00\x00\x00\x00\x00'
            b'\x00b\x96\x00\x00\xb7\x87\x00\x00\x18\xdcXYZ \x00\x00\x00'
            b'\x00\x00\x00$\xa1\x00\x00\x0f\x85\x00\x00\xb6\xd3XYZ \x00'
            b'\x00\x00\x00\x00\x00\xf3O\x00\x01\x00\x00\x00\x01\x16\xc2mlu'
            b'c\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x0cenUS\x00'
            b'\x00\x00\x06\x00\x00\x00\x1c\x00N\x00/\x00A\x00\x00sf32\x00'
            b'\x00\x00\x00\x00\x01\x0c@\x00\x00\x05\xdd\xff\xff\xf3*\x00'
            b'\x00\x07\x92\x00\x00\xfd\x8f\xff\xff\xfb\xa2\xff\xff\xfd\xa3'
            b'\x00\x00\x03\xda\x00\x00\xc0\x87para\x00\x00\x00\x00\x00\x03'
            b'\x00\x00\x00\x02ff\x00\x00\xf2\xa7\x00\x00\rY\x00\x00\x13'
            b'\xd0\x00\x00\n[mluc\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00'
            b'\x00\x0cenUS\x00\x00\x00\x08\x00\x00\x00\x1c\x00s\x00R\x00G'
            b'\x00B'))
    given = other.colorSpace()
    self.assertIs(type(given), QColorSpace)
    self.assertAnswer(given.primaries(), QColorSpace.Primaries.SRgb)
    self.assertAnswer(
        given.transferFunction(), QColorSpace.TransferFunction.SRgb)
    self.assertAnswer(given.gamma(), 2.309999942779541)
    self.assertAnswer(given.description(), 'sRGB')
    self.assertAnswer(
        given.whitePoint(), QPointF(0.3127100169658661, 0.32902002334594727))
    self.assertAnswer(given.colorModel(), QColorSpace.ColorModel.Rgb)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.isValidTarget(), True)
    self.assertAnswer(
        given.iccProfile(),
        QByteArray(
            b'\x00\x00\x01\xe0\x00\x00\x00\x00\x04@\x00\x00mntrRGB XYZ '
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00acsp\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xf6\xd6'
            b'\x00\x01\x00\x00\x00\x00\xd3-Qt\x06\x0c\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\nrXYZ\x00'
            b'\x00\x00\xfc\x00\x00\x00\x14gXYZ\x00\x00\x01\x10\x00\x00\x00'
            b'\x14bXYZ\x00\x00\x01$\x00\x00\x00\x14wtpt\x00\x00\x018\x00'
            b'\x00\x00\x14cprt\x00\x00\x01L\x00\x00\x00"chad\x00\x00\x01p'
            b'\x00\x00\x00,rTRC\x00\x00\x01\x9c\x00\x00\x00 gTRC\x00\x00'
            b'\x01\x9c\x00\x00\x00 bTRC\x00\x00\x01\x9c\x00\x00\x00 desc'
            b'\x00\x00\x01\xbc\x00\x00\x00$XYZ \x00\x00\x00\x00\x00\x00o'
            b'\x9f\x00\x008\xf4\x00\x00\x03\x91XYZ \x00\x00\x00\x00\x00'
            b'\x00b\x96\x00\x00\xb7\x87\x00\x00\x18\xdcXYZ \x00\x00\x00'
            b'\x00\x00\x00$\xa1\x00\x00\x0f\x85\x00\x00\xb6\xd3XYZ \x00'
            b'\x00\x00\x00\x00\x00\xf3O\x00\x01\x00\x00\x00\x01\x16\xc2mlu'
            b'c\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x0cenUS\x00'
            b'\x00\x00\x06\x00\x00\x00\x1c\x00N\x00/\x00A\x00\x00sf32\x00'
            b'\x00\x00\x00\x00\x01\x0c@\x00\x00\x05\xdd\xff\xff\xf3*\x00'
            b'\x00\x07\x92\x00\x00\xfd\x8f\xff\xff\xfb\xa2\xff\xff\xfd\xa3'
            b'\x00\x00\x03\xda\x00\x00\xc0\x87para\x00\x00\x00\x00\x00\x03'
            b'\x00\x00\x00\x02ff\x00\x00\xf2\xa7\x00\x00\rY\x00\x00\x13'
            b'\xd0\x00\x00\n[mluc\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00'
            b'\x00\x0cenUS\x00\x00\x00\x08\x00\x00\x00\x1c\x00s\x00R\x00G'
            b'\x00B'))

  def test_logical_dpi(self) -> None:
    """What 'logicalDpi' answers."""
    one, other = self.one, self.other
    #  QDpi QPlatformScreen::logicalDpi() const
    self.assertAnswer(one.logicalDpi(), (96.0, 96.0))
    self.assertAnswer(other.logicalDpi(), (96.0, 96.0))

  def test_logical_base_dpi(self) -> None:
    """What 'logicalBaseDpi' answers."""
    one, other = self.one, self.other
    #  QDpi QPlatformScreen::logicalBaseDpi() const
    self.assertAnswer(one.logicalBaseDpi(), (96.0, 96.0))
    self.assertAnswer(other.logicalBaseDpi(), (96.0, 96.0))

  def test_device_pixel_ratio(self) -> None:
    """What 'devicePixelRatio' answers."""
    one, other = self.one, self.other
    #  qreal QPlatformScreen::devicePixelRatio() const
    self.assertAnswer(one.devicePixelRatio(), 1.0)
    self.assertAnswer(other.devicePixelRatio(), 1.0)

  def test_native_orientation(self) -> None:
    """What 'nativeOrientation' answers."""
    one, other = self.one, self.other
    #  Qt::ScreenOrientation QPlatformScreen::nativeOrientation() const
    self.assertAnswer(
        one.nativeOrientation(), Qt.ScreenOrientation.PrimaryOrientation)
    self.assertAnswer(
        other.nativeOrientation(), Qt.ScreenOrientation.PrimaryOrientation)

  def test_windows(self) -> None:
    """What 'windows' answers."""
    one, other = self.one, self.other
    #  QWindowList QPlatformScreen::windows() const
    self.assertEqual(len(one.windows()), 2)
    self.assertEqual(len(other.windows()), 2)

  def test_virtual_siblings(self) -> None:
    """What 'virtualSiblings' answers."""
    one, other = self.one, self.other
    #  QList<QPlatformScreen *> QPlatformScreen::virtualSiblings() const
    self.assertEqual(len(one.virtualSiblings()), 1)
    self.assertEqual(len(other.virtualSiblings()), 1)

  def test_screen(self) -> None:
    """What 'screen' answers."""
    one, other = self.one, self.other
    #  QScreen *QPlatformScreen::screen() const
    self.assertIs(type(one.screen()), QScreen)
    self.assertIs(type(other.screen()), QScreen)

  def test_manufacturer(self) -> None:
    """What 'manufacturer' answers."""
    one, other = self.one, self.other
    #  QString QPlatformScreen::manufacturer() const
    self.assertAnswer(one.manufacturer(), '')
    self.assertAnswer(other.manufacturer(), '')

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QString QPlatformScreen::model() const
    self.assertAnswer(one.model(), '')
    self.assertAnswer(other.model(), '')

  def test_serial_number(self) -> None:
    """What 'serialNumber' answers."""
    one, other = self.one, self.other
    #  QString QPlatformScreen::serialNumber() const
    self.assertAnswer(one.serialNumber(), '')
    self.assertAnswer(other.serialNumber(), '')

  def test_subpixel_antialiasing_type_hint(self) -> None:
    """What 'subpixelAntialiasingTypeHint' answers."""
    one, other = self.one, self.other
    #  QPlatformScreen::SubpixelAntialiasingType
    #      QPlatformScreen::subpixelAntialiasingTypeHint() const
    self.assertAnswer(
        one.subpixelAntialiasingTypeHint(),
        QPlatformScreen.SubpixelAntialiasingType.Subpixel_None)
    self.assertAnswer(
        other.subpixelAntialiasingTypeHint(),
        QPlatformScreen.SubpixelAntialiasingType.Subpixel_None)

  def test_power_state(self) -> None:
    """What 'powerState' answers."""
    one, other = self.one, self.other
    #  QPlatformScreen::PowerState QPlatformScreen::powerState() const
    self.assertAnswer(
        one.powerState(), QPlatformScreen.PowerState.PowerStateOn)
    self.assertAnswer(
        other.powerState(), QPlatformScreen.PowerState.PowerStateOn)

  def test_modes(self) -> None:
    """What 'modes' answers."""
    one, other = self.one, self.other
    #  QList<QPlatformScreen::Mode> QPlatformScreen::modes() const
    self.assertEqual(len(one.modes()), 1)
    self.assertEqual(len(other.modes()), 1)

  def test_current_mode(self) -> None:
    """What 'currentMode' answers."""
    one, other = self.one, self.other
    #  int QPlatformScreen::currentMode() const
    self.assertAnswer(one.currentMode(), 0)
    self.assertAnswer(other.currentMode(), 0)

  def test_preferred_mode(self) -> None:
    """What 'preferredMode' answers."""
    one, other = self.one, self.other
    #  int QPlatformScreen::preferredMode() const
    self.assertAnswer(one.preferredMode(), 0)
    self.assertAnswer(other.preferredMode(), 0)

  def test_set_power_state(self) -> None:
    """What 'setPowerState' answers."""
    one, other = self.one, self.other
    #  void QPlatformScreen::setPowerState(PowerState state)
    one.setPowerState(QPlatformScreen.PowerState.PowerStateStandby)
    other.setPowerState(QPlatformScreen.PowerState.PowerStateOff)

  def test_top_level_at(self) -> None:
    """What 'topLevelAt' answers."""
    one, other = self.one, self.other
    #  QWindow *QPlatformScreen::topLevelAt(const QPoint &point) const
    self.assertIsNone(one.topLevelAt(QPoint(3, -4)))
    self.assertIsNone(other.topLevelAt(QPoint(-7, 5)))

  def test_screen_for_position(self) -> None:
    """What 'screenForPosition' answers."""
    one, other = self.one, self.other
    #  const QPlatformScreen *QPlatformScreen::screenForPosition(const QPoint
    #      &point) const
    self.assertIsNotNone(one.screenForPosition(QPoint(3, -4)))
    self.assertIsNotNone(other.screenForPosition(QPoint(-7, 5)))
