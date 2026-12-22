"""
The ledger's P201: the tag of a font feature as its four letters, the name of
a picture as bytes, where an item stands in a QFormLayout, and an application
of an empty list.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import subprocess
import sys
import tempfile
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import Qt  # NOQA
from cutienator.QtGui import QFont, QImage, QPixmap  # NOQA
from cutienator.QtWidgets import QApplication, QFormLayout  # NOQA
from cutienator.QtWidgets import QHBoxLayout, QLineEdit, QWidget  # NOQA

#  A picture of XPM, 2 wide and 1 high: a black dot and a white one.
XPM = ['2 1 2 1', 'a c #000000', 'b c #ffffff', 'ab']


class TestGuiFaults(unittest.TestCase):
  """
  Calls of QtGui and QtWidgets that ended the program or were refused.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """A QPixmap needs an application."""
    cls.app = QApplication.instance() or QApplication(['p201'])

  def test_a_tag_is_four_letters(self) -> None:
    """'setFeature("liga", 1)', as Qt's documentation writes it, and the
    same for an axis; a text that is no tag is refused."""
    font = QFont()
    font.setFeature('liga', 1)
    self.assertTrue(font.isFeatureSet('liga'))
    self.assertEqual(font.featureValue('liga'), 1)
    self.assertEqual([tag.toString() for tag in font.featureTags()],
                     [b'liga'])
    font.unsetFeature('liga')
    self.assertFalse(font.isFeatureSet('liga'))
    font.setVariableAxis('wght', 640.0)
    self.assertEqual(font.variableAxisValue('wght'), 640.0)
    self.assertEqual(QFont.Tag('wght'), QFont.Tag.fromString('wght'))
    for wrong in ('', 'abc', 'abcde', 'a\u00e5bc', 'ab\nc'):
      with self.subTest(wrong=wrong):
        with self.assertRaises(ValueError):
          QFont.Tag(wrong)
        with self.assertRaises(ValueError):
          font.setFeature(wrong, 1)

  def test_the_name_of_a_picture_as_bytes(self) -> None:
    """Bytes are the name of a file; Qt read them as the addresses of the
    lines of a picture, and the program ended."""
    picture = QImage(3, 2, QImage.Format.Format_RGB32)
    picture.fill(Qt.GlobalColor.red)
    with tempfile.TemporaryDirectory() as folder:
      name = os.path.join(folder, 'a.png')
      self.assertTrue(picture.save(name))
      for made in (QImage, QPixmap):
        with self.subTest(made=made):
          self.assertEqual(made(name.encode()).width(), 3)
          self.assertTrue(made(b'/nowhere/at/all.png').isNull())

  def test_the_lines_of_a_picture(self) -> None:
    """A list, a tuple and an array of texts are the lines of a picture of
    XPM; a number, an array of letters and too few lines are refused,
    and a bytearray is the name of a file, as bytes are."""
    lines = (ctypes.c_char_p * 4)(*[line.encode() for line in XPM])
    for made in (QImage, QPixmap):
      for given in (XPM, tuple(XPM), lines):
        with self.subTest(made=made, given=type(given).__name__):
          self.assertEqual(made(given).width(), 2)
      self.assertTrue(made(bytearray(64)).isNull())
      for wrong in (5, ctypes.create_string_buffer(64), True):
        with self.subTest(made=made, wrong=type(wrong).__name__):
          with self.assertRaises(TypeError):
            made(wrong)
      with self.assertRaises(ValueError):
        made((ctypes.c_char_p * 2)(b'2 1 2 1', b'a c #000000'))

  def test_where_an_item_of_a_form_stands(self) -> None:
    """The row and the role together; the address of the role is no
    argument, and an int given for it ended the program."""
    panel = QWidget()
    form = QFormLayout(panel)
    first, wide, inner = QLineEdit(), QLineEdit(), QHBoxLayout()
    form.addRow('first', first)
    form.addRow(wide)
    form.addRow('inner', inner)
    role = QFormLayout.ItemRole
    self.assertEqual(form.getWidgetPosition(first), (0, role.FieldRole))
    self.assertEqual(form.getWidgetPosition(wide), (1, role.SpanningRole))
    self.assertEqual(form.getLayoutPosition(inner), (2, role.FieldRole))
    self.assertEqual(form.getItemPosition(0), (0, role.LabelRole))
    for nowhere in (form.getItemPosition(99), form.getItemPosition(-1),
                    form.getWidgetPosition(panel),
                    form.getLayoutPosition(QHBoxLayout()),
                    form.getWidgetPosition(None)):
      self.assertEqual(nowhere, (-1, None))
    for wrong in (1, role.FieldRole, None):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          form.getItemPosition(0, wrong)

  def test_an_application_of_an_empty_list(self) -> None:
    """'QApplication([])' hands Qt the name of the program, as C++ always
    does: Qt WebEngine ends a program that has none."""
    code = """if True:
      import sys
      from cutienator.QtWidgets import QApplication
      app = QApplication([])
      print([*QApplication.arguments()] == [sys.argv[0]], end='')"""
    done = subprocess.run([sys.executable, '-B', '-c', code],
                          capture_output=True, text=True, timeout=60)
    self.assertEqual((done.returncode, done.stdout), (0, 'True'),
                     done.stderr)


if __name__ == '__main__':
  unittest.main()
