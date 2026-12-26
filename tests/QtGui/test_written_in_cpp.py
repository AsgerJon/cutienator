"""
TestWrittenInCpp calls the methods of objects whose class is written in C++,
as Qt's own are: a renderer for Vulkan, windows, a bridge for readers of the
screen, what undoes, what colours words. By hand, as Qt hands out no such
object itself: a small file of C++, made here by the compiler, has one of
each, which writes down what it is called with and answers.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
import tempfile
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals

if 'QtOpenGL' not in Rituals.getInstalledParts():
  raise SkipTest('QtOpenGL is not installed here')

from cutienator.QtCore import QEvent, QObject, QPoint, QRect, QSize
from cutienator.QtGui import QAbstractUndoItem, QAccessible
from cutienator.QtGui import QAccessibleBridge, QAccessibleBridgePlugin
from cutienator.QtGui import QAccessibleEvent, QAccessiblePlugin
from cutienator.QtGui import QExposeEvent, QGuiApplication, QPaintDevice
from cutienator.QtGui import QPaintEngine, QPaintEvent, QPainter, QPdfWriter
from cutienator.QtGui import QRegion, QResizeEvent, QSyntaxHighlighter
from cutienator.QtGui import QTest, QVulkanWindow, QVulkanWindowRenderer
from cutienator.QtOpenGL import QOpenGLShaderProgram, QOpenGLWindow

from tests.compiled_cpp import compiled
from tests.in_folder import InFolder

Metric = QPaintDevice.PaintDeviceMetric
WRITTEN = r"""
#include <QtGui/qaccessible.h>
#include <QtGui/qaccessiblebridge.h>
#include <QtGui/qaccessibleplugin.h>
#include <QtGui/qevent.h>
#include <QtGui/qpdfwriter.h>
#include <QtGui/qsyntaxhighlighter.h>
#include <QtGui/qtestsupport_gui.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/qvulkanwindow.h>
#include <QtOpenGL/qopenglshaderprogram.h>
#include <QtOpenGL/qopenglwindow.h>
static QStringList noted;
static void note(const char *name, const QString &with = {}) {
  noted << QLatin1StringView(name) + QLatin1Char(' ') + with;
}
static QString sized(QSize one) {
  return QStringLiteral("%1x%2").arg(one.width()).arg(one.height());
}
#define NOTE(NAME) void NAME() override { note(#NAME); }
struct Undone : QAbstractUndoItem { NOTE(undo) NOTE(redo) };
struct Coloured : QSyntaxHighlighter {
  Coloured() : QSyntaxHighlighter(static_cast<QObject *>(nullptr)) {}
  void highlightBlock(const QString &text) override {
    note("highlightBlock", text);
  }
};
struct Bridge : QAccessibleBridge {
  void setRootObject(QAccessibleInterface *one) override {
    note("setRootObject", one ? one->object()->objectName() : "nothing");
  }
  void notifyAccessibilityUpdate(QAccessibleEvent *event) override {
    note("notifyAccessibilityUpdate", event->object()->objectName()
         + QString::number(event->type()));
  }
};
static Bridge bridge;
struct Bridges : QAccessibleBridgePlugin {
  QAccessibleBridge *create(const QString &key) override {
    note("create", key);
    return key == "mine" ? &bridge : nullptr;
  }
};
struct Readers : QAccessiblePlugin {
  QAccessibleInterface *create(const QString &key, QObject *one) override {
    note("create", key + one->objectName());
    return QAccessible::queryAccessibleInterface(one);
  }
};
struct Observer : QAccessible::ActivationObserver {
  void accessibilityActiveChanged(bool isActive) override {
    note("accessibilityActiveChanged", isActive ? "came" : "went");
  }
};
struct Fingers : QTest::QTouchEventSequence {
  Fingers() : QTouchEventSequence(nullptr, nullptr, false) {}
  bool commit(bool isWaiting) override {
    note("commit", isWaiting ? "waits" : "goes on");
    return isWaiting;
  }
};
struct Frames : QVulkanWindowRenderer {
  NOTE(preInitResources) NOTE(initResources) NOTE(initSwapChainResources)
  NOTE(releaseSwapChainResources) NOTE(releaseResources)
  NOTE(startNextFrame) NOTE(physicalDeviceLost) NOTE(logicalDeviceLost)
};
static Frames frames;
struct Picture : QVulkanWindow {
  QVulkanWindowRenderer *createRenderer() override {
    note("createRenderer"); return &frames;
  }
  void exposeEvent(QExposeEvent *event) override {
    note("exposeEvent", QString::number(event->type()));
  }
  void resizeEvent(QResizeEvent *event) override {
    note("resizeEvent",
         sized(event->oldSize()) + " " + sized(event->size()));
  }
  bool event(QEvent *event) override {
    note("event", QString::number(event->type()));
    return event->type() == QEvent::User;
  }
};
struct Pane : QOpenGLWindow {
  NOTE(initializeGL) NOTE(paintGL) NOTE(paintUnderGL) NOTE(paintOverGL)
  void resizeGL(int wide, int high) override {
    note("resizeGL", sized({wide, high}));
  }
  void paintEvent(QPaintEvent *event) override {
    note("paintEvent", sized(event->rect().size()));
  }
  void resizeEvent(QResizeEvent *event) override {
    note("resizeEvent",
         sized(event->oldSize()) + " " + sized(event->size()));
  }
  int metric(PaintDeviceMetric which) const override {
    note("metric", QString::number(which)); return 1000 + which;
  }
  QPaintDevice *redirected(QPoint *place) const override {
    note("redirected"); if (place) *place = {3, 4};
    return const_cast<Pane *>(this);
  }
};
struct Program : QOpenGLShaderProgram {
  bool link() override {
    note("link"); return noted.size() % 2;
  }
};
#define MADE(NAME, BASE) \
  extern "C" Q_DECL_EXPORT void *make_##NAME() { \
    return static_cast<BASE *>(new NAME); } \
  extern "C" Q_DECL_EXPORT void remove_##NAME(void *one) { \
    delete static_cast<NAME *>(static_cast<BASE *>(one)); }
