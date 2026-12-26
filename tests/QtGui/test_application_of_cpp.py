"""
TestApplicationOfCpp has a program whose application is made by C++, as where
Python is a part of a larger program, and a plugin for readers of the screen
in it, which 'QAccessible.cleanup' lets go of. By hand, as a program has one
application, and asks for such plugins once: both are in a program of their
own, with a small file of C++ that is made here by the compiler.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import subprocess
import sys

from tests.compiled_cpp import compiled
from tests.in_folder import InFolder

WRITTEN = r"""
#include <QtCore/qcborarray.h>
#include <QtCore/qcbormap.h>
#include <QtCore/qplugin.h>
#include <QtGui/qaccessible.h>
#include <QtGui/qaccessiblebridge.h>
#include <QtGui/qguiapplication.h>
static QStringList noted;
struct Application : QGuiApplication {
  Application(int &count, char **words) : QGuiApplication(count, words) {}
  bool notify(QObject *one, QEvent *event) override {
    if (event->type() != QEvent::User)
      return QGuiApplication::notify(one, event);
    noted << "notify " + one->objectName();
    return one->objectName() == "thing";
  }
  bool event(QEvent *event) override {
    if (event->type() < QEvent::User) return QGuiApplication::event(event);
    noted << "event " + QString::number(event->type());
    return event->type() == QEvent::User;
  }
};
struct Bridge : QAccessibleBridge {
  ~Bridge() { noted << "gone"; }
  void setRootObject(QAccessibleInterface *) override {}
  void notifyAccessibilityUpdate(QAccessibleEvent *event) override {
    noted << "told of " + event->object()->objectName();
  }
};
struct Bridges : QAccessibleBridgePlugin {
  QAccessibleBridge *create(const QString &key) override {
    noted << "create " + key; return new Bridge;
  }
};
static QObject *bridges() { static Bridges one; return &one; }
//  What moc writes of a plugin: what sort it is, its class, and its words.
static QPluginMetaData about() {
  static const QByteArray held = [] {
    const QPluginMetaData::Header header;
    const QCborMap words{{QStringLiteral("Keys"), QCborArray{"mine"}}};
    const QCborMap all{{2, QAccessibleBridgeFactoryInterface_iid},
                       {3, "Bridges"}, {4, words}};
    return QByteArray(reinterpret_cast<const char *>(&header), sizeof header)
        + all.toCborValue().toCbor();
  }();
  return {held.constData(), size_t(held.size())};
}
extern "C" Q_DECL_EXPORT void begin() {
  static int count = 1;
  static char name[] = "trial";
  static char *words[] = {name, nullptr};
  qRegisterStaticPluginFunction(QStaticPlugin(bridges, about));
  new Application(count, words);
}
extern "C" Q_DECL_EXPORT const char *told() {
  static QByteArray last;
  last = noted.join('|').toUtf8(); noted.clear();
  return last.constData();
}
"""
#  Ends without a word to Qt: the application is C++'s to remove, and Qt
#  keeps the place of the bridge that is gone.
PROGRAM = """
import ctypes, json, os, sys
from cutienator.QtCore import QEvent, QObject
from cutienator.QtGui import QAccessible, QAccessibleEvent, QGuiApplication
library = ctypes.CDLL(sys.argv[1])
library.told.restype = ctypes.c_char_p
def told():
  return library.told().decode().split('|')
library.begin()
app = QGuiApplication.instance()
one, other = QObject(), QObject()
one.setObjectName('thing')
found = [[isinstance(app, QGuiApplication), app.uglySide.isOurs()]]
user = QEvent.Type.User
found.append([app.notify(one, QEvent(user)), app.notify(other, QEvent(user)),
              app.event(QEvent(user)), app.event(QEvent(QEvent.Type(1001)))])
found.append(told())
QAccessible.setActive(True)
QAccessible.updateAccessibility(
    QAccessibleEvent(one, QAccessible.Event.NameChanged))
found.append(told())
QAccessible.cleanup()
found.append(told())
print('TOLD', json.dumps(found))
sys.stdout.flush()
os._exit(0)
"""


class TestApplicationOfCpp(InFolder):
  """An application and a plugin that no Python made."""

  def test_what_it_is_told(self) -> None:
    """Hands events to the application, tells the bridge of a thing, and has
    it let go."""
    library = compiled(WRITTEN, self.folder, 'QtGui')
    #  Without a screen Qt's plain way to its bridges is used on any system.
    surroundings = dict(
        os.environ, QT_QPA_PLATFORM='offscreen',
        PYTHONPATH=os.pathsep.join(filter(None, sys.path)))
    ran = subprocess.run(
        [sys.executable, '-c', PROGRAM, library._name], env=surroundings,
        timeout=80, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    lines = [line[5:] for line in ran.stdout.decode().splitlines()
             if line.startswith('TOLD ')]
    self.assertEqual((ran.returncode, len(lines)), (0, 1),
                     ran.stderr.decode('utf-8', 'replace')[-3000:])
    kind, answers, asked, told, gone = json.loads(lines[0])
    self.assertEqual(kind, [True, False])
    self.assertEqual(answers, [True, False, True, False])
    self.assertEqual(
        asked, ['notify thing', 'notify ', 'event 1000', 'event 1001'])
    self.assertEqual(told, ['create mine', 'told of thing'])
    self.assertEqual(gone, ['gone'])
