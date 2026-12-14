"""
The ledger's P72: functions of Qt that take a member of an enumerating
class by reference, 'const E &'. Their rituals take the address of the
member, and ClassGenerator left the cute functions out, with a reason
that was not true. Written by hand on 2026-12-13 in six class files:
the comparison of a QPen, a QBrush, a QLocale and a QGrpcStatus with a
member, and a constructor of QWebEngineHttpRequest and of
QOpcUaAxisInformation; see 'bin/dev_tooling/by_hand.txt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING
from unittest import SkipTest, TestCase, main

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


class TestLedgerP72MembersByReference(TestCase):
  """A member Qt takes by reference is handed over by its address."""

  @staticmethod
  def _orSkip(make: Callable[[], Any]) -> Any:
    """Gives what 'make' gives; skips where the package of Qt is not
    installed on this machine."""
    try:
      return make()
    except NotImplementedError as error:
      raise SkipTest(str(error)[:120])

  def test_pen_and_style(self) -> None:
    """A QPen equals the style it is of, and no other."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QPen
    pen = QPen(Qt.PenStyle.DashLine)
    self.assertTrue(pen == Qt.PenStyle.DashLine)
    self.assertFalse(pen == Qt.PenStyle.DotLine)
    self.assertFalse(pen != Qt.PenStyle.DashLine)
    self.assertTrue(pen != Qt.PenStyle.DotLine)
    #  The comparisons ClassGenerator wrote still answer.
    self.assertTrue(pen == QPen(Qt.PenStyle.DashLine))
    self.assertTrue(pen != QPen(Qt.PenStyle.DotLine))
    #  Text that names no member of Qt.PenStyle is no style.
    self.assertFalse(pen == 'no style')
    self.assertFalse(pen == None)  # noqa: E711, the operator is tested

  def test_the_member_on_the_left(self) -> None:
    """With the member on the left the answer is the same: the member
    has Python ask the cute object, with the member itself."""
    from cutienator.QtCore import QLocale, Qt
    from cutienator.QtGui import QBrush, QPen
    pen = QPen(Qt.PenStyle.DashLine)
    styled = QBrush(Qt.BrushStyle.Dense1Pattern)
    red = QBrush(Qt.GlobalColor.red)
    locale = QLocale(QLocale.Language.Danish, QLocale.Country.Denmark)
    for member, cute, other in (
        (Qt.PenStyle.DashLine, pen, Qt.PenStyle.DotLine),
        (Qt.BrushStyle.Dense1Pattern, styled, Qt.BrushStyle.Dense2Pattern),
        (Qt.GlobalColor.red, red, Qt.GlobalColor.blue),
        (QLocale.Language.Danish, locale, QLocale.Language.German),
    ):
      with self.subTest(member=member):
        self.assertTrue(member == cute)
        self.assertFalse(member != cute)
        self.assertFalse(other == cute)
        self.assertTrue(other != cute)

  def test_a_member_of_another_class_with_the_same_number(self) -> None:
    """A member of another enumerating class is not equal, on either
    side, though it has the number of a member that is: the number of
    'Dense1Pattern' is that of 'DashLine' and of the colour black."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QBrush, QPen
    pen = QPen(Qt.PenStyle.DashLine)
    self.assertEqual(
        Qt.BrushStyle.Dense1Pattern.value, Qt.PenStyle.DashLine.value)
    self.assertFalse(pen == Qt.BrushStyle.Dense1Pattern)
    self.assertFalse(Qt.BrushStyle.Dense1Pattern == pen)
    self.assertTrue(pen != Qt.BrushStyle.Dense1Pattern)
    self.assertTrue(Qt.BrushStyle.Dense1Pattern != pen)
    #  A join of members is no member either.
    joined = Qt.PenStyle.DashLine | Qt.PenStyle.DashLine
    self.assertFalse(joined == pen)
    self.assertFalse(pen == joined)
    #  A black brush of a style is asked about the style, not about the
    #  colour that has the number of the style.
    self.assertEqual(
        Qt.GlobalColor.black.value, Qt.BrushStyle.Dense1Pattern.value)
    styled = QBrush(Qt.BrushStyle.Dense1Pattern)
    self.assertTrue(Qt.BrushStyle.Dense1Pattern == styled)
    self.assertFalse(Qt.GlobalColor.black == styled)

  def test_brush_and_colour(self) -> None:
    """A QBrush equals a colour where it is as 'QBrush(colour)' is."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QBrush
    brush = QBrush(Qt.GlobalColor.red)
    self.assertTrue(brush == Qt.GlobalColor.red)
    self.assertFalse(brush == Qt.GlobalColor.blue)
    self.assertTrue(brush != Qt.GlobalColor.blue)
    self.assertFalse(brush != Qt.GlobalColor.red)

  def test_brush_and_style(self) -> None:
    """A QBrush equals a style where it is as 'QBrush(style)' is, the
    black of it included, as Qt compares them."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QBrush
    brush = QBrush(Qt.BrushStyle.Dense1Pattern)
    self.assertTrue(brush == Qt.BrushStyle.Dense1Pattern)
    self.assertFalse(brush == Qt.BrushStyle.Dense2Pattern)
    self.assertTrue(brush != Qt.BrushStyle.Dense2Pattern)
    self.assertFalse(brush != Qt.BrushStyle.Dense1Pattern)
    self.assertTrue(QBrush() == Qt.BrushStyle.NoBrush)
    #  A red brush of a style is not 'QBrush(style)', which is black.
    red = QBrush(Qt.GlobalColor.red, Qt.BrushStyle.Dense1Pattern)
    self.assertFalse(red == Qt.BrushStyle.Dense1Pattern)

  def test_locale_and_language(self) -> None:
    """A QLocale equals the language it is of, and no other."""
    from cutienator.QtCore import QLocale
    locale = QLocale(QLocale.Language.Danish, QLocale.Country.Denmark)
    self.assertTrue(locale == QLocale.Language.Danish)
    self.assertFalse(locale == QLocale.Language.German)
    self.assertTrue(locale != QLocale.Language.German)
    self.assertFalse(locale != QLocale.Language.Danish)
    same = QLocale(QLocale.Language.Danish, QLocale.Country.Denmark)
    self.assertTrue(locale == same)

  def test_grpc_status_and_code(self) -> None:
    """A QGrpcStatus equals the code it is of, and no other."""

    def make() -> Any:
      """Makes one of a code, C++ object and all."""
      from cutienator.QtGrpc import QGrpcStatus
      from cutienator import QtGrpc
      status = QGrpcStatus(QtGrpc.StatusCode.NotFound, 'gone')
      status._getUglySide()
      return status, QtGrpc.StatusCode

    status, StatusCode = self._orSkip(make)
    self.assertTrue(status == StatusCode.NotFound)
    self.assertFalse(status == StatusCode.Ok)
    self.assertTrue(status != StatusCode.Ok)
    self.assertFalse(status != StatusCode.NotFound)

  def test_web_engine_http_request_is_made(self) -> None:
    """A QWebEngineHttpRequest is made of nothing, of a QUrl, and of a
    QUrl and a method; what is left out is as Qt has it."""

    def make() -> Any:
      """Makes one of nothing, C++ object and all."""
      from cutienator.QtWebEngineCore import QWebEngineHttpRequest
      QWebEngineHttpRequest()._getUglySide()
      return QWebEngineHttpRequest

    from cutienator.QtCore import QUrl
    Request = self._orSkip(make)
    plain = Request()
    self.assertIs(plain.method(), Request.Method.Get)
    self.assertEqual(str(plain.url().toString()), '')
    located = Request(QUrl('http://example.org/x'))
    self.assertIs(located.method(), Request.Method.Get)
    self.assertEqual(
        str(located.url().toString()), 'http://example.org/x')
    posted = Request(QUrl('http://example.org/y'), Request.Method.Post)
    self.assertIs(posted.method(), Request.Method.Post)
    self.assertEqual(
        str(posted.url().toString()), 'http://example.org/y')
    #  The copy ClassGenerator wrote still copies.
    self.assertTrue(Request(posted) == posted)

  def test_opc_ua_axis_information_is_made(self) -> None:
    """A QOpcUaAxisInformation is made of its five parts."""

    def make() -> Any:
      """Makes one, C++ object and all."""
      from cutienator.QtOpcUa import (
        QOpcUa, QOpcUaAxisInformation, QOpcUaEUInformation,
        QOpcUaLocalizedText, QOpcUaRange)
      return QOpcUa, QOpcUaAxisInformation(
          QOpcUaEUInformation(), QOpcUaRange(1.0, 2.0),
          QOpcUaLocalizedText('en', 'axis'), QOpcUa.AxisScale.Log,
          [1.0, 2.5])

    QOpcUa, information = self._orSkip(make)
    self.assertIs(information.axisScaleType(), QOpcUa.AxisScale.Log)
    self.assertEqual([*information.axisSteps()], [1.0, 2.5])
    self.assertEqual(str(information.title().text()), 'axis')
    self.assertEqual(information.eURange().high(), 2.0)

  def test_the_docstrings_tell_no_untruth(self) -> None:
    """No class docstring of the six says any more that the member's
    class has no cute class, or cannot be named."""
    import cutienator.QtCore._q_locale as locale
    import cutienator.QtGui._q_brush as brush
    import cutienator.QtGui._q_pen as pen
    for module, name, stale in (
        (pen, 'QPen', "names 'Qt::PenStyle', which has no cute"),
        (brush, 'QBrush', "names 'Qt::GlobalColor', which has no cute"),
        (brush, 'QBrush', "names 'Qt::BrushStyle', which has no cute"),
        (locale, 'QLocale', "names 'QLocale::Language', which has no"),
    ):
      text = ' '.join(getattr(module, name).__doc__.split())
      self.assertNotIn(stale, text, name)


if __name__ == '__main__':
  main()
