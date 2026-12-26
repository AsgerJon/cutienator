"""
TestOwnMethod has a program write an input method, what makes text of the
keys of the keyboard on the screen: Qt's engine asks it for all, and what
the program leaves out Qt answers. One written in QML is asked from Python as
well. By hand: Charon makes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List, Optional
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QMap, QUrl, QVariant, Qt
from cutienator.QtGui import QGuiApplication, QInputMethodEvent

from tests.kept_test import KeptTest

if 'QtVirtualKeyboard' not in Rituals.getInstalledParts():
  raise SkipTest('QtVirtualKeyboard is not installed here')

from cutienator import QtVirtualKeyboard as keyboard  # noqa: E402

BASE = keyboard.QVirtualKeyboardAbstractInputMethod
ENGINE = keyboard.QVirtualKeyboardInputEngine
MODEL = keyboard.QVirtualKeyboardSelectionListModel
TRACE = keyboard.QVirtualKeyboardTrace
MODE, CASE = ENGINE.InputMode, ENGINE.TextCase
PATTERN, LIST = ENGINE.PatternRecognitionMode, MODEL.Type
ROLE = MODEL.Role
WORDS = LIST.WordCandidateList
FREE = Qt.KeyboardModifier.NoModifier

#  Not with 'import QtQuick': that has an 'InputMethod' too, which none can
#  make.
IN_QML = b'''
import QtQuick.VirtualKeyboard
InputMethod {
  property string notes: ""
  property var kept: null
  function inputModes(locale) {
    return [InputEngine.InputMode.Latin, InputEngine.InputMode.Greek]
  }
  function setInputMode(locale, mode) {
    notes += "mode " + locale + " " + mode + ";"
    return true
  }
  function setTextCase(which) { notes += "case;"; return true }
  function keyEvent(key, text, modifiers) {
    notes += "key " + key + " " + text + " " + modifiers + ";"
    return text === "a"
  }
  function selectionLists() {
    return [SelectionListModel.Type.WordCandidateList]
  }
  function selectionListItemCount(type) { return 3 }
  function selectionListData(type, index, role) {
    return role === SelectionListModel.Role.Display ? "word " + index : 1
  }
  function selectionListItemSelected(type, index) {
    notes += "selected " + index + ";"
  }
  function selectionListRemoveItem(type, index) { return true }
  function patternRecognitionModes() {
    return [InputEngine.PatternRecognitionMode.Handwriting]
  }
  function clickPreeditText(at: int) { return at === 4 }
  function traceBegin(number: int, mode: int, device, screen) {
    notes += "begin " + number + " " + device.dpi + ";"
    return kept
  }
  function traceEnd(trace) { return trace === kept }
  function reset() { notes += "reset;" }
  function update() { notes += "update;" }
  function clearInputMode() { notes += "clear;" }
}
'''


class Silent(BASE):
  """Writes what it has to, and leaves the rest to Qt."""

  def __init__(self) -> None:
    """It has been asked nothing."""
    super().__init__()
    self.notes = []  # type: List[Any]

  def inputModes(self, locale: str) -> List[Any]:
    """Two."""
    return [MODE.Latin, MODE.Numeric]

  def setInputMode(self, locale: str, mode: Any) -> bool:
    """Notes which."""
    self.notes.append(('setInputMode', mode))
    return True

  def setTextCase(self, case: Any) -> bool:
    """Notes which."""
    self.notes.append(('setTextCase', case))
    return True

  def keyEvent(self, key: Any, text: str, modifiers: Any) -> bool:
    """Takes a letter, and no other key."""
    self.notes.append(('keyEvent', key, text, modifiers))
    return text.isalpha()


class Handing(Silent):
  """Notes all that Qt asks, and hands it on to Qt's own."""

  def note(self, name: str, *args: Any) -> Any:
    """Notes it, and hands it on."""
    self.notes.append((name, *args))
    return getattr(BASE, name)(self, *args)

  def selectionLists(self) -> Any:
    """Which lists it has."""
    return self.note('selectionLists')

  def selectionListItemCount(self, kind: Any) -> int:
    """How long one is."""
    return self.note('selectionListItemCount', kind)

  def selectionListData(self, kind: Any, at: int, role: Any) -> Any:
    """What stands in one."""
    return self.note('selectionListData', kind, at, role)

  def selectionListItemSelected(self, kind: Any, at: int) -> None:
    """One was taken."""
    self.note('selectionListItemSelected', kind, at)

  def selectionListRemoveItem(self, kind: Any, at: int) -> bool:
    """One is to go."""
    return self.note('selectionListRemoveItem', kind, at)

  def patternRecognitionModes(self) -> Any:
    """What it can read of what a finger writes."""
    return self.note('patternRecognitionModes')

  def traceBegin(self, number: int, mode: Any, device: Any,
                 screen: Any) -> Any:
    """A finger begins to write."""
    return self.note('traceBegin', number, mode, device, screen)

  def traceEnd(self, trace: Any) -> bool:
    """The finger is gone."""
    return self.note('traceEnd', trace)

  def clickPreeditText(self, at: int) -> bool:
    """The word not yet done is touched."""
    return self.note('clickPreeditText', at)

  def reset(self) -> None:
    """Begins anew."""
    self.note('reset')

  def update(self) -> None:
    """Something is other than it was."""
    self.note('update')

  def clearInputMode(self) -> None:
    """Another takes over."""
    self.note('clearInputMode')


