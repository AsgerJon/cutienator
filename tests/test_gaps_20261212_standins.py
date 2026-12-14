"""
TestGaps20261212Standins tests the public gaps of group "standins" done by
hand on 2026-12-12: the plugin classes Qt3DQuick3DRenderPlugin of
Qt3DQuickRender and QtQuickScene2DPlugin of Qt3DQuickScene2D, cute classes
now on hand ritual files that carry the class, moc's output and its one
function from Qt's source, as no Qt installs their headers; and the four
classes of QtWaylandCompositorQtShell, which stayed stand-ins that day,
as no Qt installs that part, which Qt builds as a QML plugin alone, and
are cute classes since 2026-12-13 (the ledger's P63). They run against
the real target files. A check whose ritual cannot run on this
machine yet is skipped, saying why: its part is not installed here, as
where Qt3D is not, or Summon has not built its target file, or built it
before the ritual file last changed. A ritual Summon left out of a target
file it built, as where the compiler refused it, fails the check.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

#  For each plugin class: its part, its name in the mangled names of
#  its rituals, and the hand's name of the ritual running Qt's own
#  'registerTypes' for a class of a program (named 'ritual_own_...'
#  until 2026-12-14, a name RetakeExpert takes out of a hand's file).
_PLUGINS = {
    'Qt3DQuick3DRenderPlugin': (
        'Qt3DQuickRender', '23Qt3DQuick3DRenderPlugin',
        'ritual_cute_quick3d_render_plugin_register_types_own'),
    'QtQuickScene2DPlugin': (
        'Qt3DQuickScene2D', '20QtQuickScene2DPlugin',
        'ritual_cute_quick_scene2d_plugin_register_types_own'),
}

#  What Rituals says, raising NotImplementedError, where a ritual cannot
#  run on this machine yet, each with what the skip says of it. A part
#  Summon tried here and refused says 'was not built here:' too, with
#  Summon's reason after it: that is no skip, and fails.
_NOT_YET = (
    ('which is not installed here',
     'the part of the ritual is not installed here'),
    ('was not built here: it has not been summoned here',
     'the target file of the ritual was not built here; Summon builds it'),
    ('which was built before its ritual file',
     'the target file was built before the ritual file last changed; '
     'Summon builds it again'),
)

#  What Rituals says, raising NotImplementedError, of a ritual Summon left
#  out of a target file it built, as where the compiler refused it.
_LEFT_OUT = re.compile(r"its ritual '[^']*' was left out of '")


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication where
  none is made yet, as the tests of widgets run after these in the same
  process want one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _pluginClass(name: str) -> type:
  """Gives the cute plugin class of that name, from the package of its
  part."""
  if name == 'Qt3DQuick3DRenderPlugin':
    from cutienator.Qt3DQuickRender import Qt3DQuick3DRenderPlugin
    return Qt3DQuick3DRenderPlugin
  if name == 'QtQuickScene2DPlugin':
    from cutienator.Qt3DQuickScene2D import QtQuickScene2DPlugin
    return QtQuickScene2DPlugin
  raise KeyError(name)


def _expectedSigils(name: str) -> Dict[str, Tuple[str, ...]]:
  """Gives each ritual of a plugin class with its sigil, as RitualGenerator
  writes those of a QQmlExtensionPlugin, from the mangled names, and the
  hand's own ritual of 'registerTypes'. No name begins 'ritual_own_'."""
  mangled = _PLUGINS[name][1]
  return {
      'ritual_ZNK%s10metaObjectEv' % mangled: ('address', 'address'),
      'ritual_ZN%s11qt_metacastEPKc' % mangled: (
          'address', 'address', 'chars'),
      'ritual_ZN%s11qt_metacallEN11QMetaObject4CallEiPPv' % mangled: (
          'int', 'address', 'int', 'int', 'address'),
      'ritual_ZN%s2trEPKcS1_i' % mangled: ('text', 'chars', 'chars', 'int'),
      'ritual_ZN%sC1EP7QObject' % mangled: ('address', 'address'),
      'ritual_ZN%s13registerTypesEPKc' % mangled: (
          'nothing', 'address', 'chars'),
      'ritual_take_%s' % name: ('bool', 'address', 'chars', 'address'),
      'ritual_method_list_%s' % name: ('address',),
      _PLUGINS[name][2]: ('nothing', 'address', 'chars'),
  }


