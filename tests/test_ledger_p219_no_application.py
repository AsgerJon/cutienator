"""
The ledger's P219: a program that has made no application. What Qt ends it
for raises RuntimeError and says what is missing, and what Qt can do without
one goes on.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import unittest
from typing import Any, Tuple

from cutienator.occult import AppGuard  # NOQA

#  Run in a program of its own: each line is tried, and says what it did.
PROGRAM = """
import sys
from cutienator.QtCore import QCoreApplication, QFileInfo, QPoint, Qt
from cutienator.QtGui import *
from cutienator.QtWidgets import *
from cutienator.QtQml import QQmlEngine

def said(call):
  try:
    call()
    return 'done'
  except RuntimeError as error:
    return str(error)

def painter():
  image = QImage(20, 20, QImage.Format.Format_ARGB32)
  one = QPainter(image)
  try:
    one.drawLine(0, 0, 3, 3)
    one.drawText(2, 2, 'abc')
  finally:
    one.end()

REFUSED = {
    'QQmlEngine': QQmlEngine,
    'QPixmap': lambda: QPixmap().isNull(),
    'QBitmap': lambda: QBitmap(4, 4).isNull(),
    'fromImage': lambda: QPixmap.fromImage(QImage()),
    'icon': lambda: QIcon().pixmap(4, 4),
    'cursor': lambda: QCursor().shape(),
    'families': QFontDatabase.families,
    'metrics': lambda: QFontMetrics(QFont('Arial')).height(),
    'info': lambda: QFontInfo(QFont('Arial')).family(),
    'drawText': painter,
    'document': lambda: QTextDocument('abc').size(),
    'path': lambda: QPainterPath().addText(0., 0., QFont(), 'a'),
    'action': lambda: QAction('a', None).text(),
    'key': lambda: QKeySequence(QKeySequence.StandardKey.Copy).count(),
    'QWidget': lambda: QLabel('a').text(),
    'message': lambda: QMessageBox.information(None, 'a', 'b'),
    'file': QFileDialog.getOpenFileName,
    'scene': lambda: QGraphicsScene().items(),
    'tray': QSystemTrayIcon.isSystemTrayAvailable,
    'folder': lambda: QFileIconProvider().icon(QFileInfo('/')),
    'tip': lambda: QToolTip.showText(QPoint(1, 1), 'a'),
}
FINE = {
    'image': lambda: QImage(4, 4, QImage.Format.Format_ARGB32).width(),
    'font': lambda: QFont('Arial', 12).family(),
    'color': lambda: QColor('red').name(),
    'path': lambda: QPainterPath().isEmpty(),
    'text': lambda: QTextDocument('abc').toHtml(),
    'keys': lambda: QKeySequence('Ctrl+A').toString(),
    'model': lambda: QStandardItemModel(2, 2).rowCount(),
    'icon': lambda: QIcon('/nowhere.png').isNull(),
    'clipboard': QGuiApplication.clipboard,
    'form': lambda: QFormLayout().rowCount(),
}
print('none', {k: said(v) for k, v in REFUSED.items()})
print('fine', {k: said(v) for k, v in FINE.items()})
app = QCoreApplication(['p219'])
print('core', {k: said(REFUSED[k]) for k in ('QQmlEngine', 'QPixmap')})
app = None
"""


def _run(program: str) -> Tuple[str, int]:
  """Runs a program of its own, and gives what it printed and its end."""
  paths = [one for one in sys.path if one]
  ran = subprocess.run(
      [sys.executable, '-B', '-X', 'faulthandler', '-c', program],
      stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=100,
      env=dict(os.environ, QT_QPA_PLATFORM='offscreen',
               PYTHONPATH=os.pathsep.join(map(os.path.abspath, paths))))
  return ran.stdout.decode('utf-8', 'replace'), ran.returncode


class TestNoApplication(unittest.TestCase):
  """
  What 'AppGuard' refuses, and what it lets through.
  """

  def _said(self, text: str, word: str) -> Any:
    """Gives what the program printed after a word."""
    for line in text.split('\n'):
      if line.startswith('%s {' % word):
        return eval(line[len(word):])
    self.fail(text)

  def test_with_none_and_with_a_plain_one(self) -> None:
    """Each error names the function and the application."""
    text, code = _run(PROGRAM)
    self.assertEqual(code, 0, text)
    none, fine, core = (
        self._said(text, word) for word in ('none', 'fine', 'core'))
    for key, said in none.items():
      with self.subTest(key=key):
        self.assertRegex(said, 'needs a Q(Core|Gui|)Application')
    self.assertEqual(set(fine.values()), {'done'}, fine)
    self.assertEqual(core['QQmlEngine'], 'done')
    self.assertIn('QGuiApplication', core['QPixmap'])
    self.assertIn("'QPixmap::QPixmap' needs a QGui", none['QPixmap'])
    self.assertIn('QFontDatabase::families', none['families'])
    self.assertIn(' needs a QApplication', none['file'])

  def test_the_names(self) -> None:
    """A ritual is known by the class and the function in its name."""
    for name, need in (
        ('ritual_ZN7QPixmapC1Ev', 2), ('ritual_ZN7QPixmapD1Ev', 0),
        ('ritual_ZN7QPixmap9fromImageERK6QImage', 2),
        ('ritual_ZN12QPixmapCache5clearEv', 0),
        ('ritual_ZN13QFontDatabase10systemFontENS_10SystemFontE', 0),
        ('ritual_ZN11QMessageBox5aboutEP7QWidgetRK7QStringS4_', 3),
        ('ritual_own_ZNK11QProxyStyle14standardPixmapE', 3),
        ('ritual_ZN9QJSEngineC1Ev', 1), ('ritual_cute_rhi_watch', 0)):
      with self.subTest(name=name):
        self.assertEqual(AppGuard.findNeed(name), need)
        self.assertEqual(AppGuard.__needs__[name], need)


if __name__ == '__main__':
  unittest.main()
