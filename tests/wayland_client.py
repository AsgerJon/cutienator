"""
wayland_client.py is the program that the compositor of
'tests/QtWaylandCompositor/test_shown.py' shows: a window that writes what
happens to it on its output, a line of JSON each, and does what it is told
on its input, a word a line. It is run by that test alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import sys
from typing import Any

from cutienator.QtCore import QEvent, QMimeData, QPoint, QSize
from cutienator.QtCore import QSocketNotifier, Qt
from cutienator.QtGui import QColor, QCursor, QDrag, QPainter, QPixmap
from cutienator.QtWidgets import QApplication, QMenu, QWidget


class Shown(QWidget):
  """A window in one color that tells of all that comes to it."""

  def __init__(self) -> None:
    """It has a name, and ends to its size."""
    super().__init__()
    self.color, self.menu = QColor(200, 40, 10), None
    self.setWindowTitle('hay')
    self.setMinimumSize(QSize(60, 50))
    self.setMaximumSize(QSize(600, 500))
    self.setAcceptDrops(True)
    self.setMouseTracking(True)
    self.setAttribute(Qt.WidgetAttribute.WA_AcceptTouchEvents)
    self.setAttribute(Qt.WidgetAttribute.WA_InputMethodEnabled)
    self.input = QSocketNotifier(0, QSocketNotifier.Type.Read, self)
    self.input.activated.connect(self.hear)

  @staticmethod
  def say(*words: Any) -> None:
    """Writes a line."""
    print(json.dumps(words), flush=True)

  def hear(self, *_: Any) -> None:
    """Does what it is told."""
    told = os.read(0, 4096).decode()
    if not told:
      #  'quit' would ask the window, which stays.
      QApplication.exit(0)
    for line in told.split('\n'):
      word, _, more = line.partition(' ')
      if word:
        getattr(self, 'do' + word.title())(more)

  def doTitle(self, more: str) -> None:
    """Has another title."""
    self.setWindowTitle(more)

  def doState(self, more: str) -> None:
    """Is as large as can be, or as it was: 'showMaximized' and its like."""
    getattr(self, more)()

  def doColor(self, more: str) -> None:
    """Has another color."""
    self.color = QColor(more)
    self.update()

  def doCursor(self, more: str) -> None:
    """Has a cursor of its own picture."""
    picture = QPixmap(16, 16)
    picture.fill(QColor(more))
    self.setCursor(QCursor(picture, 3, 4))

  def doCopy(self, more: str) -> None:
    """Puts a text where others can take it."""
    QApplication.clipboard().setText(more)

  def doPaste(self, more: str) -> None:
    """Tells what others have put there."""
    self.say('pasted', QApplication.clipboard().text())

  def doMenu(self, more: str) -> None:
    """Opens a menu."""
    self.menu = QMenu(self)
    self.menu.addAction('one')
    self.menu.aboutToHide.connect(lambda: self.say('menu gone'))
    self.menu.popup(self.mapToGlobal(QPoint(10, 20)))

  def doDrag(self, more: str) -> None:
    """Has the next press of a button take a text with it."""
    self.carried = more

  def doScreen(self, more: str) -> None:
    """Tells what it is shown on."""
    one = self.screen()
    self.say('screen', one.manufacturer(), one.model(),
             one.geometry().width(), one.geometry().height(),
             round(one.refreshRate()), one.devicePixelRatio(),
             one.physicalSize().toSize().width())

  def paintEvent(self, event: Any) -> None:
    """Fills itself."""
    painter = QPainter(self)
    painter.fillRect(self.rect(), self.color)
    painter.end()

  def resizeEvent(self, event: Any) -> None:
    """Tells its size."""
    self.say('size', self.width(), self.height())

  def changeEvent(self, event: Any) -> None:
    """Tells how it is shown."""
    if event.type() == QEvent.Type.WindowStateChange:
      self.say('state', self.isMaximized(), self.isFullScreen())

  def closeEvent(self, event: Any) -> None:
    """Tells that it is to go, and stays."""
    self.say('close')
    event.ignore()

  def mousePressEvent(self, event: Any) -> None:
    """Tells where and with what."""
    self.sayMouse('press', event)
    carried, self.carried = getattr(self, 'carried', ''), ''
    if carried:
      drag, data = QDrag(self), QMimeData()
      data.setText(carried)
      drag.setMimeData(data)
      picture = QPixmap(8, 8)
      picture.fill(QColor('blue'))
      drag.setPixmap(picture)
      self.say('dragged', drag.exec(Qt.DropAction.CopyAction).name)

  def mouseReleaseEvent(self, event: Any) -> None:
    """Tells where and with what."""
    self.sayMouse('release', event)

  def mouseMoveEvent(self, event: Any) -> None:
    """Tells where."""
    self.sayMouse('move', event)

  def sayMouse(self, word: str, event: Any) -> None:
    """Tells of the mouse."""
    self.say(word, event.position().x(), event.position().y(),
             event.button().name)

  def wheelEvent(self, event: Any) -> None:
    """Tells how far."""
    self.say('wheel', event.angleDelta().x(), event.angleDelta().y())

  def keyPressEvent(self, event: Any) -> None:
    """Tells which key."""
    self.say('key', event.key(), event.text())

  def keyReleaseEvent(self, event: Any) -> None:
    """Tells which key."""
    self.say('key up', event.key())

  def dragEnterEvent(self, event: Any) -> None:
    """Takes a text."""
    self.say('enter', event.mimeData().text())
    event.acceptProposedAction()

  def dropEvent(self, event: Any) -> None:
    """Tells what fell."""
    self.say('drop', event.mimeData().text(), event.position().x())
    event.acceptProposedAction()

  def event(self, event: Any) -> bool:
    """Tells of fingers, and hands on the rest."""
    kind = event.type()
    if kind in (QEvent.Type.TouchBegin, QEvent.Type.TouchUpdate,
                QEvent.Type.TouchEnd):
      self.say(kind.name, [
          [each.position().x(), each.position().y(), each.state().name]
          for each in event.points()])
      event.accept()
      return True
    if kind == QEvent.Type.TouchCancel:
      self.say(kind.name)
    return super().event(event)


def main() -> int:
  """Shows the window until its input ends."""
  app = QApplication(['client'])
  app.setDesktopFileName('test.charon.client')
  app.setQuitOnLastWindowClosed(False)
  window = Shown()
  window.resize(120, 80)
  window.show()
  return app.exec()


if __name__ == '__main__':
  sys.exit(main())