class TestGaps20261212Standins(BaseTest):
  """The public gaps of group standins, done by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """
    Gives what 'call' gives, or skips the test where the ritual it calls
    cannot run on this machine yet, saying why and what Rituals said:
    the part of the ritual is not installed here, its target file was
    not built here, or it was built before its ritual file last changed.
    A ritual Summon left out of a target file it built fails the test.
    Any other NotImplementedError, as a stand-in's, is raised.
    """
    try:
      return call()
    except NotImplementedError as missing:
      said = str(missing)
      if _LEFT_OUT.search(said) is not None:
        self.fail('Summon left the ritual out: %s' % said)
      for words, why in _NOT_YET:
        if words in said:
          self.skipTest('%s: %s' % (why, said))
      raise

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The plugin classes, shared checks  # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _checkCuteClass(self, name: str) -> None:
    """The class is a cute class built on QQmlExtensionPlugin, no stand-in,
    and the sigil file of its part lists each of its rituals as the ritual
    file has it."""
    from cutienator.cute import UnsupportedMeta
    from cutienator.occult import Rituals
    from cutienator.QtQml import QQmlExtensionPlugin
    cls = _pluginClass(name)
    self.assertNotIsInstance(cls, UnsupportedMeta)
    self.assertTrue(issubclass(cls, QQmlExtensionPlugin))
    self.assertEqual(cls.__dict__['__qt_class__'], name)
    self.assertEqual(
        cls.__dict__['__take_ritual__'], 'ritual_take_%s' % name)
    sigils = Rituals.getSigils(_PLUGINS[name][0])
    for ritual, sigil in _expectedSigils(name).items():
      self.assertIn(ritual, sigils)
      self.assertEqual(tuple(sigils[ritual]), sigil)
      self.assertEqual(Rituals.getPartsOf(ritual), (_PLUGINS[name][0],))
    mangled = _PLUGINS[name][1]
    self.assertEqual([one for one in sigils if mangled in one
                      and one.startswith('ritual_own_')], [])

  def _checkMade(self, name: str) -> None:
    """An object made from Python is of the class, its meta-object moc's
    copy built on QQmlExtensionPlugin's, and its 'registerTypes', Qt's,
    does nothing and gives nothing."""
    cls = _pluginClass(name)
    plugin = self._orSkip(lambda: cls())
    meta = self._orSkip(plugin.metaObject)
    self.assertEqual(meta.className(), name)
    self.assertEqual(meta.superClass().className(), 'QQmlExtensionPlugin')
    self.assertTrue(plugin.inherits('QQmlExtensionPlugin'))
    self.assertIsNone(self._orSkip(lambda: plugin.registerTypes('cute.uri')))
    self.assertIsNone(self._orSkip(lambda: plugin.registerTypes(None)))
    self.assertIsNone(plugin.parent())

  def _checkParent(self, name: str) -> None:
    """The parent handed to the constructor is the object's parent."""
    from cutienator.QtCore import QObject
    cls = _pluginClass(name)
    parent = QObject()
    plugin = self._orSkip(lambda: cls(parent))
    self.assertIs(plugin.parent(), parent)

  def _checkTr(self, name: str) -> None:
    """'tr' gives the text back where no translator knows it."""
    cls = _pluginClass(name)
    self.assertEqual(self._orSkip(lambda: cls.tr('cute text')), 'cute text')
    self.assertEqual(
        self._orSkip(lambda: cls.tr('cute text', None, -1)), 'cute text')

  def _checkStaticMetaObject(self, name: str) -> None:
    """The method list moc wrote for the class, by its ritual, names the
    class and stands on QQmlExtensionPlugin's."""
    from cutienator.QtCore import QMetaObject
    cls = _pluginClass(name)
    meta = self._orSkip(lambda: QMetaObject.staticMetaObject(cls))
    self.assertEqual(meta.className(), name)
    self.assertEqual(meta.superClass().className(), 'QQmlExtensionPlugin')

  def _checkWrittenAnew(self, name: str) -> None:
    """A class of a program writes 'registerTypes' anew: Qt's call of the
    function, through QQmlExtensionPlugin's, reaches it with the URI as a
    'str', and its 'super()' runs Qt's own, which gives nothing and does
    not come back to Python."""
    from cutienator.occult import Rituals
    cls = _pluginClass(name)
    ritual = 'ritual_ZN19QQmlExtensionPlugin13registerTypesEPKc'

    def make() -> Any:
      """Makes the class of the program and an object of it."""

      class Written(cls):
        """Notes each URI, then runs Qt's own."""

        def __init__(self) -> None:
          super().__init__()
          self.uris = []  # type: List[Optional[str]]

        def registerTypes(self, uri: Optional[str]) -> None:
          """Notes the URI, then runs Qt's own."""
          self.uris.append(uri)
          super().registerTypes(uri)

      return Written()

    written = self._orSkip(make)
    self.assertTrue(written.uglySide.isOurs())
    address = written.uglySide.getAddress()
    self._orSkip(lambda: Rituals.callFrom(
        'QtQml', ritual, address, 'cute.types\xe6'.encode()))
    self._orSkip(lambda: Rituals.callFrom('QtQml', ritual, address, None))
    self.assertEqual(written.uris, ['cute.types\xe6', None])
    written.registerTypes('from.python')
    self.assertEqual(written.uris[-1], 'from.python')
    self.assertEqual(len(written.uris), 3)

  def _checkRefused(self, name: str) -> None:
    """A constructor handed what Qt takes no QObject as is refused in
    Python, before any ritual."""
    cls = _pluginClass(name)
    for wrong in (1, 'parent', 2.5):
      with self.assertRaises((TypeError, DispatchException)):
        cls(wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Qt3DQuick3DRenderPlugin  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_render_plugin_cute_class(self) -> None:
    """Qt3DQuick3DRenderPlugin is a cute class with its nine rituals."""
    self._checkCuteClass('Qt3DQuick3DRenderPlugin')

  def test_render_plugin_made(self) -> None:
    """A Qt3DQuick3DRenderPlugin made from Python, and its registerTypes."""
    self._checkMade('Qt3DQuick3DRenderPlugin')

  def test_render_plugin_parent(self) -> None:
    """A Qt3DQuick3DRenderPlugin made with a parent."""
    self._checkParent('Qt3DQuick3DRenderPlugin')

  def test_render_plugin_tr(self) -> None:
    """Qt3DQuick3DRenderPlugin.tr."""
    self._checkTr('Qt3DQuick3DRenderPlugin')

  def test_render_plugin_static_meta_object(self) -> None:
    """The method list moc wrote for Qt3DQuick3DRenderPlugin."""
    self._checkStaticMetaObject('Qt3DQuick3DRenderPlugin')

  def test_render_plugin_written_anew(self) -> None:
    """registerTypes of a class built on Qt3DQuick3DRenderPlugin."""
    self._checkWrittenAnew('Qt3DQuick3DRenderPlugin')

  def test_render_plugin_refused(self) -> None:
    """A wrong argument to Qt3DQuick3DRenderPlugin is refused."""
    self._checkRefused('Qt3DQuick3DRenderPlugin')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtQuickScene2DPlugin   # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_scene2d_plugin_cute_class(self) -> None:
    """QtQuickScene2DPlugin is a cute class with its nine rituals."""
    self._checkCuteClass('QtQuickScene2DPlugin')

  def test_scene2d_plugin_made(self) -> None:
    """A QtQuickScene2DPlugin made from Python, and its registerTypes."""
    self._checkMade('QtQuickScene2DPlugin')

  def test_scene2d_plugin_parent(self) -> None:
    """A QtQuickScene2DPlugin made with a parent."""
    self._checkParent('QtQuickScene2DPlugin')

  def test_scene2d_plugin_tr(self) -> None:
    """QtQuickScene2DPlugin.tr."""
    self._checkTr('QtQuickScene2DPlugin')

  def test_scene2d_plugin_static_meta_object(self) -> None:
    """The method list moc wrote for QtQuickScene2DPlugin."""
    self._checkStaticMetaObject('QtQuickScene2DPlugin')

  def test_scene2d_plugin_written_anew(self) -> None:
    """registerTypes of a class built on QtQuickScene2DPlugin."""
    self._checkWrittenAnew('QtQuickScene2DPlugin')

  def test_scene2d_plugin_refused(self) -> None:
    """A wrong argument to QtQuickScene2DPlugin is refused."""
    self._checkRefused('QtQuickScene2DPlugin')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes of QtWaylandCompositorQtShell  # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_qt_shell_classes_are_cute_classes(self) -> None:
    """The four classes of QtWaylandCompositorQtShell, stand-ins until
    2026-12-13 (the ledger's P63), are cute classes: the package lists
    the four, none is a stand-in, and the sigil files of the part list
    the take ritual of each."""
    from cutienator.cute import MetaCute, UnsupportedMeta
    from cutienator.occult import Rituals
    from cutienator import QtWaylandCompositorQtShell as part
    names = ('QWaylandQtShell', 'QWaylandQtShellSurface',
             'QWaylandQtShellChrome', 'QWaylandQtShellQuickExtension')
    self.assertEqual(sorted(part.__all__), sorted(names))
    sigils = Rituals.getSigils('QtWaylandCompositorQtShell')
    self.assertGreater(len(sigils), 150)
    for name in names:
      cls = getattr(part, name)
      self.assertNotIsInstance(cls, UnsupportedMeta)
      self.assertIsInstance(cls, MetaCute)
      self.assertEqual(cls.__dict__['__qt_class__'], name)
      self.assertEqual(
          cls.__dict__['__take_ritual__'], 'ritual_take_%s' % name)
      self.assertIn('ritual_take_%s' % name, sigils)
    self.assertTrue(issubclass(
        part.QWaylandQtShellQuickExtension, part.QWaylandQtShell))

  def test_qt_shell_classes_are_made_and_answer(self) -> None:
    """Where the Qt of the machine has the QML plugin of the part, each
    of the four classes is made from Python and answers, and a signal of
    one reaches a Python function; elsewhere the check is skipped."""
    from cutienator import QtWaylandCompositorQtShell as part

    def make() -> Any:
      """Makes one of each, C++ objects and all."""
      made = (part.QWaylandQtShell(), part.QWaylandQtShellQuickExtension(),
              part.QWaylandQtShellSurface(), part.QWaylandQtShellChrome())
      for one in made:
        one._getUglySide()
      return made

    shell, extension, surface, chrome = self._orSkip(make)
    for one, name in (
        (shell, 'QWaylandQtShell'),
        (extension, 'QWaylandQtShellQuickExtension'),
        (surface, 'QWaylandQtShellSurface'),
        (chrome, 'QWaylandQtShellChrome')):
      self.assertEqual(one.metaObject().className(), name)
    self.assertIsInstance(extension, part.QWaylandQtShell)
    self.assertEqual(str(surface.windowTitle()), '')
    self.assertIs(surface.active(), False)
    self.assertIs(chrome.hasTitleBar(), True)
    self.assertIs(chrome.hasDecorations(), True)
    self.assertIsNone(chrome.titleBar())
    seen = []  # type: List[Any]
    surface.windowTitleChanged.connect(lambda *args: seen.append(args))
    surface.windowTitleChanged.emit()
    self.assertEqual(len(seen), 1)

  def test_qt_shell_data_is_no_stub(self) -> None:
    """'data' of QWaylandQtShellSurface and of
    QWaylandQtShellQuickExtension, stubs until 2026-12-14, are functions
    on the rituals their ritual files list."""
    from cutienator.occult import Rituals
    from cutienator import QtWaylandCompositorQtShell as part
    sigils = Rituals.getSigils('QtWaylandCompositorQtShell')
    for cls, ritual in (
        (part.QWaylandQtShellSurface,
         'ritual_ZN22QWaylandQtShellSurface4dataEv'),
        (part.QWaylandQtShellQuickExtension,
         'ritual_ZN29QWaylandQtShellQuickExtension4dataEv')):
      function = cls.__dict__['data']
      self.assertNotIsInstance(function, staticmethod)
      self.assertIn('QQmlListProperty', function.__doc__)
      self.assertIn(ritual, sigils)
      self.assertIn('ritual_drop_%s__QQmlListProperty_QObject' % (
          cls.__name__,), sigils)

  def test_qt_shell_data_gives_the_list(self) -> None:
    """Where the classes can be made, 'data' gives a QQmlListProperty of
    QObject, empty at first, which holds what is appended to it."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import QQmlListProperty
    from cutienator import QtWaylandCompositorQtShell as part

    def make() -> Any:
      """Makes the two, C++ objects and all, and asks each."""
      extension = part.QWaylandQtShellQuickExtension()
      surface = part.QWaylandQtShellSurface()
      return extension, extension.data(), surface, surface.data()

    extension, declared, surface, children = self._orSkip(make)
    for listed in (declared, children):
      self.assertIsInstance(listed, QQmlListProperty)
      self.assertEqual(len(listed), 0)
    added = QObject()
    declared.append(added)
    self.assertEqual(len(declared), 1)
    self.assertIs(declared[0], added)
    self.assertEqual(len(extension.data()), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The skip of these tests  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_or_skip_tells_not_yet_from_left_out(self) -> None:
    """A ritual that cannot run here yet skips a check, one Summon left
    out fails it, and any other NotImplementedError is raised, each in
    the words Rituals raises it with ('Rituals._runIn')."""

    def raiser(said: str) -> Callable:
      """Gives a call raising NotImplementedError in these words."""

      def call() -> None:
        """Raises NotImplementedError in the words given."""
        raise NotImplementedError(said)

      return call

    target = "'/q/libcutienator_Qt3DQuickRender.so'"
    notYet = (
        "The ritual 'ritual_a' calls a function the Qt of this machine "
        "does not have: its ritual file is of Qt3DQuickRender, which is "
        "not installed here.",
        "The ritual 'ritual_a' cannot be called on this machine: the "
        "target file of Qt3DQuickRender, %s, was not built here: it has "
        "not been summoned here; Rituals.summon() builds it." % target,
        "The ritual 'ritual_a' is not offered by %s, which was built "
        "before its ritual file '/q/a.cpp' last changed. Rituals.summon() "
        "builds it again." % target,
    )
    for said in notYet:
      with self.assertRaises(SkipTest):
        self._orSkip(raiser(said))
    leftOut = (
        "'Qt3DQuick3DRenderPlugin.tr' cannot be called on this machine: "
        "its ritual 'ritual_a' was left out of %s, because the compiler "
        "refused it. Every other ritual of its ritual file is there."
        % target)
    with self.assertRaises(self.failureException):
      self._orSkip(raiser(leftOut))
    others = (
        "The ritual 'ritual_a' calls a function the Qt of this machine "
        "does not have: its ritual file has it between Qt's own '#if' "
        "lines, which do not hold here, so %s does not offer it." % target,
        "Qt's class 'QWaylandQtShell' of QtWaylandCompositorQtShell: no "
        "Qt installs that part.",
    )
    for said in others:
      with self.assertRaises(NotImplementedError):
        self._orSkip(raiser(said))
