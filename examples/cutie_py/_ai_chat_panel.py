"""AiChatPanel is the panel AI Chat of CutiePy: a conversation with the
language model about the code."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import html
import re
from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QCheckBox, QHBoxLayout, QLabel
from cutienator.QtWidgets import QTextBrowser, QVBoxLayout, QWidget

from ..cute_kit import Button, SearchField
from ._ai_chat import AiChat
from ._code_style import CodeStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  from cutienator.QtCore import QTimerEvent

  Message = Dict[str, str]
  Server = Tuple[str, Any]
  Context = Tuple[str, str, str]


class AiChatPanel(QWidget):
  """
  A conversation with the model CutiePy asks for completion, or the
  server of the user's: the messages so far, the answer shown as it is
  written, and a field for the next question, Return sending it.

  With 'Show it the file' the model is shown the file of the editor,
  and with 'Show it the selection' the text selected, before the
  question; the window gives them, by the function of context, as
  (path, text of the file, selection). 'Insert Code' puts the last
  block of code of the last answer at the cursor of the editor, by the
  function of inserting. 'New Chat' forgets the conversation, 'Stop'
  the answer being written.

  The panel asks the window for the server, by the function of
  servers: ('ready', (address, model, key)); ('waiting', what it waits
  for), as while a model of the chat downloads or loads, when the
  question waits in the conversation and is asked again on a timer
  until the model is ready; or ('failed', why), when the question goes
  back into the field. A question the model fails to answer goes back
  into the field too, out of the conversation; 'Stop' takes back one
  that waits.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findCode(text: str) -> List[str]:
    """Gives the blocks of code of an answer, between lines of three
    backticks, in order."""
    return [match.group(1) for match in re.finditer(
        r'```[^\n]*\n(.*?)(?:\n)?```', text, re.DOTALL)]

  @staticmethod
  def writeHtml(text: str) -> str:
    """Gives an answer as rich text: blocks of code between three
    backticks as blocks of code, '`code`' as code, the rest as text."""
    parts = re.split(r'```[^\n]*\n(.*?)(?:\n)?(?:```|$)', text,
                     flags=re.DOTALL)
    out = []
    for index, part in enumerate(parts):
      if index % 2:
        out.append('<pre style="background:#26262b">%s</pre>' % (
            html.escape(part, False)))
        continue
      words = html.escape(part, False)
      words = re.sub(r'`([^`\n]+)`', r'<code>\1</code>', words)
      out.append(words.replace('\n', '<br>'))
    return ''.join(out)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  TICK = 60
  #  Milliseconds between two asks of a question that waits for the
  #  model.
  WAIT_TICK = 500
  #  The most letters of a file the model is shown.
  FILE_LETTERS = 12000
  SYSTEM = ('You help a programmer inside CutiePy, an IDE of Python. '
            'Answer briefly and exactly. Put code in blocks between lines '
            'of three backticks.')

  #  Fallback Variables

  #  Private Variables
  __chat_client__ = None
  __chat_messages__ = None
  __chat_view__ = None
  __chat_input__ = None
  __chat_status__ = None
  __file_box__ = None
  __selection_box__ = None
  __server_action__ = None
  __context_action__ = None
  __insert_action__ = None
  __timer_id__ = None
  #  Whether the last question waits for the model to be ready.
  __chat_waiting__ = False
  #  Python holds the buttons, whose overrides die with the cute objects.
  __panel_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getMessages(self) -> List[Message]:
    """Gives the conversation so far, the answer being written last."""
    return [dict(one) for one in self.__chat_messages__]

  def getClient(self) -> AiChat:
    """Gives what asks the model."""
    return self.__chat_client__

  def getInput(self) -> SearchField:
    """Gives the field of the question."""
    return self.__chat_input__

  def getView(self) -> QTextBrowser:
    """Gives the view of the conversation."""
    return self.__chat_view__

  def getStatus(self) -> str:
    """Gives what the panel says of the model."""
    return self.__chat_status__.text()

  def isAnswering(self) -> bool:
    """Tells whether an answer is being written, or the question waits
    for the model."""
    return self.__chat_waiting__ or self.__chat_client__.isWaiting()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setServerAction(self, action: Callable[[], Server]) -> None:
    """Sets what gives the server, see the class."""
    self.__server_action__ = action

  def setContextAction(self, action: Callable[[], Context]) -> None:
    """Sets what gives the file and the selection, see the class."""
    self.__context_action__ = action

  def setInsertAction(self, action: Callable[[str], None]) -> None:
    """Sets what puts code at the cursor of the editor."""
    self.__insert_action__ = action

  def setShowFile(self, shown: bool) -> None:
    """Sets whether the model is shown the file."""
    self.__file_box__.setChecked(shown)

  def setShowSelection(self, shown: bool) -> None:
    """Sets whether the model is shown the selection."""
    self.__selection_box__.setChecked(shown)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """A panel with no conversation yet."""
    super().__init__(parent)
    self.__chat_client__ = AiChat()
    self.__chat_messages__ = []
    view = QTextBrowser()
    field = SearchField()
    field.setPlaceholderText('Ask about the code; Return sends')
    field.setFont(CodeStyle.getFont())
    field.setKeyAction(Qt.Key.Key_Return, self.send)
    field.setKeyAction(Qt.Key.Key_Enter, self.send)
    fileBox = QCheckBox('Show it the file')
    selectionBox = QCheckBox('Show it the selection')
    selectionBox.setChecked(True)
    status = QLabel('')
    status.setWordWrap(True)
    buttons = []
    row = QHBoxLayout()
    row.addWidget(fileBox)
    row.addWidget(selectionBox)
    row.addStretch(1)
    for text, action in (('Send', self.send), ('Stop', self.stop),
                         ('Insert Code', self.insertCode),
                         ('New Chat', self.newChat)):
      button = Button(text)
      button.setAction(action)
      buttons.append(button)
      row.addWidget(button)
    rows = QVBoxLayout(self)
    rows.setContentsMargins(4, 2, 4, 2)
    rows.addWidget(view, 1)
    rows.addWidget(status)
    rows.addWidget(field)
    rows.addLayout(row)
    self.__chat_view__, self.__chat_input__ = view, field
    self.__chat_status__ = status
    self.__file_box__, self.__selection_box__ = fileBox, selectionBox
    self.__panel_buttons__ = buttons

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _show(self) -> None:
    """Shows the conversation, the newest at the bottom."""
    out = []
    for message in self.__chat_messages__:
      if message['role'] == 'user':
        out.append('<p><b>You</b><br>%s</p>' % html.escape(
            message['shown'], False).replace('\n', '<br>'))
      elif message['role'] == 'assistant':
        out.append('<p><b>Model</b><br>%s</p>' % (
            self.writeHtml(message['content']) or '<i>...</i>'))
    self.__chat_view__.setHtml(''.join(out))
    bar = self.__chat_view__.verticalScrollBar()
    bar.setValue(bar.maximum())

  def _writeQuestion(self, question: str) -> str:
    """Gives the question with the file and the selection the model is
    to be shown before it."""
    if self.__context_action__ is None:
      return question
    path, text, selection = self.__context_action__()
    parts = []
    if self.__file_box__.isChecked() and text:
      kept = text if len(text) <= self.FILE_LETTERS else (
          text[:self.FILE_LETTERS] + '\n...')
      parts.append('The file %s:\n```python\n%s\n```' % (path or 'unsaved',
                                                          kept))
    if self.__selection_box__.isChecked() and selection.strip():
      parts.append('The code selected:\n```python\n%s\n```' % selection)
    parts.append(question)
    return '\n\n'.join(parts)

  def _ask(self) -> bool:
    """Asks the model to answer the conversation; tells whether it was
    asked, which it is not while no model is ready."""
    state, found = ('failed', 'No model is ready: turn AI completion on '
                    'in the settings, Ctrl+Alt+S, or name a server of your '
                    'own there.') if self.__server_action__ is None else (
        self.__server_action__())
    if state == 'waiting':
      self.__chat_waiting__ = True
      self.__chat_status__.setText('%s; the question is asked once the '
                                   'model is ready.' % found)
      if self.__timer_id__ is None:
        self.__timer_id__ = self.startTimer(self.WAIT_TICK)
      return True
    self.__chat_waiting__ = False
    if state != 'ready':
      self.__chat_status__.setText(found)
      return False
    address, model, key = found
    messages = [{'role': 'system', 'content': self.SYSTEM}] + [
        {'role': one['role'], 'content': one['content']}
        for one in self.__chat_messages__]
    self.__chat_client__.ask(address, model, key, messages)
    self.__chat_messages__.append({'role': 'assistant', 'content': '',
                                   'shown': ''})
    self.__chat_status__.setText('%s is writing...' % model)
    if self.__timer_id__ is None:
      self.__timer_id__ = self.startTimer(self.TICK)
    return True

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def timerEvent(self, event: QTimerEvent) -> None:
    """Asks again the question that waits for the model; else reads
    what came of the answer."""
    if not self.__chat_waiting__:
      self.poll()
      return
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None
    if not self._ask():
      self._takeBack()
    self._show()

  def _takeBack(self) -> None:
    """Puts the last question back into the field, out of the
    conversation."""
    if self.__chat_messages__ and (
        self.__chat_messages__[-1]['role'] == 'user'):
      question = self.__chat_messages__.pop()
      self.__chat_input__.setText(question['shown'])
      self.__chat_input__.syncText()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def ask(self, question: str) -> bool:
    """Asks a question, with what the model is to be shown, see the
    class; tells whether it was asked."""
    question = question.strip()
    if not question or self.isAnswering():
      return False
    self.__chat_messages__.append({
        'role': 'user', 'content': self._writeQuestion(question),
        'shown': question})
    if not self._ask():
      self.__chat_messages__.pop()
      return False
    self._show()
    return True

  def send(self) -> None:
    """Asks the question in the field, and empties it."""
    field = self.__chat_input__
    if self.ask(field.text()):
      field.setText('')
      field.syncText()

  def poll(self) -> None:
    """Shows what came of the answer being written."""
    found = self.__chat_client__.poll()
    if found is None:
      return
    kind, text = found
    answer = self.__chat_messages__[-1]
    if kind == 'failed':
      self.__chat_messages__.pop()
      self._takeBack()
      self.__chat_status__.setText('The model did not answer: %s; the '
                                   'question is back in the field.' % text)
    else:
      answer['content'] = answer['shown'] = text
    if kind != 'writing':
      if kind == 'done':
        self.__chat_status__.setText('')
      if self.__timer_id__ is not None:
        self.killTimer(self.__timer_id__)
        self.__timer_id__ = None
    self._show()

  def stop(self) -> None:
    """Stops the answer being written; what came of it stays. A
    question that waits for the model goes back into the field."""
    if self.__chat_waiting__:
      self.__chat_waiting__ = False
      if self.__timer_id__ is not None:
        self.killTimer(self.__timer_id__)
        self.__timer_id__ = None
      self._takeBack()
      self.__chat_status__.setText('Stopped.')
      self._show()
      return
    if not self.isAnswering():
      return
    self.__chat_client__.stop()
    answer = self.__chat_messages__[-1]
    answer['content'] = answer['shown'] = self.__chat_client__.getText()
    if not answer['content']:
      self.__chat_messages__.pop()
    self.__chat_status__.setText('Stopped.')
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None
    self._show()

  def newChat(self) -> None:
    """Forgets the conversation."""
    self.stop()
    self.__chat_messages__ = []
    self.__chat_status__.setText('')
    self._show()

  def insertCode(self) -> None:
    """Puts the last block of code of the last answer at the cursor of
    the editor."""
    for message in reversed(self.__chat_messages__):
      if message['role'] == 'assistant':
        blocks = self.findCode(message['content'])
        if blocks and self.__insert_action__ is not None:
          self.__insert_action__(blocks[-1])
          return
        break
    self.__chat_status__.setText('The last answer has no block of code.')

  def applyStyle(self) -> None:
    """Takes the font of 'CodeStyle', as after a zoom."""
    self.__chat_input__.setFont(CodeStyle.getFont())