MADE(Undone, QAbstractUndoItem)
MADE(Coloured, QSyntaxHighlighter)
MADE(Bridges, QAccessibleBridgePlugin)
MADE(Readers, QAccessiblePlugin)
MADE(Observer, QAccessible::ActivationObserver)
MADE(Fingers, QTest::QTouchEventSequence)
MADE(Picture, QVulkanWindow)
MADE(Pane, QOpenGLWindow)
MADE(Program, QOpenGLShaderProgram)
struct Paper : QPdfWriter { Paper() : QPdfWriter("pages.pdf") {} };
MADE(Paper, QPdfWriter)
//  Nothing but its own place: its constructor is private.
struct Nothing { alignas(QAccessible) char room[sizeof(QAccessible)]; };
extern "C" Q_DECL_EXPORT void *make_Nothing() { return new Nothing; }
extern "C" Q_DECL_EXPORT void remove_Nothing(void *one) {
  delete static_cast<Nothing *>(one);
}
extern "C" Q_DECL_EXPORT const char *told() {
  static QByteArray last;
  last = noted.join('|').toUtf8(); noted.clear();
  return last.constData();
}
"""


class TestWrittenInCpp(InFolder):
  """Objects of classes that C++ has and Python has not."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the objects, where there is a compiler and Qt's headers."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    cls.made = tempfile.TemporaryDirectory(prefix='cutie_written_')
    try:
      cls.library = compiled(WRITTEN, cls.made.name, 'QtOpenGL', 'QtGui')
    except BaseException:
      cls.made.cleanup()
      raise
    cls.library.told.restype = ctypes.c_char_p

  @classmethod
  def tearDownClass(cls) -> None:
    """The folder goes."""
    cls.made.cleanup()
    super().tearDownClass()

  def make(self, kind: Any, name: str) -> Any:
    """Gives what stands for a new object of a class of C++."""
    make = getattr(self.library, 'make_' + name)
    remove = getattr(self.library, 'remove_' + name)
    make.restype, remove.argtypes = ctypes.c_void_p, [ctypes.c_void_p]
    address = make()
    self.addCleanup(remove, address)
    one = kind._cuteAt(address)
    self.assertIsInstance(one, kind)
    self.assertFalse(one.uglySide.isOurs())
    self.told()
    return one

  def told(self) -> List[str]:
    """Gives what the objects wrote down since it was last asked."""
    said = self.library.told().decode()
    return [each.strip() for each in said.split('|')] if said else []

  def named(self, name: str) -> QObject:
    """Gives an object with a name."""
    one = QObject()
    one.setObjectName(name)
    self.addCleanup(self.told)
    return one

  def test_undone_and_coloured(self) -> None:
    """Undoes and does again, and colours a line of words."""
    one = self.make(QAbstractUndoItem, 'Undone')
    one.undo()
    self.assertEqual(self.told(), ['undo'])
    one.redo()
    self.assertEqual(self.told(), ['redo'])
    self.make(QSyntaxHighlighter, 'Coloured').highlightBlock('a line')
    self.assertEqual(self.told(), ['highlightBlock a line'])

  def test_for_readers_of_the_screen(self) -> None:
    """Has a bridge made, tells it of things, and asks what one is."""
    plugin = self.make(QAccessibleBridgePlugin, 'Bridges')
    self.assertIsNone(plugin.create('other'))
    bridge = plugin.create('mine')
    self.assertIsInstance(bridge, QAccessibleBridge)
    self.assertEqual(self.told(), ['create other', 'create mine'])
    bridge.setRootObject(None)
    self.app.setObjectName('all')
    self.addCleanup(self.app.setObjectName, '')
    image = QAccessible.queryAccessibleInterface(self.app)
    bridge.setRootObject(image)
    thing, event = self.named('thing'), QAccessible.Event.NameChanged
    bridge.notifyAccessibilityUpdate(QAccessibleEvent(thing, event))
    self.assertEqual(self.told(), [
        'setRootObject nothing', 'setRootObject all',
        'notifyAccessibilityUpdate thing%d' % event.value])
    readers = self.make(QAccessiblePlugin, 'Readers')
    self.assertIs(readers.create('of ', self.app).object(), self.app)
    self.assertIsNone(readers.create('of ', thing))
    self.assertEqual(self.told(), ['create of all', 'create of thing'])
    observer = self.make(QAccessible.ActivationObserver, 'Observer')
    for isActive in (True, False):
      observer.accessibilityActiveChanged(isActive)
    self.assertEqual(self.told(), [
        'accessibilityActiveChanged came',
        'accessibilityActiveChanged went'])

  def test_a_copy_of_nothing(self) -> None:
    """Copies a QAccessible, which has nothing of its own to keep."""
    one = self.make(QAccessible, 'Nothing')
    other = QAccessible(one)
    self.assertIs(type(other), QAccessible)
    self.assertNotIn(
        other.uglySide.getAddress(), (None, 0, one.uglySide.getAddress()))

  def test_fingers(self) -> None:
    """Sends fingers, and says whether to wait."""
    one = self.make(QTest.QTouchEventSequence, 'Fingers')
    self.assertIs(one.commit(), True)
    self.assertIs(one.commit(False), False)
    self.assertEqual(self.told(), ['commit waits', 'commit goes on'])

  def test_a_window_of_vulkan(self) -> None:
    """Has a window hand out what draws in it, and tells both of what comes;
    no graphics card is asked."""
    one = self.make(QVulkanWindow, 'Picture')
    frames = one.createRenderer()
    self.assertIsInstance(frames, QVulkanWindowRenderer)
    self.assertEqual(self.told(), ['createRenderer'])
    for name in ('preInitResources', 'initResources',
                 'initSwapChainResources', 'releaseSwapChainResources',
                 'releaseResources', 'startNextFrame', 'physicalDeviceLost',
                 'logicalDeviceLost'):
      with self.subTest(name=name):
        getattr(frames, name)()
        self.assertEqual(self.told(), [name])
    one.exposeEvent(QExposeEvent(QRegion(QRect(0, 0, 9, 8))))
    one.resizeEvent(QResizeEvent(QSize(7, 5), QSize(3, 2)))
    self.assertIs(one.event(QEvent(QEvent.Type.User)), True)
    self.assertIs(one.event(QEvent(QEvent.Type.LanguageChange)), False)
    self.assertEqual(self.told(), [
        'exposeEvent %d' % QEvent.Type.Expose.value, 'resizeEvent 3x2 7x5',
        'event %d' % QEvent.Type.User.value,
        'event %d' % QEvent.Type.LanguageChange.value])

  def test_a_window_of_opengl(self) -> None:
    """Tells a window all that Qt tells one."""
    one = self.make(QOpenGLWindow, 'Pane')
    for name in ('initializeGL', 'paintGL', 'paintUnderGL', 'paintOverGL'):
      with self.subTest(name=name):
        getattr(one, name)()
        self.assertEqual(self.told(), [name])
    one.resizeGL(17, 13)
    one.paintEvent(QPaintEvent(QRect(1, 2, 19, 11)))
    one.resizeEvent(QResizeEvent(QSize(7, 5), QSize(3, 2)))
    self.assertEqual(self.told(), [
        'resizeGL 17x13', 'paintEvent 19x11', 'resizeEvent 3x2 7x5'])
    for which in (Metric.PdmWidth, Metric.PdmDpiY):
      self.assertEqual(one.metric(which), 1000 + which.value)
      self.assertEqual(self.told(), ['metric %d' % which.value])
    place = QPoint(1, 1)
    self.assertIs(one.redirected(place), one)
    self.assertEqual(place, QPoint(3, 4))
    self.assertEqual(self.told()[0], 'redirected')

  def test_a_program_for_dots(self) -> None:
    """Links a program, which goes well the first time alone."""
    one = self.make(QOpenGLShaderProgram, 'Program')
    self.assertIs(one.link(), True)
    self.assertIs(one.link(), False)
    self.assertEqual(self.told(), ['link', 'link'])

  def test_pages(self) -> None:
    """Paints two pages of a file by a writer that C++ made."""
    one = self.make(QPdfWriter, 'Paper')
    one.setResolution(100)
    self.assertEqual(one.metric(Metric.PdmDpiX), 100)
    self.assertEqual(one.metric(Metric.PdmWidth), one.width())
    self.assertNotEqual(one.metric(Metric.PdmHeight), one.width())
    self.assertEqual(one.paintEngine().type(), QPaintEngine.Type.Pdf)
    painter = QPainter(one)
    self.assertIs(one.newPage(), True)
    painter.end()
    self.assertEqual(self.read('pages.pdf').count(b'/Type /Page\n'), 2)