class Words(Handing):
  """Has words to choose from, and reads what a finger writes."""

  def __init__(self) -> None:
    """Three words."""
    super().__init__()
    self.words, self.traces = ['hay', 'needle', 'straw'], []

  def selectionLists(self) -> Any:
    """One list."""
    super().selectionLists()
    return [WORDS]

  def selectionListItemCount(self, kind: Any) -> int:
    """As many as there are."""
    super().selectionListItemCount(kind)
    return len(self.words)

  def selectionListData(self, kind: Any, at: int, role: Any) -> Any:
    """The word, or what Qt says of it."""
    given = super().selectionListData(kind, at, role)
    return QVariant(self.words[at]) if role == ROLE.Display else given

  def selectionListRemoveItem(self, kind: Any, at: int) -> bool:
    """Takes it out."""
    super().selectionListRemoveItem(kind, at)
    del self.words[at]
    self.selectionListChanged.emit(kind)
    return True

  def patternRecognitionModes(self) -> Any:
    """Handwriting."""
    super().patternRecognitionModes()
    return [PATTERN.Handwriting]

  def traceBegin(self, number: int, mode: Any, device: Any,
                 screen: Any) -> Optional[Any]:
    """Gives what is to be written into."""
    super().traceBegin(number, mode, device, screen)
    self.traces.append(TRACE())
    return self.traces[-1]

  def traceEnd(self, trace: Any) -> bool:
    """Takes it."""
    super().traceEnd(trace)
    return True

  def clickPreeditText(self, at: int) -> bool:
    """Only the third letter."""
    super().clickPreeditText(at)
    return at == 3


