"""
Main Tester Script
"""
#  Apache-2.0 license
#  Copyright (c) 2025-2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
from typing import TYPE_CHECKING, TypeVar
from types import FunctionType, MethodType, BuiltinFunctionType
from types import ModuleType, MemberDescriptorType
from types import WrapperDescriptorType, MethodWrapperType
from types import MethodDescriptorType, ClassMethodDescriptorType
from types import LambdaType, BuiltinMethodType

from cutienator.QtCore import QByteArray, QObject, QTimer, Qt
from cutienator.QtWidgets import (QApplication, QLabel, QLineEdit,
                                  QMainWindow, QProgressDialog,
                                  QPushButton, QVBoxLayout, QWidget)

try:
  from pyperclip import copy
except ImportError:
  def copy(*_) -> None:
    pass

from worktoy.desc import Field
from bin.dev_tooling.yolo_dev import runTests, runTest, yolo
from examples.cute_paint import main as launchCutePaint
from examples.cute_video import main as launchCuteVideo
from examples.cutie_py import main as launchCutiePy
from examples.cutie_py import FormerName, IdeWindow, Session
from examples.cutie_py import WaylandSession
from examples.cute_kit import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import TypeAlias, Union, Optional, Callable

  MaybeStr: TypeAlias = Optional[str]
  StrField: TypeAlias = Union[str, Field]
  Tester: TypeAlias = Callable[[], int]
  MaybeType: TypeAlias = Optional[type]

NotImplementedType = type(NotImplemented)

Func = (
    FunctionType,
    MethodType,
    BuiltinFunctionType,
    ModuleType,
    MemberDescriptorType,
    WrapperDescriptorType,
    MethodWrapperType,
    MethodDescriptorType,
    ClassMethodDescriptorType,
    LambdaType,
    BuiltinMethodType,
)

Names = (
    'FunctionType',
    'MethodType',
    'BuiltinFunctionType',
    'ModuleType',
    'MemberDescriptorType',
    'WrapperDescriptorType',
    'MethodWrapperType',
    'MethodDescriptorType',
    'ClassMethodDescriptorType',
    'LambdaType',
    'BuiltinMethodType',
)

T = TypeVar('T')


def tester00() -> int:
  """
  Hello World!
  """
  stuff = [os, sys, 'Hello world!', runTest, runTests, copy]
  list.extend(stuff, (yolo,))
  for item in stuff:
    itemStr = object.__str__(item)
    clsName = str(type(item).__name__, )
    lineSpec = """%s::%s"""
    if len(itemStr) > 48:
      itemStr = """%s...""" % (itemStr[:45],)
    else:
      itemStr = str.rjust(itemStr, 48, ' ')
    if len(clsName) > 16:
      clsName = """%s...""" % (clsName[:13])
    else:
      clsName = str.ljust(clsName, 16, ' ')
    line = lineSpec % (itemStr, clsName)
    print("""|  %64s  |""" % line)
  else:
    return 0


def tester01() -> int:
  """
  Launches a cutienator application: a main window with a label, a text
  field and a button in a layout. What is typed shows in the label, by
  Qt's own connection of 'textChanged(QString)' to 'setText(QString)';
  the button quits. A timer clicks it, so the run ends by itself.
  """
  app = QApplication(sys.argv)
  window = QMainWindow()
  window.setWindowTitle('cutienator')
  window.resize(320, 160)
  central = QWidget()
  layout = QVBoxLayout(central)
  label = QLabel('Type something')
  edit = QLineEdit()
  button = QPushButton('Quit')
  layout.addWidget(label)
  layout.addWidget(edit)
  layout.addWidget(button)
  window.setCentralWidget(central)
  QObject.connect(edit, '2textChanged(QString)', label, '1setText(QString)')
  QObject.connect(button, '2clicked()', app, '1quit()')
  window.show()
  edit.setText('Hello, cutienator')
  print('label:', label.text())
  QTimer.singleShot(10000, button, '1click()')
  return QApplication.exec()


