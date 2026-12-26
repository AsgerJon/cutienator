"""
TestQColor asks each function of QColor what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QLatin1String, QStringList, Qt
from cutienator.QtGui import QColor, QGuiApplication, QRgba64

from tests.charon_test import CharonTest


class TestQColor(CharonTest):
  """The functions of QColor."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QColor(12, 34, 56)
    self.other = QColor(200, 100, 50, 128)
    self.empty = QColor()

  def test_from_string(self) -> None:
    """What 'fromString' answers."""
    #  QColor QColor::fromString(QAnyStringView name)
    self.assertAnswer(QColor.fromString('Hello World'), QColor())
    self.assertAnswer(QColor.fromString('abcdefgh'), QColor())

  def test_color_names(self) -> None:
    """What 'colorNames' answers."""
    #  QStringList QColor::colorNames()
    self.assertAnswer(
        QColor.colorNames(),
        QStringList(
            [
                'aliceblue',
                'antiquewhite',
                'aqua',
                'aquamarine',
                'azure',
                'beige',
                'bisque',
                'black',
                'blanchedalmond',
                'blue',
                'blueviolet',
                'brown',
                'burlywood',
                'cadetblue',
                'chartreuse',
                'chocolate',
                'coral',
                'cornflowerblue',
                'cornsilk',
                'crimson',
                'cyan',
                'darkblue',
                'darkcyan',
                'darkgoldenrod',
                'darkgray',
                'darkgreen',
                'darkgrey',
                'darkkhaki',
                'darkmagenta',
                'darkolivegreen',
                'darkorange',
                'darkorchid',
                'darkred',
                'darksalmon',
                'darkseagreen',
                'darkslateblue',
                'darkslategray',
                'darkslategrey',
                'darkturquoise',
                'darkviolet',
                'deeppink',
                'deepskyblue',
                'dimgray',
                'dimgrey',
                'dodgerblue',
                'firebrick',
                'floralwhite',
                'forestgreen',
                'fuchsia',
                'gainsboro',
                'ghostwhite',
                'gold',
                'goldenrod',
                'gray',
                'green',
                'greenyellow',
                'grey',
                'honeydew',
                'hotpink',
                'indianred',
                'indigo',
                'ivory',
                'khaki',
                'lavender',
                'lavenderblush',
                'lawngreen',
                'lemonchiffon',
                'lightblue',
                'lightcoral',
                'lightcyan',
                'lightgoldenrodyellow',
                'lightgray',
                'lightgreen',
                'lightgrey',
                'lightpink',
                'lightsalmon',
                'lightseagreen',
                'lightskyblue',
                'lightslategray',
                'lightslategrey',
                'lightsteelblue',
                'lightyellow',
                'lime',
                'limegreen',
                'linen',
                'magenta',
                'maroon',
                'mediumaquamarine',
                'mediumblue',
                'mediumorchid',
                'mediumpurple',
                'mediumseagreen',
                'mediumslateblue',
                'mediumspringgreen',
                'mediumturquoise',
                'mediumvioletred',
                'midnightblue',
                'mintcream',
                'mistyrose',
                'moccasin',
                'navajowhite',
                'navy',
                'oldlace',
                'olive',
                'olivedrab',
                'orange',
                'orangered',
                'orchid',
                'palegoldenrod',
                'palegreen',
                'paleturquoise',
                'palevioletred',
                'papayawhip',
                'peachpuff',
                'peru',
                'pink',
                'plum',
                'powderblue',
                'purple',
                'red',
                'rosybrown',
                'royalblue',
                'saddlebrown',
                'salmon',
                'sandybrown',
                'seagreen',
                'seashell',
                'sienna',
                'silver',
                'skyblue',
                'slateblue',
                'slategray',
                'slategrey',
                'snow',
                'springgreen',
                'steelblue',
                'tan',
                'teal',
                'thistle',
                'tomato',
                'transparent',
                'turquoise',
                'violet',
                'wheat',
                'white',
                'whitesmoke',
                'yellow',
                'yellowgreen']))

  def test_from_rgb(self) -> None:
    """What 'fromRgb' answers."""
    #  QColor QColor::fromRgb(QRgb rgb)
    self.assertAnswer(QColor.fromRgb(2), QColor(0, 0, 2, 255))
    self.assertAnswer(QColor.fromRgb(3), QColor(0, 0, 3, 255))
    #  QColor QColor::fromRgb(int r, int g, int b, int a)
    self.assertAnswer(QColor.fromRgb(2, 3, 5, 7), QColor(2, 3, 5, 7))
    self.assertAnswer(QColor.fromRgb(3, 5, 7, 2), QColor(3, 5, 7, 2))
    self.assertAnswer(QColor.fromRgb(2, 3, 5), QColor(2, 3, 5, 255))

  def test_from_rgba(self) -> None:
    """What 'fromRgba' answers."""
    #  QColor QColor::fromRgba(QRgb rgba)
    self.assertAnswer(QColor.fromRgba(2), QColor(0, 0, 2, 0))
    self.assertAnswer(QColor.fromRgba(3), QColor(0, 0, 3, 0))

  def test_from_rgb_f(self) -> None:
    """What 'fromRgbF' answers."""
    #  QColor QColor::fromRgbF(float r, float g, float b, float a)
    self.assertAnswer(QColor.fromRgbF(1.5, 0.25, 3.0, -2.5), QColor())
    self.assertAnswer(QColor.fromRgbF(0.25, 3.0, -2.5, 1.5), QColor())

  def test_from_rgba64(self) -> None:
    """What 'fromRgba64' answers."""
    #  QColor QColor::fromRgba64(ushort r, ushort g, ushort b, ushort a)
    self.assertAnswer(
        QColor.fromRgba64(2, 3, 5, 7), QColor.fromRgba64(2, 3, 5, 7))
    self.assertAnswer(
        QColor.fromRgba64(3, 5, 7, 2), QColor.fromRgba64(3, 5, 7, 2))
    self.assertAnswer(
        QColor.fromRgba64(2, 3, 5), QColor.fromRgba64(2, 3, 5, 65535))
    #  QColor QColor::fromRgba64(QRgba64 rgba)
    self.assertAnswer(
        QColor.fromRgba64(QRgba64.fromRgba64(1000, 20000, 300, 65535)),
        QColor.fromRgba64(1000, 20000, 300, 65535))
    self.assertAnswer(
        QColor.fromRgba64(QRgba64.fromRgba64(65535, 128, 4000, 30000)),
        QColor.fromRgba64(65535, 128, 4000, 30000))

  def test_from_hsv(self) -> None:
    """What 'fromHsv' answers."""
    #  QColor QColor::fromHsv(int h, int s, int v, int a)
    self.assertAnswer(QColor.fromHsv(2, 3, 5, 7), QColor.fromHsv(2, 3, 5, 7))
    self.assertAnswer(QColor.fromHsv(3, 5, 7, 2), QColor.fromHsv(3, 5, 7, 2))
    self.assertAnswer(QColor.fromHsv(2, 3, 5), QColor.fromHsv(2, 3, 5, 255))

  def test_from_hsv_f(self) -> None:
    """What 'fromHsvF' answers."""
    #  QColor QColor::fromHsvF(float h, float s, float v, float a)
    self.assertAnswer(QColor.fromHsvF(1.5, 0.25, 3.0, -2.5), QColor())
    self.assertAnswer(QColor.fromHsvF(0.25, 3.0, -2.5, 1.5), QColor())
    self.assertAnswer(QColor.fromHsvF(1.5, 0.25, 3.0), QColor())

  def test_from_cmyk_f(self) -> None:
    """What 'fromCmykF' answers."""
    #  QColor QColor::fromCmykF(float c, float m, float y, float k, float a)
    self.assertAnswer(QColor.fromCmykF(1.5, 0.25, 3.0, -2.5, 1.5), QColor())
    self.assertAnswer(QColor.fromCmykF(0.25, 3.0, -2.5, 1.5, 0.25), QColor())
    self.assertAnswer(QColor.fromCmykF(1.5, 0.25, 3.0, -2.5), QColor())

  def test_from_hsl(self) -> None:
    """What 'fromHsl' answers."""
    #  QColor QColor::fromHsl(int h, int s, int l, int a)
    self.assertAnswer(QColor.fromHsl(2, 3, 5, 7), QColor.fromHsl(2, 3, 5, 7))
    self.assertAnswer(QColor.fromHsl(3, 5, 7, 2), QColor.fromHsl(3, 5, 7, 2))
    self.assertAnswer(QColor.fromHsl(2, 3, 5), QColor.fromHsl(2, 3, 5, 255))

  def test_from_hsl_f(self) -> None:
    """What 'fromHslF' answers."""
    #  QColor QColor::fromHslF(float h, float s, float l, float a)
    self.assertAnswer(QColor.fromHslF(1.5, 0.25, 3.0, -2.5), QColor())
    self.assertAnswer(QColor.fromHslF(0.25, 3.0, -2.5, 1.5), QColor())
    self.assertAnswer(QColor.fromHslF(1.5, 0.25, 3.0), QColor())

  def test_is_valid_color(self) -> None:
    """What 'isValidColor' answers."""
    #  bool QColor::isValidColor(const QString &name)
    self.assertAnswer(QColor.isValidColor('Hello World'), False)
    self.assertAnswer(QColor.isValidColor('abcdefgh'), False)
    self.assertAnswer(QColor.isValidColor('x=1; y=2'), False)
    self.assertAnswer(QColor.isValidColor('Hello World'), False)
    #  bool QColor::isValidColor(QLatin1StringView a0)
    self.assertAnswer(
        QColor.isValidColor(QLatin1String('Hello World')), False)
    self.assertAnswer(QColor.isValidColor(QLatin1String('abcdefgh')), False)
    self.assertAnswer(QColor.isValidColor(QLatin1String('x=1; y=2')), False)
    self.assertAnswer(
        QColor.isValidColor(QLatin1String('Hello World')), False)

  def test_is_valid_color_name(self) -> None:
    """What 'isValidColorName' answers."""
    #  bool QColor::isValidColorName(QAnyStringView a0)
    self.assertAnswer(QColor.isValidColorName('Hello World'), False)
    self.assertAnswer(QColor.isValidColorName('abcdefgh'), False)
    self.assertAnswer(QColor.isValidColorName('x=1; y=2'), False)
    self.assertAnswer(QColor.isValidColorName('Hello World'), False)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QColor::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QColor::name(NameFormat format) const
    self.assertAnswer(one.name(QColor.NameFormat.HexArgb), '#ff0c2238')
    self.assertAnswer(other.name(QColor.NameFormat.HexArgb), '#80c86432')
    self.assertAnswer(one.name(), '#0c2238')

  def test_spec(self) -> None:
    """What 'spec' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Spec QColor::spec() const
    self.assertAnswer(one.spec(), QColor.Spec.Rgb)
    self.assertAnswer(other.spec(), QColor.Spec.Rgb)
    self.assertAnswer(empty.spec(), QColor.Spec.Invalid)

  def test_alpha(self) -> None:
    """What 'alpha' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::alpha() const
    self.assertAnswer(one.alpha(), 255)
    self.assertAnswer(other.alpha(), 128)
    self.assertAnswer(empty.alpha(), 255)

  def test_alpha_f(self) -> None:
    """What 'alphaF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::alphaF() const
    self.assertAnswer(one.alphaF(), 1.0)
    self.assertAnswer(other.alphaF(), 0.501960813999176)
    self.assertAnswer(empty.alphaF(), 1.0)

  def test_red(self) -> None:
    """What 'red' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::red() const
    self.assertAnswer(one.red(), 12)
    self.assertAnswer(other.red(), 200)
    self.assertAnswer(empty.red(), 0)

  def test_green(self) -> None:
    """What 'green' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::green() const
    self.assertAnswer(one.green(), 34)
    self.assertAnswer(other.green(), 100)
    self.assertAnswer(empty.green(), 0)

  def test_blue(self) -> None:
    """What 'blue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::blue() const
    self.assertAnswer(one.blue(), 56)
    self.assertAnswer(other.blue(), 50)
    self.assertAnswer(empty.blue(), 0)

  def test_red_f(self) -> None:
    """What 'redF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::redF() const
    self.assertAnswer(one.redF(), 0.0470588244497776)
    self.assertAnswer(other.redF(), 0.7843137383460999)
    self.assertAnswer(empty.redF(), 0.0)

  def test_green_f(self) -> None:
    """What 'greenF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::greenF() const
    self.assertAnswer(one.greenF(), 0.13333334028720856)
    self.assertAnswer(other.greenF(), 0.3921568691730499)
    self.assertAnswer(empty.greenF(), 0.0)

  def test_blue_f(self) -> None:
    """What 'blueF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::blueF() const
    self.assertAnswer(one.blueF(), 0.21960784494876862)
    self.assertAnswer(other.blueF(), 0.19607843458652496)
    self.assertAnswer(empty.blueF(), 0.0)

  def test_rgba64(self) -> None:
    """What 'rgba64' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRgba64 QColor::rgba64() const
    self.assertAnswer(
        one.rgba64(), QRgba64.fromRgba64(3084, 8738, 14392, 65535))
    self.assertAnswer(
        other.rgba64(), QRgba64.fromRgba64(51400, 25700, 12850, 32896))
    self.assertAnswer(empty.rgba64(), QRgba64.fromRgba64(0, 0, 0, 65535))

  def test_rgba(self) -> None:
    """What 'rgba' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRgb QColor::rgba() const
    self.assertAnswer(one.rgba(), 4278985272)
    self.assertAnswer(other.rgba(), 2160616498)
    self.assertAnswer(empty.rgba(), 4278190080)

  def test_rgb(self) -> None:
    """What 'rgb' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRgb QColor::rgb() const
    self.assertAnswer(one.rgb(), 4278985272)
    self.assertAnswer(other.rgb(), 4291322930)
    self.assertAnswer(empty.rgb(), 4278190080)

  def test_hue(self) -> None:
    """What 'hue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::hue() const
    self.assertAnswer(one.hue(), 210)
    self.assertAnswer(other.hue(), 20)
    self.assertAnswer(empty.hue(), 0)

  def test_saturation(self) -> None:
    """What 'saturation' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::saturation() const
    self.assertAnswer(one.saturation(), 200)
    self.assertAnswer(other.saturation(), 191)
    self.assertAnswer(empty.saturation(), 0)

  def test_hsv_hue(self) -> None:
    """What 'hsvHue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::hsvHue() const
    self.assertAnswer(one.hsvHue(), 210)
    self.assertAnswer(other.hsvHue(), 20)
    self.assertAnswer(empty.hsvHue(), 0)

  def test_hsv_saturation(self) -> None:
    """What 'hsvSaturation' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::hsvSaturation() const
    self.assertAnswer(one.hsvSaturation(), 200)
    self.assertAnswer(other.hsvSaturation(), 191)
    self.assertAnswer(empty.hsvSaturation(), 0)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::value() const
    self.assertAnswer(one.value(), 56)
    self.assertAnswer(other.value(), 200)
    self.assertAnswer(empty.value(), 0)

  def test_hue_f(self) -> None:
    """What 'hueF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::hueF() const
    self.assertAnswer(one.hueF(), 0.5833333134651184)
    self.assertAnswer(other.hueF(), 0.0555555559694767)
    self.assertAnswer(empty.hueF(), 0.0)

  def test_saturation_f(self) -> None:
    """What 'saturationF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::saturationF() const
    self.assertAnswer(one.saturationF(), 0.7857175469398499)
    self.assertAnswer(other.saturationF(), 0.7499961853027344)
    self.assertAnswer(empty.saturationF(), 0.0)

  def test_hsv_hue_f(self) -> None:
    """What 'hsvHueF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::hsvHueF() const
    self.assertAnswer(one.hsvHueF(), 0.5833333134651184)
    self.assertAnswer(other.hsvHueF(), 0.0555555559694767)
    self.assertAnswer(empty.hsvHueF(), 0.0)

  def test_hsv_saturation_f(self) -> None:
    """What 'hsvSaturationF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::hsvSaturationF() const
    self.assertAnswer(one.hsvSaturationF(), 0.7857175469398499)
    self.assertAnswer(other.hsvSaturationF(), 0.7499961853027344)
    self.assertAnswer(empty.hsvSaturationF(), 0.0)

  def test_value_f(self) -> None:
    """What 'valueF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::valueF() const
    self.assertAnswer(one.valueF(), 0.21960784494876862)
    self.assertAnswer(other.valueF(), 0.7843137383460999)
    self.assertAnswer(empty.valueF(), 0.0)

  def test_cyan(self) -> None:
    """What 'cyan' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::cyan() const
    self.assertAnswer(one.cyan(), 200)
    self.assertAnswer(other.cyan(), 0)
    self.assertAnswer(empty.cyan(), 0)

  def test_magenta(self) -> None:
    """What 'magenta' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::magenta() const
    self.assertAnswer(one.magenta(), 100)
    self.assertAnswer(other.magenta(), 128)
    self.assertAnswer(empty.magenta(), 0)

  def test_yellow(self) -> None:
    """What 'yellow' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::yellow() const
    self.assertAnswer(one.yellow(), 0)
    self.assertAnswer(other.yellow(), 191)
    self.assertAnswer(empty.yellow(), 0)

  def test_black(self) -> None:
    """What 'black' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::black() const
    self.assertAnswer(one.black(), 199)
    self.assertAnswer(other.black(), 55)
    self.assertAnswer(empty.black(), 0)

  def test_cyan_f(self) -> None:
    """What 'cyanF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::cyanF() const
    self.assertAnswer(one.cyanF(), 0.7857175469398499)
    self.assertAnswer(other.cyanF(), 0.0)
    self.assertAnswer(empty.cyanF(), 0.0)

  def test_magenta_f(self) -> None:
    """What 'magentaF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::magentaF() const
    self.assertAnswer(one.magentaF(), 0.3928587734699249)
    self.assertAnswer(other.magentaF(), 0.5000076293945312)
    self.assertAnswer(empty.magentaF(), 0.0)

  def test_yellow_f(self) -> None:
    """What 'yellowF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::yellowF() const
    self.assertAnswer(one.yellowF(), 0.0)
    self.assertAnswer(other.yellowF(), 0.7499961853027344)
    self.assertAnswer(empty.yellowF(), 0.0)

  def test_black_f(self) -> None:
    """What 'blackF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::blackF() const
    self.assertAnswer(one.blackF(), 0.7803921699523926)
    self.assertAnswer(other.blackF(), 0.21568627655506134)
    self.assertAnswer(empty.blackF(), 0.0)

  def test_hsl_hue(self) -> None:
    """What 'hslHue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::hslHue() const
    self.assertAnswer(one.hslHue(), 210)
    self.assertAnswer(other.hslHue(), 20)
    self.assertAnswer(empty.hslHue(), 0)

  def test_hsl_saturation(self) -> None:
    """What 'hslSaturation' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::hslSaturation() const
    self.assertAnswer(one.hslSaturation(), 165)
    self.assertAnswer(other.hslSaturation(), 153)
    self.assertAnswer(empty.hslSaturation(), 0)

  def test_lightness(self) -> None:
    """What 'lightness' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QColor::lightness() const
    self.assertAnswer(one.lightness(), 34)
    self.assertAnswer(other.lightness(), 125)
    self.assertAnswer(empty.lightness(), 0)

  def test_hsl_hue_f(self) -> None:
    """What 'hslHueF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::hslHueF() const
    self.assertAnswer(one.hslHueF(), 0.5833333134651184)
    self.assertAnswer(other.hslHueF(), 0.0555555559694767)
    self.assertAnswer(empty.hslHueF(), 0.0)

  def test_hsl_saturation_f(self) -> None:
    """What 'hslSaturationF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::hslSaturationF() const
    self.assertAnswer(one.hslSaturationF(), 0.6470588445663452)
    self.assertAnswer(other.hslSaturationF(), 0.6000000238418579)
    self.assertAnswer(empty.hslSaturationF(), 0.0)

  def test_lightness_f(self) -> None:
    """What 'lightnessF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QColor::lightnessF() const
    self.assertAnswer(one.lightnessF(), 0.13333334028720856)
    self.assertAnswer(other.lightnessF(), 0.4901960790157318)
    self.assertAnswer(empty.lightnessF(), 0.0)

  def test_to_rgb(self) -> None:
    """What 'toRgb' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QColor QColor::toRgb() const
    self.assertAnswer(one.toRgb(), QColor(12, 34, 56, 255))
    self.assertAnswer(other.toRgb(), QColor(200, 100, 50, 128))
    self.assertAnswer(empty.toRgb(), QColor())

  def test_to_hsv(self) -> None:
    """What 'toHsv' answers."""
    empty = self.empty
    #  QColor QColor::toHsv() const
    self.assertAnswer(empty.toHsv(), QColor())

  def test_to_cmyk(self) -> None:
    """What 'toCmyk' answers."""
    empty = self.empty
    #  QColor QColor::toCmyk() const
    self.assertAnswer(empty.toCmyk(), QColor())

  def test_to_hsl(self) -> None:
    """What 'toHsl' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QColor QColor::toHsl() const
    self.assertAnswer(one.toHsl(), QColor.fromHsl(210, 165, 34, 255))
    self.assertAnswer(other.toHsl(), QColor.fromHsl(20, 153, 125, 128))
    self.assertAnswer(empty.toHsl(), QColor())

  def test_to_extended_rgb(self) -> None:
    """What 'toExtendedRgb' answers."""
    empty = self.empty
    #  QColor QColor::toExtendedRgb() const
    self.assertAnswer(empty.toExtendedRgb(), QColor())

  def test_convert_to(self) -> None:
    """What 'convertTo' answers."""
    one = self.one
    #  QColor QColor::convertTo(Spec colorSpec) const
    self.assertAnswer(
        one.convertTo(QColor.Spec.Rgb), QColor(12, 34, 56, 255))

  def test_lighter(self) -> None:
    """What 'lighter' answers."""
    one, other = self.one, self.other
    #  QColor QColor::lighter(int f) const
    self.assertAnswer(one.lighter(2), QColor.fromRgba64(61, 174, 287, 65535))
    self.assertAnswer(
        other.lighter(3), QColor.fromRgba64(1542, 771, 386, 32896))
    self.assertAnswer(one.lighter(), QColor(18, 51, 84, 255))

  def test_darker(self) -> None:
    """What 'darker' answers."""
    one, other = self.one, self.other
    #  QColor QColor::darker(int f) const
    self.assertAnswer(one.darker(2), QColor(255, 255, 255, 255))
    self.assertAnswer(other.darker(3), QColor(255, 255, 255, 128))
    self.assertAnswer(one.darker(), QColor(6, 17, 28, 255))

  def test_set_named_color(self) -> None:
    """What 'setNamedColor' answers."""
    one, other = self.one, self.other
    #  void QColor::setNamedColor(const QString &name)
    one.setNamedColor('Hello World')
    self.assertAnswer(one, QColor())
    other.setNamedColor('abcdefgh')
    self.assertAnswer(other, QColor())
    #  void QColor::setNamedColor(QLatin1StringView name)
    one.setNamedColor(QLatin1String('Hello World'))
    self.assertAnswer(one, QColor())
    other.setNamedColor(QLatin1String('abcdefgh'))
    self.assertAnswer(other, QColor())

  def test_set_alpha(self) -> None:
    """What 'setAlpha' answers."""
    one, other = self.one, self.other
    #  void QColor::setAlpha(int alpha)
    one.setAlpha(2)
    self.assertAnswer(one, QColor(12, 34, 56, 2))
    other.setAlpha(3)
    self.assertAnswer(other, QColor(200, 100, 50, 3))

  def test_set_alpha_f(self) -> None:
    """What 'setAlphaF' answers."""
    one, other = self.one, self.other
    #  void QColor::setAlphaF(float alpha)
    one.setAlphaF(1.5)
    self.assertAnswer(one, QColor(12, 34, 56, 255))
    other.setAlphaF(0.25)
    self.assertAnswer(other, QColor.fromRgba64(51400, 25700, 12850, 16384))

  def test_set_red(self) -> None:
    """What 'setRed' answers."""
    one, other = self.one, self.other
    #  void QColor::setRed(int red)
    one.setRed(2)
    self.assertAnswer(one, QColor(2, 34, 56, 255))
    other.setRed(3)
    self.assertAnswer(other, QColor(3, 100, 50, 128))

  def test_set_green(self) -> None:
    """What 'setGreen' answers."""
    one, other = self.one, self.other
    #  void QColor::setGreen(int green)
    one.setGreen(2)
    self.assertAnswer(one, QColor(12, 2, 56, 255))
    other.setGreen(3)
    self.assertAnswer(other, QColor(200, 3, 50, 128))

  def test_set_blue(self) -> None:
    """What 'setBlue' answers."""
    one, other = self.one, self.other
    #  void QColor::setBlue(int blue)
    one.setBlue(2)
    self.assertAnswer(one, QColor(12, 34, 2, 255))
    other.setBlue(3)
    self.assertAnswer(other, QColor(200, 100, 3, 128))

  def test_set_red_f(self) -> None:
    """What 'setRedF' answers."""
    one, other = self.one, self.other
    #  void QColor::setRedF(float red)
    one.setRedF(1.5)
    other.setRedF(0.25)
    self.assertAnswer(other, QColor.fromRgba64(16384, 25700, 12850, 32896))

  def test_set_green_f(self) -> None:
    """What 'setGreenF' answers."""
    one, other = self.one, self.other
    #  void QColor::setGreenF(float green)
    one.setGreenF(1.5)
    other.setGreenF(0.25)
    self.assertAnswer(other, QColor.fromRgba64(51400, 16384, 12850, 32896))

  def test_set_blue_f(self) -> None:
    """What 'setBlueF' answers."""
    one, other = self.one, self.other
    #  void QColor::setBlueF(float blue)
    one.setBlueF(1.5)
    other.setBlueF(0.25)
    self.assertAnswer(other, QColor.fromRgba64(51400, 25700, 16384, 32896))

  def test_set_rgb(self) -> None:
    """What 'setRgb' answers."""
    one, other = self.one, self.other
    #  void QColor::setRgb(int r, int g, int b, int a)
    one.setRgb(2, 3, 5, 7)
    self.assertAnswer(one, QColor(2, 3, 5, 7))
    other.setRgb(3, 5, 7, 2)
    self.assertAnswer(other, QColor(3, 5, 7, 2))
    one.setRgb(2, 3, 5)
    self.assertAnswer(one, QColor(2, 3, 5, 255))
    #  void QColor::setRgb(QRgb rgb)
    one.setRgb(2)
    self.assertAnswer(one, QColor(0, 0, 2, 255))
    other.setRgb(3)
    self.assertAnswer(other, QColor(0, 0, 3, 255))

  def test_set_rgb_f(self) -> None:
    """What 'setRgbF' answers."""
    one, other = self.one, self.other
    #  void QColor::setRgbF(float r, float g, float b, float a)
    one.setRgbF(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one, QColor())
    other.setRgbF(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other, QColor())
    one.setRgbF(1.5, 0.25, 3.0)

  def test_set_rgba64(self) -> None:
    """What 'setRgba64' answers."""
    one, other = self.one, self.other
    #  void QColor::setRgba64(QRgba64 rgba)
    one.setRgba64(QRgba64.fromRgba64(1000, 20000, 300, 65535))
    self.assertAnswer(one, QColor.fromRgba64(1000, 20000, 300, 65535))
    other.setRgba64(QRgba64.fromRgba64(65535, 128, 4000, 30000))
    self.assertAnswer(other, QColor.fromRgba64(65535, 128, 4000, 30000))

  def test_set_rgba(self) -> None:
    """What 'setRgba' answers."""
    one, other = self.one, self.other
    #  void QColor::setRgba(QRgb rgba)
    one.setRgba(2)
    self.assertAnswer(one, QColor(0, 0, 2, 0))
    other.setRgba(3)
    self.assertAnswer(other, QColor(0, 0, 3, 0))

  def test_set_hsv(self) -> None:
    """What 'setHsv' answers."""
    one, other = self.one, self.other
    #  void QColor::setHsv(int h, int s, int v, int a)
    one.setHsv(2, 3, 5, 7)
    self.assertAnswer(one, QColor.fromHsv(2, 3, 5, 7))
    other.setHsv(3, 5, 7, 2)
    self.assertAnswer(other, QColor.fromHsv(3, 5, 7, 2))
    one.setHsv(2, 3, 5)
    self.assertAnswer(one, QColor.fromHsv(2, 3, 5, 255))

  def test_set_hsv_f(self) -> None:
    """What 'setHsvF' answers."""
    one, other = self.one, self.other
    #  void QColor::setHsvF(float h, float s, float v, float a)
    one.setHsvF(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one, QColor())
    other.setHsvF(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other, QColor())
    one.setHsvF(1.5, 0.25, 3.0)
    self.assertAnswer(one, QColor())

  def test_set_cmyk(self) -> None:
    """What 'setCmyk' answers."""
    one, other = self.one, self.other
    #  void QColor::setCmyk(int c, int m, int y, int k, int a)
    one.setCmyk(2, 3, 5, 7, 2)
    other.setCmyk(3, 5, 7, 2, 3)
    one.setCmyk(2, 3, 5, 7)

  def test_set_cmyk_f(self) -> None:
    """What 'setCmykF' answers."""
    one, other = self.one, self.other
    #  void QColor::setCmykF(float c, float m, float y, float k, float a)
    one.setCmykF(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(one, QColor())
    other.setCmykF(0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(other, QColor())
    one.setCmykF(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one, QColor())

  def test_set_hsl(self) -> None:
    """What 'setHsl' answers."""
    one, other = self.one, self.other
    #  void QColor::setHsl(int h, int s, int l, int a)
    one.setHsl(2, 3, 5, 7)
    self.assertAnswer(one, QColor.fromHsl(2, 3, 5, 7))
    other.setHsl(3, 5, 7, 2)
    self.assertAnswer(other, QColor.fromHsl(3, 5, 7, 2))
    one.setHsl(2, 3, 5)
    self.assertAnswer(one, QColor.fromHsl(2, 3, 5, 255))

  def test_set_hsl_f(self) -> None:
    """What 'setHslF' answers."""
    one, other = self.one, self.other
    #  void QColor::setHslF(float h, float s, float l, float a)
    one.setHslF(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one, QColor())
    other.setHslF(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other, QColor())
    one.setHslF(1.5, 0.25, 3.0)
    self.assertAnswer(one, QColor())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QColor::operator==(const QColor &c) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QColor(200, 100, 50, 128), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QColor::operator!=(const QColor &c) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QColor(200, 100, 50, 128), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QColor &a1)
    self.assertAnswer(
        self.written(one), QByteArray(b'\x01\xff\xff\x0c\x0c""88\x00\x00'))
    self.assertAnswer(
        self.written(other), QByteArray(b'\x01\x80\x80\xc8\xc8dd22\x00\x00'))

  def test_made(self) -> None:
    """What a new QColor answers."""
    #  QColor::QColor()
    self.assertAnswer(QColor(), QColor())
    #  QColor::QColor(Qt::GlobalColor color)
    self.assertAnswer(QColor(Qt.GlobalColor.color1), QColor(0, 0, 0, 255))
    self.assertAnswer(QColor(Qt.GlobalColor.transparent), QColor(0, 0, 0, 0))
    #  QColor::QColor(int r, int g, int b, int a)
    self.assertAnswer(QColor(2, 3, 5, 7), QColor(2, 3, 5, 7))
    self.assertAnswer(QColor(3, 5, 7, 2), QColor(3, 5, 7, 2))
    self.assertAnswer(QColor(2, 3, 5), QColor(2, 3, 5, 255))
    #  QColor::QColor(QRgb rgb)
    self.assertAnswer(QColor(2), QColor(0, 0, 2, 255))
    self.assertAnswer(QColor(3), QColor(0, 0, 3, 255))
    #  QColor::QColor(QRgba64 rgba64)
    self.assertAnswer(
        QColor(QRgba64.fromRgba64(1000, 20000, 300, 65535)),
        QColor.fromRgba64(1000, 20000, 300, 65535))
    self.assertAnswer(
        QColor(QRgba64.fromRgba64(65535, 128, 4000, 30000)),
        QColor.fromRgba64(65535, 128, 4000, 30000))
    #  QColor::QColor(const QString &name)
    self.assertAnswer(QColor('Hello World'), QColor())
    self.assertAnswer(QColor('abcdefgh'), QColor())
    #  QColor::QColor(const char *aname)
    self.assertAnswer(QColor('Hello World'), QColor())
    self.assertAnswer(QColor('abcdefgh'), QColor())
    #  QColor::QColor(QLatin1StringView name)
    self.assertAnswer(QColor(QLatin1String('Hello World')), QColor())
    self.assertAnswer(QColor(QLatin1String('abcdefgh')), QColor())
    #  QColor::QColor(Spec spec)
    self.assertAnswer(QColor(QColor.Spec.Rgb), QColor(0, 0, 0, 255))
    #  QColor::QColor(Spec spec, ushort a1, ushort a2, ushort a3, ushort a4,
    #      ushort a5)
    self.assertAnswer(
        QColor(QColor.Spec.Rgb, 2, 3, 5, 7), QColor.fromRgba64(3, 5, 7, 2))
    #  QColor::QColor(const QColor &other)
    self.assertAnswer(
        QColor(QColor(200, 100, 50, 128)), QColor(200, 100, 50, 128))
    self.assertAnswer(QColor(QColor(0, 255, 127)), QColor(0, 255, 127, 255))

  def test_get_rgb(self) -> None:
    """What 'getRgb' answers."""
    one, other = self.one, self.other
    #  void QColor::getRgb(int *r, int *g, int *b, int *a) const
    self.assertAnswer(one.getRgb(), (12, 34, 56, 255))
    self.assertAnswer(other.getRgb(), (200, 100, 50, 128))

  def test_get_rgb_f(self) -> None:
    """What 'getRgbF' answers."""
    one, other = self.one, self.other
    #  void QColor::getRgbF(float *r, float *g, float *b, float *a) const
    self.assertAnswer(
        one.getRgbF(),
        (0.0470588244497776, 0.13333334028720856, 0.21960784494876862, 1.0))
    self.assertAnswer(
        other.getRgbF(),
        (
            0.7843137383460999,
            0.3921568691730499,
            0.19607843458652496,
            0.501960813999176))

  def test_get_hsv(self) -> None:
    """What 'getHsv' answers."""
    one, other = self.one, self.other
    #  void QColor::getHsv(int *h, int *s, int *v, int *a) const
    self.assertAnswer(one.getHsv(), (210, 200, 56, 255))
    self.assertAnswer(other.getHsv(), (20, 191, 200, 128))

  def test_get_hsv_f(self) -> None:
    """What 'getHsvF' answers."""
    one, other = self.one, self.other
    #  void QColor::getHsvF(float *h, float *s, float *v, float *a) const
    self.assertAnswer(
        one.getHsvF(),
        (0.5833333134651184, 0.7857175469398499, 0.21960784494876862, 1.0))
    self.assertAnswer(
        other.getHsvF(),
        (
            0.0555555559694767,
            0.7499961853027344,
            0.7843137383460999,
            0.501960813999176))

  def test_get_cmyk(self) -> None:
    """What 'getCmyk' answers."""
    one, other = self.one, self.other
    #  void QColor::getCmyk(int *c, int *m, int *y, int *k, int *a) const
    self.assertAnswer(one.getCmyk(), (200, 100, 0, 199, 255))
    self.assertAnswer(other.getCmyk(), (0, 128, 191, 55, 128))

  def test_get_cmyk_f(self) -> None:
    """What 'getCmykF' answers."""
    one, other = self.one, self.other
    #  void QColor::getCmykF(float *c, float *m, float *y, float *k, float
    #      *a) const
    self.assertAnswer(
        one.getCmykF(),
        (
            0.7857175469398499,
            0.3928587734699249,
            0.0,
            0.7803921699523926,
            1.0))
    self.assertAnswer(
        other.getCmykF(),
        (
            0.0,
            0.5000076293945312,
            0.7499961853027344,
            0.21568627655506134,
            0.501960813999176))

  def test_get_hsl(self) -> None:
    """What 'getHsl' answers."""
    one, other = self.one, self.other
    #  void QColor::getHsl(int *h, int *s, int *l, int *a) const
    self.assertAnswer(one.getHsl(), (210, 165, 34, 255))
    self.assertAnswer(other.getHsl(), (20, 153, 125, 128))

  def test_get_hsl_f(self) -> None:
    """What 'getHslF' answers."""
    one, other = self.one, self.other
    #  void QColor::getHslF(float *h, float *s, float *l, float *a) const
    self.assertAnswer(
        one.getHslF(),
        (0.5833333134651184, 0.6470588445663452, 0.13333334028720856, 1.0))
    self.assertAnswer(
        other.getHslF(),
        (
            0.0555555559694767,
            0.6000000238418579,
            0.4901960790157318,
            0.501960813999176))