class TestOwnMethod(KeptTest):
  """QVirtualKeyboardAbstractInputMethod, and the engine it works for."""

  @classmethod
  def setUpClass(cls) -> None:
    """The context asks the application for its input."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication([])

  def setUp(self) -> None:
    """A context with an engine of its own."""
    self.context = keyboard.QVirtualKeyboardInputContext()
    self.engine = self.context.inputEngine()

  def hand(self, one: Any) -> Any:
    """Gives the engine a method, until the test is over."""
    self.engine.setInputMethod(one)
    self.addCleanup(self.engine.setInputMethod, None)
    return one

  def test_handed_to_the_engine(self) -> None:
    """The method knows the engine for as long as it is the engine's."""
    one, told = Handing(), []
    self.engine.inputMethodChanged.connect(
        lambda: told.append(self.engine.inputMethod()))
    self.assertIsNone(one.inputEngine())
    self.assertIsNone(one.inputContext())
    self.engine.setInputMethod(one)
    self.assertIs(self.engine.inputMethod(), one)
    self.assertIs(one.inputEngine(), self.engine)
    self.assertIs(one.inputContext(), self.context)
    self.assertEqual(one.notes[0], ('setTextCase', CASE.Lower))
    self.assertEqual(
        [*self.engine.inputModes()], [MODE.Latin.value, MODE.Numeric.value])
    del one.notes[:]
    other = Silent()
    self.engine.setInputMethod(other)
    #  The old one lets go before the new one comes.
    self.assertIn(('clearInputMode',), one.notes)
    self.assertIsNone(one.inputEngine())
    self.engine.setInputMethod(None)
    self.assertIsNone(self.engine.inputMethod())
    self.assertEqual(told, [one, other, None])

  def test_keys(self) -> None:
    """A key on the screen comes to the method, and so does the mode."""
    one, clicked = self.hand(Silent()), []
    self.engine.virtualKeyClicked.connect(
        lambda *args: clicked.append(args[:2]))
    del one.notes[:]
    shift = Qt.KeyboardModifier.ShiftModifier
    self.assertTrue(self.engine.virtualKeyClick(Qt.Key.Key_A, 'A', shift))
    self.assertTrue(
        self.engine.virtualKeyPress(Qt.Key.Key_B, 'b', FREE, False))
    self.assertEqual(self.engine.activeKey(), Qt.Key.Key_B)
    self.assertEqual(len(one.notes), 1)
    self.assertTrue(self.engine.virtualKeyRelease(Qt.Key.Key_B, 'b', FREE))
    self.assertEqual(self.engine.previousKey(), Qt.Key.Key_B)
    self.engine.setInputMode(MODE.Numeric)
    self.assertEqual(self.engine.inputMode(), MODE.Numeric)
    self.assertEqual(one.notes, [
        ('keyEvent', Qt.Key.Key_A, 'A', shift),
        ('keyEvent', Qt.Key.Key_B, 'b', FREE),
        ('setInputMode', MODE.Numeric)])
    self.assertEqual(clicked, [(Qt.Key.Key_A, 'A'), (Qt.Key.Key_B, 'b')])

  def test_words(self) -> None:
    """The words to choose from are those of the method."""
    one = self.hand(Words())
    model, active, taken = self.engine.wordCandidateListModel(), [], []
    model.activeItemChanged.connect(active.append)
    model.itemSelected.connect(taken.append)
    self.assertTrue(self.engine.wordCandidateListVisibleHint())
    self.assertIs(model.dataSource(), one)
    self.assertEqual(model.count(), 0)
    one.selectionListChanged.emit(WORDS)
    self.assertEqual(model.count(), 3)
    self.assertEqual([model.dataAt(at).toString() for at in range(3)],
                     ['hay', 'needle', 'straw'])
    #  What the program has no word for is as Qt has it.
    self.assertIs(
        model.dataAt(1, ROLE.CanRemoveSuggestion).toBool(), False)
    self.assertEqual(
        model.dataAt(1, ROLE.WordCompletionLength).toInt(), (0, True))
    self.assertIn(
        ('selectionListData', WORDS, 1, ROLE.WordCompletionLength),
        one.notes)
    one.selectionListActiveItemChanged.emit(WORDS, 2)
    self.assertEqual(active, [2])
    model.selectItem(1)
    #  There is no fourth.
    model.selectItem(3)
    self.assertEqual(taken, [1])
    self.assertEqual(
        one.notes[-1], ('selectionListItemSelected', WORDS, 1))
    model.removeItem(1)
    self.assertIn(('selectionListRemoveItem', WORDS, 1), one.notes)
    self.assertEqual([model.dataAt(at).toString() for at in range(2)],
                     ['hay', 'straw'])
    del one.notes[:]
    one.selectionListsChanged.emit()
    self.assertEqual(one.notes[0], ('selectionLists',))
    #  The model may be handed another by itself.
    other = Words()
    other.words = ['one']
    model.setDataSource(other, WORDS)
    self.assertEqual((model.dataSource(), model.count()), (other, 0))
    other.selectionListChanged.emit(WORDS)
    self.assertEqual(model.dataAt(0).toString(), 'one')
    model.setDataSource(None, WORDS)
    self.assertIsNone(model.dataSource())

  def test_written_by_a_finger(self) -> None:
    """What a finger writes goes into what the method gives."""
    one = self.hand(Words())
    self.assertEqual([*self.engine.patternRecognitionModes()],
                     [PATTERN.Handwriting.value])
    device, screen = QMap[str, QVariant](), QMap[str, QVariant]()
    device.insert('dpi', QVariant(96))
    trace = self.engine.traceBegin(12, PATTERN.Handwriting, device, screen)
    self.assertIs(trace, one.traces[0])
    self.assertEqual(trace.traceId(), 12)
    name, number, mode, given, _ = [
        each for each in one.notes if each[0] == 'traceBegin'][0]
    self.assertEqual((number, mode, given['dpi'].value()),
                     (12, PATTERN.Handwriting, 96))
    self.assertTrue(self.engine.traceEnd(trace))
    self.assertEqual(one.notes[-1], ('traceEnd', trace))
    #  Nothing it did not say it can read.
    self.assertIsNone(self.engine.traceBegin(
        13, PATTERN.PatternRecognitionDisabled, device, screen))
    self.assertFalse(self.engine.clickPreeditText(2))
    self.assertTrue(self.engine.clickPreeditText(3))

  def test_left_to_qt(self) -> None:
    """What the program leaves out Qt answers: with nothing."""
    one = self.hand(Handing())
    del one.notes[:]
    model = self.engine.wordCandidateListModel()
    self.assertFalse(self.engine.wordCandidateListVisibleHint())
    self.assertEqual([*one.selectionLists()], [])
    self.assertEqual(one.selectionListItemCount(WORDS), 0)
    self.assertEqual(
        one.selectionListData(WORDS, 0, ROLE.Display).value(), '')
    self.assertEqual(one.selectionListData(
        WORDS, 0, ROLE.Dictionary).toInt(),
        (MODEL.DictionaryType.Default.value, True))
    self.assertFalse(one.selectionListRemoveItem(WORDS, 0))
    self.assertIsNone(one.selectionListItemSelected(WORDS, 0))
    self.assertEqual(model.count(), 0)
    self.assertEqual([*self.engine.patternRecognitionModes()], [])
    nothing = QMap[str, QVariant]()
    self.assertIsNone(
        one.traceBegin(1, PATTERN.Handwriting, nothing, nothing))
    self.assertFalse(one.traceEnd(TRACE()))
    self.assertFalse(self.engine.clickPreeditText(0))
    del one.notes[:]
    self.engine.inputMethodReset.emit()
    self.engine.inputMethodUpdate.emit()
    self.assertEqual(one.notes, [('reset',), ('update',)])

  def test_written_in_qml(self) -> None:
    """One that QML made: each function runs the one written there."""
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    maker = QQmlEngine()
    part = QQmlComponent(maker)
    part.setData(QByteArray(IN_QML), QUrl('file:///needle.qml'))
    if 'is not installed' in part.errorString():
      raise SkipTest('the QML of the keyboard is not here')
    self.assertEqual(part.errorString(), '')
    one = part.create()
    self.assertIsInstance(one, BASE)
    self.addCleanup(self.engine.setInputMethod, None)
    self.engine.setInputMethod(one)
    self.assertIs(one.inputEngine(), self.engine)
    self.assertIs(one.inputContext(), self.context)
    self.assertEqual([*one.inputModes('el')], [MODE.Latin, MODE.Greek])
    self.assertEqual([*one.selectionLists()], [WORDS])
    self.assertEqual(one.selectionListItemCount(WORDS), 3)
    self.assertEqual(one.selectionListData(
        WORDS, 2, ROLE.Display).toString(), 'word 2')
    self.assertEqual(
        [*one.patternRecognitionModes()], [PATTERN.Handwriting])
    self.assertTrue(one.clickPreeditText(4))
    self.assertFalse(one.clickPreeditText(3))
    device, screen = QMap[str, QVariant](), QMap[str, QVariant]()
    device.insert('dpi', QVariant(96))
    one.setProperty('notes', QVariant(''))
    #  QML can make none itself: this one is the program's.
    mine = TRACE()
    one.setProperty('kept', QVariant(mine))
    trace = one.traceBegin(12, PATTERN.Handwriting, device, screen)
    self.assertEqual(one.property('notes').toString(), 'begin 12 96;')
    self.assertIs(trace, mine)
    self.assertTrue(one.traceEnd(trace))
    self.assertFalse(one.traceEnd(TRACE()))

    def noted(run: Any) -> str:
      """Gives what one call has it note."""
      one.setProperty('notes', QVariant(''))
      run()
      return one.property('notes').toString()

    self.assertEqual(noted(lambda: self.assertTrue(
        one.setInputMode('el', MODE.Greek))),
        'mode el %d;' % MODE.Greek.value)
    self.assertEqual(noted(lambda: self.assertTrue(
        one.setTextCase(CASE.Upper))), 'case;')
    shift = Qt.KeyboardModifier.ShiftModifier
    for text in 'ab':
      self.assertEqual(noted(lambda: self.assertIs(
          one.keyEvent(Qt.Key.Key_B, text, shift), text == 'a')),
          'key %d %s %d;' % (Qt.Key.Key_B.value, text, shift.value))
    self.assertEqual(noted(lambda: one.selectionListItemSelected(
        WORDS, 2)), 'selected 2;')
    #  Qt's class for QML does not hand this one on, whatever is written.
    self.assertFalse(one.selectionListRemoveItem(WORDS, 1))
    self.assertEqual(noted(one.reset), 'reset;')
    self.assertEqual(noted(one.update), 'update;')
    self.assertEqual(noted(one.clearInputMode), 'clear;')

  def test_text_not_done(self) -> None:
    """The word that is not done yet, with how it is to look."""
    kind = QInputMethodEvent.AttributeType
    told = []  # type: List[str]
    self.context.preeditTextChanged.connect(
        lambda: told.append(self.context.preeditText()))
    marks = [QInputMethodEvent.Attribute(kind.Cursor, 2, 1, QVariant())]
    self.context.setPreeditText('needle', marks, -1, 2)
    self.assertEqual(self.context.preeditText(), 'needle')
    found = [(each.type, each.start, each.length)
             for each in self.context.preeditTextAttributes()]
    #  Where the program gives no look, Qt draws a line under all of it.
    self.assertEqual(
        found, [(kind.Cursor, 2, 1), (kind.TextFormat, 0, 6)])
    self.assertEqual(told, ['needle'])
    self.context.clear()
    self.assertEqual(self.context.preeditText(), '')

  def test_dictionary(self) -> None:
    """Words of a program that an input method may look into."""
    manager = keyboard.QVirtualKeyboardDictionaryManager.instance()
    one, told = manager.createDictionary('haystack'), []
    self.assertEqual(one.name(), 'haystack')
    self.assertIn('haystack', [*manager.availableDictionaries()])
    self.assertIs(manager.dictionary('haystack'), one)
    self.assertIsNone(manager.dictionary('needlestack'))
    one.contentsChanged.connect(lambda: told.append(len(one.contents())))
    one.setContents(['needle', 'hay'])
    self.assertEqual([*one.contents()], ['needle', 'hay'])
    #  The same again changes nothing.
    one.setContents(['needle', 'hay'])
    self.assertEqual(told, [2])
    one.resetContents()
    self.assertEqual([*one.contents()], [])
    self.assertEqual(told, [2, 0])
    one.contentsChanged.emit()
    self.assertEqual(told, [2, 0, 0])