def tester02() -> int:
  """
  Launches Cute Paint, the example program of cutienator in
  'examples/cute_paint': a painting program with layers, ten tools,
  filters and undo, on a white picture. The run ends when its window is
  closed.
  """
  return launchCutePaint()


def tester03() -> int:
  """
  Launches Cute Video, the second example program of cutienator in
  'examples/cute_video': a video editor with a timeline, titles, fades
  and export to MP4, on an empty project. The run ends when its window
  is closed.
  """
  return launchCuteVideo()


def tester04() -> int:
  """
  Launches CutiePy, the third example program of cutienator in
  'examples/cutie_py': an editor of Python with the tools of an IDE. It
  begins with its start window, the projects opened before to choose
  from and New Project; the folder 'examples' is among them once opened.
  The run ends when its last window is closed.
  """
  return launchCutiePy()


def tester05() -> int:
  """
  Shows gaps of cutienator fixed on 2026-11-29, each printed: two enums
  joined by '|' give a plain number (13); a button only Qt holds keeps
  the function its class wrote, and Qt gives back the very object (15);
  a QByteArray takes and gives every byte, zero bytes too (9). Last, a
  dialog is left for 'deleteLater' as the run ends, which ended in a
  crash at exit before (16). See tmp/gaps_20261129.md.
  """
  app = QApplication(sys.argv)
  joined = Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap
  print('13: AlignCenter | TextWordWrap ->', joined, type(joined).__name__)

  class Clicker(QPushButton):
    """A button whose class writes 'nextCheckState' anew."""
    clicked = []

    def nextCheckState(self) -> None:
      """Notes the click."""
      Clicker.clicked.append(True)

  holder = QWidget()
  layout = QVBoxLayout(holder)

  def addButton() -> None:
    """Puts a button in the layout, and lets go of it."""
    button = Clicker('only Qt holds me')
    button.setCheckable(True)
    layout.addWidget(button)

  addButton()
  gc.collect()
  found = layout.itemAt(0).widget()
  found.click()
  print('15: Qt gives back a %s; its override ran: %s' % (
      type(found).__name__, bool(Clicker.clicked)))
  raw = b'a\x00b\xff'
  print('9: bytes(QByteArray(%r)) -> %r' % (raw, bytes(QByteArray(raw))))
  dialog = QProgressDialog('Leaving', 'Cancel', 0, 10, holder)
  dialog.show()
  QApplication.processEvents()
  dialog.deleteLater()
  print('16: a dialog is left for deleteLater; the run ends cleanly')
  return 0 if app is not None else 1


def tester06() -> int:
  """
  Launches CutiePy on the folder 'examples' with code offered by a
  language model on this machine: LM Studio's server, at its address
  'http://127.0.0.1:1234/v1', serving a model of code, as
  qwen2.5-coder-1.5b. The completion is turned on, should the session
  have it off; the model found shows in the status bar as 'AI: ...'.
  Type, and stop at the end of a line: what the model offers shows gray
  after the cursor; Tab takes it, Esc drops it. The server, the model and
  the delay are on the page 'AI Completion' of the settings, Ctrl+Alt+S.
  The run ends when the window is closed.
  """
  here = os.path.dirname(os.path.abspath(__file__))
  FormerName.moveFolders()
  wayland = WaylandSession()
  app = QApplication(wayland.getArguments(sys.argv))
  wayland.keepId(app)
  Theme.apply(app)
  window = IdeWindow()
  window.setSession(Session.load())
  window.build()
  window.restoreSession(os.path.join(here, 'examples'))
  window.setSettings(window.getSettings().replace(aiComplete=True))
  WaylandSession.nameWindow(window, 'project')
  window.show()
  return QApplication.exec()


if __name__ == '__main__':
  yolo(tester06)
