"""
TestQColorSpace asks each function of QColorSpace what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPointF
from cutienator.QtGui import QColorSpace, QColorTransform, QGuiApplication

from tests.charon_test import CharonTest


class TestQColorSpace(CharonTest):
  """The functions of QColorSpace."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QColorSpace(QColorSpace.NamedColorSpace.SRgb)
    self.other = QColorSpace(QColorSpace.NamedColorSpace.DisplayP3)

  def test_from_icc_profile(self) -> None:
    """What 'fromIccProfile' answers."""
    #  QColorSpace QColorSpace::fromIccProfile(const QByteArray &iccProfile)
    given = QColorSpace.fromIccProfile(QByteArray(b'Hello World'))
    self.assertIs(type(given), QColorSpace)
    given = QColorSpace.fromIccProfile(QByteArray(b'abcdefgh'))
    self.assertIs(type(given), QColorSpace)

  def test_primaries(self) -> None:
    """What 'primaries' answers."""
    one, other = self.one, self.other
    #  Primaries QColorSpace::primaries() const
    self.assertAnswer(one.primaries(), QColorSpace.Primaries.SRgb)
    self.assertAnswer(other.primaries(), QColorSpace.Primaries.DciP3D65)

  def test_transfer_function(self) -> None:
    """What 'transferFunction' answers."""
    one, other = self.one, self.other
    #  TransferFunction QColorSpace::transferFunction() const
    self.assertAnswer(
        one.transferFunction(), QColorSpace.TransferFunction.SRgb)
    self.assertAnswer(
        other.transferFunction(), QColorSpace.TransferFunction.SRgb)

  def test_gamma(self) -> None:
    """What 'gamma' answers."""
    one, other = self.one, self.other
    #  float QColorSpace::gamma() const
    self.assertAnswer(one.gamma(), 2.309999942779541)
    self.assertAnswer(other.gamma(), 2.309999942779541)

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QColorSpace::description() const
    self.assertAnswer(one.description(), 'sRGB')
    self.assertAnswer(other.description(), 'Display P3')

  def test_with_transfer_function(self) -> None:
    """What 'withTransferFunction' answers."""
    one, other = self.one, self.other
    #  QColorSpace QColorSpace::withTransferFunction(TransferFunction
    #      transferFunction, float gamma) const
    given = one.withTransferFunction(
        QColorSpace.TransferFunction.Linear, 1.5)
    self.assertIs(type(given), QColorSpace)
    self.assertAnswer(given.primaries(), QColorSpace.Primaries.SRgb)
    self.assertAnswer(
        given.transferFunction(), QColorSpace.TransferFunction.Linear)
    self.assertAnswer(given.gamma(), 1.5)
    self.assertAnswer(given.description(), 'Linear sRGB')
    self.assertAnswer(
        given.whitePoint(), QPointF(0.3127100169658661, 0.32902002334594727))
    self.assertAnswer(given.colorModel(), QColorSpace.ColorModel.Rgb)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.isValidTarget(), True)
    given = other.withTransferFunction(
        QColorSpace.TransferFunction.Hlg, 0.25)
    self.assertIs(type(given), QColorSpace)
    self.assertAnswer(given.primaries(), QColorSpace.Primaries.DciP3D65)
    self.assertAnswer(
        given.transferFunction(), QColorSpace.TransferFunction.Hlg)
    self.assertAnswer(given.gamma(), 0.25)
    self.assertAnswer(
        given.whitePoint(), QPointF(0.3127100169658661, 0.32902002334594727))
    self.assertAnswer(given.colorModel(), QColorSpace.ColorModel.Rgb)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.isValidTarget(), True)
    given = one.withTransferFunction(QColorSpace.TransferFunction.Linear)
    self.assertIs(type(given), QColorSpace)
    self.assertAnswer(given.primaries(), QColorSpace.Primaries.SRgb)
    self.assertAnswer(
        given.transferFunction(), QColorSpace.TransferFunction.Linear)
    self.assertAnswer(given.gamma(), 1.0)
    self.assertAnswer(given.description(), 'Linear sRGB')
    self.assertAnswer(
        given.whitePoint(), QPointF(0.3127100169658661, 0.32902002334594727))
    self.assertAnswer(given.colorModel(), QColorSpace.ColorModel.Rgb)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.isValidTarget(), True)

  def test_white_point(self) -> None:
    """What 'whitePoint' answers."""
    one, other = self.one, self.other
    #  QPointF QColorSpace::whitePoint() const
    self.assertAnswer(
        one.whitePoint(), QPointF(0.3127100169658661, 0.32902002334594727))
    self.assertAnswer(
        other.whitePoint(), QPointF(0.3127100169658661, 0.32902002334594727))

  def test_transform_model(self) -> None:
    """What 'transformModel' answers."""
    one, other = self.one, self.other
    #  TransformModel QColorSpace::transformModel() const
    self.assertAnswer(
        one.transformModel(),
        QColorSpace.TransformModel.ThreeComponentMatrix)
    self.assertAnswer(
        other.transformModel(),
        QColorSpace.TransformModel.ThreeComponentMatrix)

  def test_color_model(self) -> None:
    """What 'colorModel' answers."""
    one, other = self.one, self.other
    #  ColorModel QColorSpace::colorModel() const
    self.assertAnswer(one.colorModel(), QColorSpace.ColorModel.Rgb)
    self.assertAnswer(other.colorModel(), QColorSpace.ColorModel.Rgb)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QColorSpace::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_is_valid_target(self) -> None:
    """What 'isValidTarget' answers."""
    one, other = self.one, self.other
    #  bool QColorSpace::isValidTarget() const
    self.assertAnswer(one.isValidTarget(), True)
    self.assertAnswer(other.isValidTarget(), True)

  def test_icc_profile(self) -> None:
    """What 'iccProfile' answers."""
    one, other = self.one, self.other
    #  QByteArray QColorSpace::iccProfile() const
    self.assertAnswer(
        one.iccProfile(),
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
    self.assertAnswer(
        other.iccProfile(),
        QByteArray(
            b'\x00\x00\x01\xec\x00\x00\x00\x00\x04@\x00\x00mntrRGB XYZ '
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
            b'\x00\x00\x01\xbc\x00\x00\x000XYZ \x00\x00\x00\x00\x00\x00'
            b'\x83\xdd\x00\x00=\xbe\xff\xff\xff\xbbXYZ \x00\x00\x00\x00'
            b'\x00\x00J\xbf\x00\x00\xb17\x00\x00\n\xb9XYZ \x00\x00\x00\x00'
            b'\x00\x00(;\x00\x00\x11\x0b\x00\x00\xc8\xcbXYZ \x00\x00\x00'
            b'\x00\x00\x00\xf3O\x00\x01\x00\x00\x00\x01\x16\xc2mluc\x00'
            b'\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x0cenUS\x00\x00\x00'
            b'\x06\x00\x00\x00\x1c\x00N\x00/\x00A\x00\x00sf32\x00\x00\x00'
            b'\x00\x00\x01\x0c@\x00\x00\x05\xdd\xff\xff\xf3*\x00\x00\x07'
            b'\x92\x00\x00\xfd\x8f\xff\xff\xfb\xa2\xff\xff\xfd\xa3\x00\x00'
            b'\x03\xda\x00\x00\xc0\x87para\x00\x00\x00\x00\x00\x03\x00\x00'
            b'\x00\x02ff\x00\x00\xf2\xa7\x00\x00\rY\x00\x00\x13\xd0\x00'
            b'\x00\n[mluc\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x0ce'
            b'nUS\x00\x00\x00\x14\x00\x00\x00\x1c\x00D\x00i\x00s\x00p\x00l'
            b'\x00a\x00y\x00 \x00P\x003'))

  def test_transformation_to_color_space(self) -> None:
    """What 'transformationToColorSpace' answers."""
    one, other = self.one, self.other
    #  QColorTransform QColorSpace::transformationToColorSpace(const
    #      QColorSpace &colorspace) const
    given = one.transformationToColorSpace(other)
    self.assertIs(type(given), QColorTransform)
    self.assertAnswer(given.isIdentity(), False)
    given = other.transformationToColorSpace(one)
    self.assertIs(type(given), QColorTransform)
    self.assertAnswer(given.isIdentity(), False)

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QColorSpace::setDescription(const QString &description)
    one.setDescription('Hello World')
    self.assertAnswer(one.description(), 'Hello World')
    other.setDescription('abcdefgh')
    self.assertAnswer(other.description(), 'abcdefgh')

  def test_set_transfer_function(self) -> None:
    """What 'setTransferFunction' answers."""
    one, other = self.one, self.other
    #  void QColorSpace::setTransferFunction(TransferFunction
    #      transferFunction, float gamma)
    one.setTransferFunction(QColorSpace.TransferFunction.Linear, 1.5)
    self.assertAnswer(
        one.transferFunction(), QColorSpace.TransferFunction.Linear)
    self.assertAnswer(one.gamma(), 1.5)
    self.assertAnswer(one.description(), 'Linear sRGB')
    other.setTransferFunction(QColorSpace.TransferFunction.Hlg, 0.25)
    self.assertAnswer(
        other.transferFunction(), QColorSpace.TransferFunction.Hlg)
    self.assertAnswer(other.gamma(), 0.25)
    self.assertAnswer(other.description(), '')
    one.setTransferFunction(QColorSpace.TransferFunction.Linear)
    self.assertAnswer(one.gamma(), 1.0)

  def test_set_primaries(self) -> None:
    """What 'setPrimaries' answers."""
    one, other = self.one, self.other
    #  void QColorSpace::setPrimaries(Primaries primariesId)
    one.setPrimaries(QColorSpace.Primaries.SRgb)
    other.setPrimaries(QColorSpace.Primaries.Bt2020)
    self.assertAnswer(other.primaries(), QColorSpace.Primaries.Bt2020)
    self.assertAnswer(other.description(), '')
    #  void QColorSpace::setPrimaries(const QPointF &whitePoint, const
    #      QPointF &redPoint, const QPointF &greenPoint, const QPointF
    #      &bluePoint)
    one.setPrimaries(
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0))
    other.setPrimaries(
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25))

  def test_set_white_point(self) -> None:
    """What 'setWhitePoint' answers."""
    one, other = self.one, self.other
    #  void QColorSpace::setWhitePoint(QPointF whitePoint)
    one.setWhitePoint(QPointF(1.5, -2.0))
    self.assertAnswer(one.primaries(), QColorSpace.Primaries.Custom)
    self.assertAnswer(one.description(), '')
    self.assertAnswer(one.whitePoint(), QPointF(1.5, -2.0))
    other.setWhitePoint(QPointF(-0.75, 3.25))
    self.assertAnswer(other.primaries(), QColorSpace.Primaries.Custom)
    self.assertAnswer(other.description(), '')
    self.assertAnswer(
        other.whitePoint(), QPointF(-0.7499999403953552, 3.249999761581421))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QColorSpace &colorSpace1, const QColorSpace
    #      &colorSpace2)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QColorSpace(QColorSpace.NamedColorSpace.SRgb), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QColorSpace &colorSpace1, const QColorSpace
    #      &colorSpace2)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QColorSpace(QColorSpace.NamedColorSpace.SRgb), True)

  def test_made(self) -> None:
    """What a new QColorSpace answers."""
    one, other = self.one, self.other
    #  QColorSpace::QColorSpace(NamedColorSpace namedColorSpace)
    made = QColorSpace(QColorSpace.NamedColorSpace.SRgb)
    made = QColorSpace(QColorSpace.NamedColorSpace.Bt2100Hlg)
    self.assertAnswer(made.primaries(), QColorSpace.Primaries.Bt2020)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Hlg)
    self.assertAnswer(made.gamma(), 0.0)
    self.assertAnswer(made.description(), 'BT.2100(HLG)')
    #  QColorSpace::QColorSpace(QPointF whitePoint, TransferFunction
    #      transferFunction, float gamma)
    made = QColorSpace(
        QPointF(1.5, -2.0), QColorSpace.TransferFunction.Linear, 1.5)
    self.assertAnswer(made.primaries(), QColorSpace.Primaries.Custom)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Linear)
    self.assertAnswer(made.gamma(), 1.5)
    self.assertAnswer(made.description(), '')
    self.assertAnswer(made.whitePoint(), QPointF(1.5, -2.0))
    self.assertAnswer(made.colorModel(), QColorSpace.ColorModel.Gray)
    made = QColorSpace(
        QPointF(-0.75, 3.25), QColorSpace.TransferFunction.Hlg, 0.25)
    self.assertAnswer(made.primaries(), QColorSpace.Primaries.Custom)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Hlg)
    self.assertAnswer(made.gamma(), 0.25)
    self.assertAnswer(made.description(), '')
    self.assertAnswer(
        made.whitePoint(), QPointF(-0.7499999403953552, 3.249999761581421))
    self.assertAnswer(made.colorModel(), QColorSpace.ColorModel.Gray)
    made = QColorSpace(
        QPointF(1.5, -2.0), QColorSpace.TransferFunction.Linear)
    self.assertAnswer(made.primaries(), QColorSpace.Primaries.Custom)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Linear)
    self.assertAnswer(made.gamma(), 1.0)
    self.assertAnswer(made.description(), '')
    self.assertAnswer(made.whitePoint(), QPointF(1.5, -2.0))
    self.assertAnswer(made.colorModel(), QColorSpace.ColorModel.Gray)
    #  QColorSpace::QColorSpace(Primaries primaries, TransferFunction
    #      transferFunction, float gamma)
    made = QColorSpace(
        QColorSpace.Primaries.SRgb, QColorSpace.TransferFunction.Linear, 1.5)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Linear)
    self.assertAnswer(made.gamma(), 1.5)
    self.assertAnswer(made.description(), 'Linear sRGB')
    made = QColorSpace(
        QColorSpace.Primaries.Bt2020, QColorSpace.TransferFunction.Hlg, 0.25)
    self.assertAnswer(made.primaries(), QColorSpace.Primaries.Bt2020)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Hlg)
    self.assertAnswer(made.gamma(), 0.25)
    self.assertAnswer(made.description(), 'BT.2100(HLG)')
    made = QColorSpace(
        QColorSpace.Primaries.SRgb, QColorSpace.TransferFunction.Linear)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Linear)
    self.assertAnswer(made.gamma(), 1.0)
    self.assertAnswer(made.description(), 'Linear sRGB')
    #  QColorSpace::QColorSpace(Primaries primaries, float gamma)
    made = QColorSpace(QColorSpace.Primaries.SRgb, 1.5)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Gamma)
    self.assertAnswer(made.gamma(), 1.5)
    self.assertAnswer(made.description(), '')
    made = QColorSpace(QColorSpace.Primaries.Bt2020, 0.25)
    self.assertAnswer(made.primaries(), QColorSpace.Primaries.Bt2020)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Gamma)
    self.assertAnswer(made.gamma(), 0.25)
    self.assertAnswer(made.description(), '')
    #  QColorSpace::QColorSpace(const QPointF &whitePoint, const QPointF
    #      &redPoint, const QPointF &greenPoint, const QPointF &bluePoint,
    #      TransferFunction transferFunction, float gamma)
    made = QColorSpace(
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        QColorSpace.TransferFunction.Linear,
        1.5)
    self.assertAnswer(made.primaries(), QColorSpace.Primaries.Custom)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Custom)
    self.assertAnswer(made.gamma(), 0.0)
    self.assertAnswer(made.description(), '')
    self.assertAnswer(made.whitePoint(), QPointF(0.0, 0.0))
    self.assertAnswer(made.colorModel(), QColorSpace.ColorModel.Undefined)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.isValidTarget(), False)
    made = QColorSpace(
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QColorSpace.TransferFunction.Hlg,
        0.25)
    self.assertAnswer(made.primaries(), QColorSpace.Primaries.Custom)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Custom)
    self.assertAnswer(made.gamma(), 0.0)
    self.assertAnswer(made.description(), '')
    self.assertAnswer(made.whitePoint(), QPointF(0.0, 0.0))
    self.assertAnswer(made.colorModel(), QColorSpace.ColorModel.Undefined)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.isValidTarget(), False)
    made = QColorSpace(
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        QColorSpace.TransferFunction.Linear)
    self.assertAnswer(made.primaries(), QColorSpace.Primaries.Custom)
    self.assertAnswer(
        made.transferFunction(), QColorSpace.TransferFunction.Custom)
    self.assertAnswer(made.gamma(), 0.0)
    self.assertAnswer(made.description(), '')
    self.assertAnswer(made.whitePoint(), QPointF(0.0, 0.0))
    self.assertAnswer(made.colorModel(), QColorSpace.ColorModel.Undefined)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.isValidTarget(), False)
    #  QColorSpace::QColorSpace(const QColorSpace &colorSpace)
    made = QColorSpace(other)
    self.assertAnswer(made.primaries(), QColorSpace.Primaries.DciP3D65)
    self.assertAnswer(made.description(), 'Display P3')
    made = QColorSpace(one)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QColorSpace::detach()
    one.detach()
    other.detach()
