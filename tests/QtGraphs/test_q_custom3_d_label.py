"""
TestQCustom3DLabel asks each function of QCustom3DLabel what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtGraphs import QCustom3DLabel
from cutienator.QtGui import QColor, QFont, QGuiApplication, QQuaternion
from cutienator.QtGui import QVector3D

from tests.charon_test import CharonTest


class TestQCustom3DLabel(CharonTest):
  """The functions of QCustom3DLabel."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCustom3DLabel()
    self.other = QCustom3DLabel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCustom3DLabel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCustom3DLabel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCustom3DLabel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCustom3DLabel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCustom3DLabel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCustom3DLabel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QCustom3DLabel::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_font(self) -> None:
    """What 'font' answers."""
    one, other = self.one, self.other
    #  QFont QCustom3DLabel::font() const
    given = one.font()
    self.assertIs(type(given), QFont)
    self.assertAnswer(given.family(), 'Arial')
    self.assertAnswer(given.families(), QStringList(['Arial']))
    self.assertAnswer(given.pointSize(), 20)
    self.assertAnswer(given.pointSizeF(), 20.0)
    self.assertAnswer(
        given.key(), 'Arial,20,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        given.toString(), 'Arial,20,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(given.resolveMask(), 131074)
    given = other.font()
    self.assertIs(type(given), QFont)
    self.assertAnswer(given.family(), 'Arial')
    self.assertAnswer(given.families(), QStringList(['Arial']))
    self.assertAnswer(given.pointSize(), 20)
    self.assertAnswer(given.pointSizeF(), 20.0)
    self.assertAnswer(
        given.key(), 'Arial,20,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(
        given.toString(), 'Arial,20,-1,5,400,0,0,0,0,0,0,0,0,0,0,1,,0,0')
    self.assertAnswer(given.resolveMask(), 131074)

  def test_text_color(self) -> None:
    """What 'textColor' answers."""
    one, other = self.one, self.other
    #  QColor QCustom3DLabel::textColor() const
    self.assertAnswer(one.textColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.textColor(), QColor(255, 255, 255, 255))

  def test_background_color(self) -> None:
    """What 'backgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QCustom3DLabel::backgroundColor() const
    self.assertAnswer(one.backgroundColor(), QColor(160, 160, 164, 255))
    self.assertAnswer(other.backgroundColor(), QColor(160, 160, 164, 255))

  def test_is_border_visible(self) -> None:
    """What 'isBorderVisible' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DLabel::isBorderVisible() const
    self.assertAnswer(one.isBorderVisible(), True)
    self.assertAnswer(other.isBorderVisible(), True)

  def test_is_background_visible(self) -> None:
    """What 'isBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DLabel::isBackgroundVisible() const
    self.assertAnswer(one.isBackgroundVisible(), True)
    self.assertAnswer(other.isBackgroundVisible(), True)

  def test_is_facing_camera(self) -> None:
    """What 'isFacingCamera' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DLabel::isFacingCamera() const
    self.assertAnswer(one.isFacingCamera(), False)
    self.assertAnswer(other.isFacingCamera(), False)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    other.setFont(QFont('abcdefgh', 9, 75))

  def test_set_text_color(self) -> None:
    """What 'setTextColor' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::setTextColor(QColor color)
    one.setTextColor(QColor(12, 34, 56))
    self.assertAnswer(one.textColor(), QColor(12, 34, 56, 255))
    other.setTextColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.textColor(), QColor(200, 100, 50, 128))

  def test_set_background_color(self) -> None:
    """What 'setBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::setBackgroundColor(QColor color)
    one.setBackgroundColor(QColor(12, 34, 56))
    self.assertAnswer(one.backgroundColor(), QColor(12, 34, 56, 255))
    other.setBackgroundColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.backgroundColor(), QColor(200, 100, 50, 128))

  def test_set_border_visible(self) -> None:
    """What 'setBorderVisible' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::setBorderVisible(bool visible)
    one.setBorderVisible(True)
    other.setBorderVisible(False)
    self.assertAnswer(other.isBorderVisible(), False)

  def test_set_background_visible(self) -> None:
    """What 'setBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::setBackgroundVisible(bool visible)
    one.setBackgroundVisible(True)
    other.setBackgroundVisible(False)
    self.assertAnswer(other.isBackgroundVisible(), False)

  def test_set_facing_camera(self) -> None:
    """What 'setFacingCamera' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::setFacingCamera(bool enabled)
    one.setFacingCamera(True)
    self.assertAnswer(one.isFacingCamera(), True)
    other.setFacingCamera(False)

  def test_made(self) -> None:
    """What a new QCustom3DLabel answers."""
    #  QCustom3DLabel::QCustom3DLabel(QObject *parent)
    parent = QObject()
    made = QCustom3DLabel(parent)
    parent2 = QObject()
    made = QCustom3DLabel(parent2)
    made = QCustom3DLabel()
    #  QCustom3DLabel::QCustom3DLabel(const QString &text, const QFont &font,
    #      QVector3D position, QVector3D scaling, const QQuaternion
    #      &rotation, QObject *parent)
    parent3 = QObject()
    made = QCustom3DLabel(
        'Hello World',
        QFont('Hello World', 12),
        QVector3D(1.5, -2.0, 0.5),
        QVector3D(0.25, 3.0, 1.0),
        QQuaternion(0.5, 0.5, -0.5, 0.5),
        parent3)
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.scaling(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.isRotationAbsolute(), True)
    parent4 = QObject()
    made = QCustom3DLabel(
        'abcdefgh',
        QFont('abcdefgh', 9, 75),
        QVector3D(0.25, 3.0, 1.0),
        QVector3D(4.0, 0.5, -1.5),
        QQuaternion(1.0, 0.25, 2.0, -0.75),
        parent4)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.position(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.scaling(), QVector3D(4.0, 0.5, -1.5))
    self.assertAnswer(made.isRotationAbsolute(), True)
    made = QCustom3DLabel(
        'Hello World',
        QFont('Hello World', 12),
        QVector3D(1.5, -2.0, 0.5),
        QVector3D(0.25, 3.0, 1.0),
        QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.scaling(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.isRotationAbsolute(), True)

  def test_text_changed(self) -> None:
    """What 'textChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::textChanged(const QString &text)
    self.assertEmits(one.textChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textChanged, ('abcdefgh',), ('abcdefgh',))

  def test_text_color_changed(self) -> None:
    """What 'textColorChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::textColorChanged(QColor color)
    self.assertEmits(
        one.textColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.textColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_background_color_changed(self) -> None:
    """What 'backgroundColorChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::backgroundColorChanged(QColor color)
    self.assertEmits(
        one.backgroundColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.backgroundColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_border_visible_changed(self) -> None:
    """What 'borderVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::borderVisibleChanged(bool visible)
    self.assertEmits(one.borderVisibleChanged, (True,), (True,))
    self.assertEmits(other.borderVisibleChanged, (False,), (False,))

  def test_background_visible_changed(self) -> None:
    """What 'backgroundVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::backgroundVisibleChanged(bool visible)
    self.assertEmits(one.backgroundVisibleChanged, (True,), (True,))
    self.assertEmits(other.backgroundVisibleChanged, (False,), (False,))

  def test_facing_camera_changed(self) -> None:
    """What 'facingCameraChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DLabel::facingCameraChanged(bool enabled)
    self.assertEmits(one.facingCameraChanged, (True,), (True,))
    self.assertEmits(other.facingCameraChanged, (False,), (False,))
