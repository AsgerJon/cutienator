"""
TestQVirtualKeyboardInputEngine asks each function of
QVirtualKeyboardInputEngine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QMap, QTimerEvent, QVariant, Qt
from cutienator.QtGui import QGuiApplication
from cutienator.QtVirtualKeyboard import QVirtualKeyboardInputContext
from cutienator.QtVirtualKeyboard import QVirtualKeyboardInputEngine
from cutienator.QtVirtualKeyboard import QVirtualKeyboardSelectionListModel
from cutienator.QtVirtualKeyboard import QVirtualKeyboardTrace

from tests.charon_test import CharonTest


class TestQVirtualKeyboardInputEngine(CharonTest):
  """The functions of QVirtualKeyboardInputEngine."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QVirtualKeyboardInputContext()
    otherHolder = self.otherHolder = QVirtualKeyboardInputContext()
    self.one = oneHolder.inputEngine()
    self.other = otherHolder.inputEngine()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVirtualKeyboardInputEngine::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QVirtualKeyboardInputEngine.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QVirtualKeyboardInputEngine.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QVirtualKeyboardInputEngine.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVirtualKeyboardInputEngine.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVirtualKeyboardInputEngine::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_input_context(self) -> None:
    """What 'inputContext' answers."""
    one, other = self.one, self.other
    #  QVirtualKeyboardInputContext
    #      *QVirtualKeyboardInputEngine::inputContext() const
    self.assertIs(type(one.inputContext()), QVirtualKeyboardInputContext)
    self.assertIs(type(other.inputContext()), QVirtualKeyboardInputContext)

  def test_active_key(self) -> None:
    """What 'activeKey' answers."""
    one, other = self.one, self.other
    #  Qt::Key QVirtualKeyboardInputEngine::activeKey() const
    self.assertAnswer(one.activeKey(), Qt.Key.Key_unknown)
    self.assertAnswer(other.activeKey(), Qt.Key.Key_unknown)

  def test_previous_key(self) -> None:
    """What 'previousKey' answers."""
    one, other = self.one, self.other
    #  Qt::Key QVirtualKeyboardInputEngine::previousKey() const
    self.assertAnswer(one.previousKey(), Qt.Key.Key_unknown)
    self.assertAnswer(other.previousKey(), Qt.Key.Key_unknown)

  def test_input_method(self) -> None:
    """What 'inputMethod' answers."""
    one, other = self.one, self.other
    #  QVirtualKeyboardAbstractInputMethod
    #      *QVirtualKeyboardInputEngine::inputMethod() const
    self.assertIsNone(one.inputMethod())
    self.assertIsNone(other.inputMethod())

  def test_input_modes(self) -> None:
    """What 'inputModes' answers."""
    one, other = self.one, self.other
    #  QList<int> QVirtualKeyboardInputEngine::inputModes() const
    self.assertAnswer(one.inputModes(), QList[int]([]))
    self.assertAnswer(other.inputModes(), QList[int]([]))

  def test_input_mode(self) -> None:
    """What 'inputMode' answers."""
    one, other = self.one, self.other
    #  InputMode QVirtualKeyboardInputEngine::inputMode() const
    self.assertAnswer(
        one.inputMode(), QVirtualKeyboardInputEngine.InputMode.Latin)
    self.assertAnswer(
        other.inputMode(), QVirtualKeyboardInputEngine.InputMode.Latin)

  def test_word_candidate_list_model(self) -> None:
    """What 'wordCandidateListModel' answers."""
    one, other = self.one, self.other
    #  QVirtualKeyboardSelectionListModel
    #      *QVirtualKeyboardInputEngine::wordCandidateListModel() const
    self.assertIs(
        type(one.wordCandidateListModel()),
        QVirtualKeyboardSelectionListModel)
    self.assertIs(
        type(other.wordCandidateListModel()),
        QVirtualKeyboardSelectionListModel)

  def test_word_candidate_list_visible_hint(self) -> None:
    """What 'wordCandidateListVisibleHint' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputEngine::wordCandidateListVisibleHint() const
    self.assertAnswer(one.wordCandidateListVisibleHint(), False)
    self.assertAnswer(other.wordCandidateListVisibleHint(), False)

  def test_pattern_recognition_modes(self) -> None:
    """What 'patternRecognitionModes' answers."""
    one, other = self.one, self.other
    #  QList<int> QVirtualKeyboardInputEngine::patternRecognitionModes()
    #      const
    self.assertAnswer(one.patternRecognitionModes(), QList[int]([]))
    self.assertAnswer(other.patternRecognitionModes(), QList[int]([]))

  def test_set_input_mode(self) -> None:
    """What 'setInputMode' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::setInputMode(InputMode inputMode)
    one.setInputMode(QVirtualKeyboardInputEngine.InputMode.Numeric)
    other.setInputMode(QVirtualKeyboardInputEngine.InputMode.HiraganaFlick)

  def test_virtual_key_press(self) -> None:
    """What 'virtualKeyPress' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputEngine::virtualKeyPress(Qt::Key key, const
    #      QString &text, Qt::KeyboardModifiers modifiers, bool repeat)
    self.assertAnswer(
        one.virtualKeyPress(
            Qt.Key.Key_Space,
            'Hello World',
            Qt.KeyboardModifiers.ShiftModifier,
            True),
        True)
    self.assertAnswer(one.activeKey(), Qt.Key.Key_Space)
    self.assertAnswer(
        other.virtualKeyPress(
            Qt.Key.Key_unknown,
            'abcdefgh',
            Qt.KeyboardModifiers.KeyboardModifierMask,
            False),
        True)
    self.assertAnswer(
        one.virtualKeyPress(
            Qt.Key.Key_Hangul_Romaja,
            'x=1; y=2',
            Qt.KeyboardModifiers.MetaModifier,
            True),
        False)
    self.assertAnswer(
        other.virtualKeyPress(
            Qt.Key.Key_Shift,
            'Hello World',
            Qt.KeyboardModifiers.AltModifier,
            False),
        True)
    self.assertAnswer(other.activeKey(), Qt.Key.Key_Shift)

  def test_virtual_key_cancel(self) -> None:
    """What 'virtualKeyCancel' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::virtualKeyCancel()
    one.virtualKeyCancel()
    other.virtualKeyCancel()

  def test_virtual_key_release(self) -> None:
    """What 'virtualKeyRelease' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputEngine::virtualKeyRelease(Qt::Key key, const
    #      QString &text, Qt::KeyboardModifiers modifiers)
    self.assertAnswer(
        one.virtualKeyRelease(
            Qt.Key.Key_Space,
            'Hello World',
            Qt.KeyboardModifiers.ShiftModifier),
        False)
    self.assertAnswer(
        other.virtualKeyRelease(
            Qt.Key.Key_unknown,
            'abcdefgh',
            Qt.KeyboardModifiers.KeyboardModifierMask),
        False)
    self.assertAnswer(
        one.virtualKeyRelease(
            Qt.Key.Key_Hangul_Romaja,
            'x=1; y=2',
            Qt.KeyboardModifiers.MetaModifier),
        False)
    self.assertAnswer(
        other.virtualKeyRelease(
            Qt.Key.Key_Shift,
            'Hello World',
            Qt.KeyboardModifiers.AltModifier),
        False)

  def test_virtual_key_click(self) -> None:
    """What 'virtualKeyClick' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputEngine::virtualKeyClick(Qt::Key key, const
    #      QString &text, Qt::KeyboardModifiers modifiers)
    self.assertAnswer(
        one.virtualKeyClick(
            Qt.Key.Key_Space,
            'Hello World',
            Qt.KeyboardModifiers.ShiftModifier),
        False)
    self.assertAnswer(
        other.virtualKeyClick(
            Qt.Key.Key_unknown,
            'abcdefgh',
            Qt.KeyboardModifiers.KeyboardModifierMask),
        False)
    self.assertAnswer(
        one.virtualKeyClick(
            Qt.Key.Key_Hangul_Romaja,
            'x=1; y=2',
            Qt.KeyboardModifiers.MetaModifier),
        False)
    self.assertAnswer(
        other.virtualKeyClick(
            Qt.Key.Key_Shift,
            'Hello World',
            Qt.KeyboardModifiers.AltModifier),
        False)

  def test_trace_begin(self) -> None:
    """What 'traceBegin' answers."""
    one, other = self.one, self.other
    #  QVirtualKeyboardTrace *QVirtualKeyboardInputEngine::traceBegin(int
    #      traceId, PatternRecognitionMode patternRecognitionMode, const
    #      QVariantMap &traceCaptureDeviceInfo, const QVariantMap
    #      &traceScreenInfo)
    self.assertIsNone(
        one.traceBegin(
            2,
            QVirtualKeyboardInputEngine.PatternRecognitionMode.Handwriting,
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}),
            QMap[str, QVariant](
                {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)})))
    self.assertIsNone(
        other.traceBegin(
            3,
            QVirtualKeyboardInputEngine.PatternRecognitionMode
            .HandwritingRecoginition,
            QMap[str, QVariant](
                {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}),
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')})))

  def test_trace_end(self) -> None:
    """What 'traceEnd' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputEngine::traceEnd(QVirtualKeyboardTrace
    #      *trace)
    trace = QVirtualKeyboardTrace()
    self.assertAnswer(one.traceEnd(trace), False)
    trace2 = QVirtualKeyboardTrace()
    self.assertAnswer(other.traceEnd(trace2), False)
    trace3 = QVirtualKeyboardTrace()
    self.assertAnswer(one.traceEnd(trace3), False)
    trace4 = QVirtualKeyboardTrace()
    self.assertAnswer(other.traceEnd(trace4), False)

  def test_click_preedit_text(self) -> None:
    """What 'clickPreeditText' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputEngine::clickPreeditText(int cursorPosition)
    self.assertAnswer(one.clickPreeditText(2), False)
    self.assertAnswer(other.clickPreeditText(3), False)
    self.assertAnswer(one.clickPreeditText(5), False)
    self.assertAnswer(other.clickPreeditText(7), False)

  def test_virtual_key_clicked(self) -> None:
    """What 'virtualKeyClicked' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::virtualKeyClicked(Qt::Key key, const
    #      QString &text, Qt::KeyboardModifiers modifiers, bool isAutoRepeat)
    self.assertEmits(
        one.virtualKeyClicked,
        (
            Qt.Key.Key_Space,
            'Hello World',
            Qt.KeyboardModifiers.ShiftModifier,
            True),
        (
            Qt.Key.Key_Space,
            'Hello World',
            Qt.KeyboardModifiers.ShiftModifier,
            True))
    self.assertEmits(
        other.virtualKeyClicked,
        (
            Qt.Key.Key_unknown,
            'abcdefgh',
            Qt.KeyboardModifiers.KeyboardModifierMask,
            False),
        (
            Qt.Key.Key_unknown,
            'abcdefgh',
            Qt.KeyboardModifiers.KeyboardModifierMask,
            False))

  def test_active_key_changed(self) -> None:
    """What 'activeKeyChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::activeKeyChanged(Qt::Key key)
    self.assertEmits(
        one.activeKeyChanged, (Qt.Key.Key_Space,), (Qt.Key.Key_Space,))
    self.assertEmits(
        other.activeKeyChanged, (Qt.Key.Key_unknown,), (Qt.Key.Key_unknown,))

  def test_previous_key_changed(self) -> None:
    """What 'previousKeyChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::previousKeyChanged(Qt::Key key)
    self.assertEmits(
        one.previousKeyChanged, (Qt.Key.Key_Space,), (Qt.Key.Key_Space,))
    self.assertEmits(
        other.previousKeyChanged,
        (Qt.Key.Key_unknown,),
        (Qt.Key.Key_unknown,))

  def test_input_method_changed(self) -> None:
    """What 'inputMethodChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::inputMethodChanged()
    self.assertEmits(one.inputMethodChanged, (), ())
    self.assertEmits(other.inputMethodChanged, (), ())

  def test_input_method_reset(self) -> None:
    """What 'inputMethodReset' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::inputMethodReset()
    self.assertEmits(one.inputMethodReset, (), ())
    self.assertEmits(other.inputMethodReset, (), ())

  def test_input_method_update(self) -> None:
    """What 'inputMethodUpdate' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::inputMethodUpdate()
    self.assertEmits(one.inputMethodUpdate, (), ())
    self.assertEmits(other.inputMethodUpdate, (), ())

  def test_input_modes_changed(self) -> None:
    """What 'inputModesChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::inputModesChanged()
    self.assertEmits(one.inputModesChanged, (), ())
    self.assertEmits(other.inputModesChanged, (), ())

  def test_input_mode_changed(self) -> None:
    """What 'inputModeChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::inputModeChanged()
    self.assertEmits(one.inputModeChanged, (), ())
    self.assertEmits(other.inputModeChanged, (), ())

  def test_pattern_recognition_modes_changed(self) -> None:
    """What 'patternRecognitionModesChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::patternRecognitionModesChanged()
    self.assertEmits(one.patternRecognitionModesChanged, (), ())
    self.assertEmits(other.patternRecognitionModesChanged, (), ())

  def test_word_candidate_list_model_changed(self) -> None:
    """What 'wordCandidateListModelChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::wordCandidateListModelChanged()
    self.assertEmits(one.wordCandidateListModelChanged, (), ())
    self.assertEmits(other.wordCandidateListModelChanged, (), ())

  def test_word_candidate_list_visible_hint_changed(self) -> None:
    """What 'wordCandidateListVisibleHintChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      QVirtualKeyboardInputEngine::wordCandidateListVisibleHintChanged()
    self.assertEmits(one.wordCandidateListVisibleHintChanged, (), ())
    self.assertEmits(other.wordCandidateListVisibleHintChanged, (), ())

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputEngine::timerEvent(QTimerEvent *timerEvent)
    timerEvent = QTimerEvent(3)
    one.timerEvent(timerEvent)
    timerEvent = QTimerEvent(5)
    other.timerEvent(timerEvent)

  def test_reselect(self) -> None:
    """What 'reselect' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputEngine::reselect(int cursorPosition, const
    #      ReselectFlags &reselectFlags)
    self.assertAnswer(
        one.reselect(
            2, QVirtualKeyboardInputEngine.ReselectFlags.WordBeforeCursor),
        False)
    self.assertAnswer(
        other.reselect(
            3, QVirtualKeyboardInputEngine.ReselectFlags.WordAtCursor),
        False)
    self.assertAnswer(
        one.reselect(
            5, QVirtualKeyboardInputEngine.ReselectFlags.WordAfterCursor),
        False)
    self.assertAnswer(
        other.reselect(
            7, QVirtualKeyboardInputEngine.ReselectFlags.WordBeforeCursor),
        False)
