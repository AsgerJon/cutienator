"""
TestEngineForPlugins hands the engine of QML to a provider of maps, and to
the factory of a program that wants it. By hand: Charon leaves what reads
from the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import tempfile
from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication

from tests.asked_through_qt import AskedThroughQt
from tests.charon_test import CharonTest
from tests.compiled_cpp import compiled
from tests.cute.own_program import runProgram

for part in ('QtLocation', 'QtQml'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtLocation import QGeoServiceProvider
from cutienator.QtLocation import QGeoServiceProviderFactory
from cutienator.QtQml import QQmlEngine


#  A plugin that keeps the engine it is handed, as Qt has one that is built
#  into a program. What Qt reads of a plugin is a map in CBOR whose keys are
#  numbers: 2 for what it is a plugin of, 3 for its class, 4 for the rest.
PLUGIN = r"""
#include <QtCore/qobject.h>
#include <QtCore/qplugin.h>
#include <QtLocation/qgeoserviceproviderfactory.h>
#include <cstring>
static QQmlEngine *last = nullptr;
static int count = 0;
static const char *kind = qobject_interface_iid<
    QGeoServiceProviderFactory *>();
class Hay : public QObject, public QGeoServiceProviderFactory {
public:
  void *qt_metacast(const char *name) override {
    if (!std::strcmp(name, kind))
      return static_cast<QGeoServiceProviderFactory *>(this);
    return QObject::qt_metacast(name);
  }
  void setQmlEngine(QQmlEngine *engine) override {
    last = engine;
    ++count;
  }
};
static QObject *make_hay() {
  static Hay *one = new Hay;
  return one;
}
static QPluginMetaData tell_hay() {
  static const QByteArray words = [] {
    const QPluginMetaData::Header head{};
    QByteArray all(reinterpret_cast<const char *>(&head), sizeof head);
    all += "\xa3\x02\x78";
    all += char(std::strlen(kind));
    all += kind;
    all += "\x03\x63" "Hay" "\x04\xa3";
    all += "\x68" "Provider" "\x63" "hay";
    all += "\x67" "Version" "\x01";
    all += "\x6c" "Experimental" "\xf4";
    return all;
  }();
  return {words.constData(), size_t(words.size())};
}
extern "C" Q_DECL_EXPORT void take_hay() {
  qRegisterStaticPluginFunction(QStaticPlugin(make_hay, tell_hay));
}
extern "C" Q_DECL_EXPORT void *last_engine() { return last; }
extern "C" Q_DECL_EXPORT int count_engines() { return count; }
"""
#  Whoever asks for all providers from then on finds that one too, so it is
#  taken in by a program of its own.
ASKS = """
import ctypes, sys
from cutienator.QtCore import QCoreApplication
from cutienator.QtLocation import QGeoServiceProvider
from cutienator.QtQml import QQmlEngine
app, engine = QCoreApplication([]), QQmlEngine()
library = ctypes.CDLL(sys.argv[1])
library.last_engine.restype = ctypes.c_void_p
library.take_hay()
for given in (engine, None, engine):
  one = QGeoServiceProvider('hay')
  one.setQmlEngine(given)
  before = library.count_engines()
  one.mappingManager()
  wanted = given and given.uglySide.getAddress()
  print(before, library.count_engines(), library.last_engine() == wanted)
"""


def same(one: Any) -> Any:
  """Gives a thing as it is: it has to be the very one."""
  return one


class TestEngineForPlugins(AskedThroughQt, CharonTest):
  """QGeoServiceProvider and QGeoServiceProviderFactory."""

  @classmethod
  def setUpClass(cls) -> None:
    """An engine needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_factory(self) -> None:
    """A factory of a program is handed the very engine, or that there is
    none any more; Qt's own has no use for it and makes nothing the more."""
    engine = QQmlEngine()
    self.assertAsked(
        QGeoServiceProviderFactory, ('setQmlEngine', (engine,), None),
        ('setQmlEngine', (None,), None), look=same)
    one = QGeoServiceProviderFactory()
    self.takeForQts(one)
    self.assertIsNone(one.setQmlEngine(engine))
    self.assertIsNone(one.createRoutingManagerEngine({}, None, None))
    self.assertIsNone(engine.parent())

  def test_handed_to_a_plugin(self) -> None:
    """A provider hands the engine it has to its plugin as it loads it, and
    not before."""
    folder = tempfile.TemporaryDirectory()
    self.addCleanup(folder.cleanup)
    library = compiled(PLUGIN, folder.name, 'QtLocation', 'QtQml')
    said = runProgram(ASKS, library._name)
    self.assertEqual(
        said.split('\n')[:3], ['0 1 True', '1 2 True', '2 3 True'])

  def test_provider(self) -> None:
    """A provider keeps the engine for a plugin it loads later. No plugin
    of Qt says that it has it: it loads as well with it as without."""
    names = [*QGeoServiceProvider.availableServiceProviders()]
    if 'itemsoverlay' not in names:
      self.skipTest('the provider that needs no network is not here')
    engine = QQmlEngine()
    for given in (engine, None):
      with self.subTest(isGiven=given is not None):
        one = QGeoServiceProvider('itemsoverlay')
        self.assertIsNone(one.setQmlEngine(given))
        self.assertEqual(one.error(), QGeoServiceProvider.Error.NoError)
        self.assertIsNotNone(one.mappingManager())
        self.assertEqual(
            one.mappingError(), QGeoServiceProvider.Error.NoError)
