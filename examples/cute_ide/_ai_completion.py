"""AiCompletion asks a local language model how to go on with code."""
from __future__ import annotations

import json
import os
import time
from typing import TYPE_CHECKING

from cutienator.QtCore import QByteArray, QUrl
from cutienator.QtNetwork import QNetworkAccessManager, QNetworkReply
from cutienator.QtNetwork import QNetworkRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Sequence, Tuple

  Answer = Tuple[str, Any, str]


class AiCompletion:
  """
  Asks a server of language models on this machine, one that speaks the
  API of OpenAI as LM Studio, llama.cpp's server and Ollama do, how to go
  on with code at the cursor: the text before the cursor and the text
  after it are put in the prompt of the model's own 'fill in the middle',
  and the model writes what goes between. Through QtNetwork, polled: no
  signal is needed.

  The server is found first: '/models' is asked for the models it has,
  and, unless a model is named, the first that is not for embeddings is
  taken. While no server answers, nothing is asked, and it is tried
  again after 'RETRY' seconds; so is a server that stopped answering.

  'ask' sends a question, dropping one still waiting; 'poll' tells when
  it is answered: ('done', tag, text) or ('failed', tag, why), the tag
  being what 'ask' was given, or None while nothing is answered.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findTemplate(model: str) -> Tuple[str, str, str, Tuple[str, ...]]:
    """Gives the words a model of code puts around the text before the
    cursor, the text after it and what it writes, and the words it may
    end with, by its family, as its name says: Qwen's by default."""
    name = model.lower()
    if 'deepseek' in name:
      return ('<｜fim▁begin｜>', '<｜fim▁hole｜>', '<｜fim▁end｜>',
              ('<｜end▁of▁sentence｜>', '<｜EOT｜>'))
    if 'starcoder' in name or 'santacoder' in name:
      return ('<fim_prefix>', '<fim_suffix>', '<fim_middle>',
              ('<|endoftext|>', '<file_sep>'))
    if 'codellama' in name or 'code-llama' in name:
      return ('<PRE> ', ' <SUF>', ' <MID>', ('<EOT>', '</s>'))
    if 'codestral' in name:
      return ('[SUFFIX]', '[PREFIX]', '', ('</s>',))
    return ('<|fim_prefix|>', '<|fim_suffix|>', '<|fim_middle|>',
            ('<|fim_pad|>', '<|endoftext|>', '<|file_sep|>',
             '<|repo_name|>', '<|im_end|>'))

  @classmethod
  def writePrompt(cls, model: str, before: str, after: str,
                  examples: Sequence[str] = (), path: str = '') -> str:
    """
    Gives the prompt asking a model what goes between two texts.

    Examples, as the suggestions the user kept, are put before them in
    the form of a repository Qwen2.5-Coder learned, each a file of its
    own, '<|repo_name|>', '<|file_sep|>' and the name of each file, the
    file of the cursor last; a model of another family is not shown
    them.
    """
    prefix, suffix, middle, _ = cls.findTemplate(model)
    if 'codestral' in model.lower():
      #  Codestral asks the text after first.
      return '%s%s%s%s' % (prefix, after, suffix, before)
    asked = '%s%s%s%s%s' % (prefix, before, suffix, after, middle)
    if not examples or prefix != '<|fim_prefix|>':
      return asked
    ending = os.path.splitext(path)[1] or '.py'
    files = ['<|repo_name|>kept_suggestions']
    for number, example in enumerate(examples, 1):
      files.append('<|file_sep|>kept_%d%s\n%s' % (number, ending, example))
    files.append('<|file_sep|>%s\n%s' % (
        os.path.basename(path) or 'current%s' % ending, asked))
    return '\n'.join(files)

  @classmethod
  def cleanAnswer(cls, model: str, text: str, after: str) -> str:
    """Gives what a model wrote, cut where it began to write its own
    words or the next line of the text after the cursor again, with no
    blank space at its end."""
    prefix, suffix, middle, stops = cls.findTemplate(model)
    for word in (prefix, suffix, middle, *stops):
      if word.strip() and word in text:
        text = text[:text.index(word)]
    following = after.lstrip('\n').split('\n', 1)[0].strip()
    if following:
      #  A model may write the next line of the file again.
      lines = text.split('\n')
      for index, line in enumerate(lines):
        if index and line.strip() == following:
          text = '\n'.join(lines[:index])
          break
    return text.rstrip()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Seconds before a server that did not answer is asked again.
  RETRY = 60.0
  #  Milliseconds a question may take.
  TIMEOUT = 20000

  #  Fallback Variables

  #  Private Variables
  __ai_server__ = 'http://127.0.0.1:1234/v1'
  __ai_named_model__ = ''
  __ai_model__ = None
  __max_tokens__ = 96
  __ai_manager__ = None
  __ai_reply__ = None
  __reply_kind__ = None
  __reply_tag__ = None
  __reply_texts__ = None
  __down_until__ = 0.0
  __down_why__ = ''

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getServer(self) -> str:
    """Gives the address of the API, as 'http://127.0.0.1:1234/v1'."""
    return self.__ai_server__

  def getModel(self) -> Optional[str]:
    """Gives the model asked, or None while none is found."""
    return self.__ai_model__

  def isReady(self) -> bool:
    """Tells whether a model is found to ask."""
    return self.__ai_model__ is not None

  def isWaiting(self) -> bool:
    """Tells whether a question waits for its answer."""
    return self.__ai_reply__ is not None

  def getDownReason(self) -> str:
    """Gives why the server did not answer last, '' when it did."""
    return self.__down_why__

  def _getManager(self) -> QNetworkAccessManager:
    """Gives the manager of the network, made at first use."""
    if self.__ai_manager__ is None:
      self.__ai_manager__ = QNetworkAccessManager()
    return self.__ai_manager__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setServer(self, server: str, model: str = '') -> None:
    """Sets the address of the API and the model to ask, '' for the first
    it has; a change finds the server again."""
    server = server.strip().rstrip('/')
    model = model.strip()
    if (server, model) == (self.__ai_server__, self.__ai_named_model__):
      return
    self.__ai_server__, self.__ai_named_model__ = server, model
    self.reset()

  def setMaxTokens(self, count: int) -> None:
    """Sets how much the model may write at most, in its tokens."""
    self.__max_tokens__ = int(count)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def reset(self) -> None:
    """Forgets the model found and any question waiting: the server is
    found again at the next 'poll'."""
    self._drop()
    self.__ai_model__ = None
    self.__down_until__ = 0.0
    self.__down_why__ = ''

  def ask(self, before: str, after: str, tag: Any,
          examples: Sequence[str] = (), path: str = '') -> bool:
    """Asks what goes between two texts, shown the examples given, in
    a file at the path given, dropping a question still waiting; tells
    whether it was asked, which it is not while no model is found."""
    if not self.isReady():
      return False
    self._drop()
    model = self.__ai_model__
    body = {
        'model': model,
        'prompt': self.writePrompt(model, before, after, examples, path),
        'max_tokens': self.__max_tokens__,
        'temperature': 0.1,
        'stream': False,
        'stop': list(self.findTemplate(model)[3]),
    }
    self._send('completion', tag, '/completions', body, (before, after))
    return True

  def poll(self) -> Optional[Answer]:
    """Looks whether the question waiting is answered: gives ('done',
    tag, text) or ('failed', tag, why) once, else None. Finds the server
    first, when it is time to."""
    if self.__ai_reply__ is None:
      if self.__ai_model__ is None and time.time() >= self.__down_until__:
        self._send('models', None, '/models', None, None)
      return None
    reply = self.__ai_reply__
    if not reply.isFinished():
      return None
    kind, tag, texts = (self.__reply_kind__, self.__reply_tag__,
                        self.__reply_texts__)
    failed = reply.error() is not QNetworkReply.NetworkError.NoError
    why = reply.errorString() if failed else ''
    data = b'' if failed else bytes(reply.readAll())
    self._drop()
    answer = None  # type: Optional[Dict[str, Any]]
    if not failed:
      try:
        answer = json.loads(data.decode('utf-8'))
      except ValueError as refusal:
        failed, why = True, 'the server gave no JSON: %s' % refusal
    if kind == 'models':
      if not failed:
        found = self._chooseModel(answer)
        if found is None:
          failed, why = True, 'the server has no model of text'
          if self.__ai_named_model__:
            why = "the server has no model '%s'" % self.__ai_named_model__
        else:
          self.__ai_model__ = found
          self.__down_why__ = ''
      if failed:
        self.__down_until__ = time.time() + self.RETRY
        self.__down_why__ = why
      return None
    if not failed:
      try:
        text = answer['choices'][0]['text']
      except (KeyError, IndexError, TypeError):
        failed, why = True, 'the server gave no text: %r' % (answer,)
    if failed:
      self.__ai_model__ = None
      self.__down_until__ = time.time() + self.RETRY
      self.__down_why__ = why
      return 'failed', tag, why
    return 'done', tag, self.cleanAnswer(self.__ai_model__, text, texts[1])

  def _chooseModel(self, answer: Any) -> Optional[str]:
    """Gives the model named, where the server has it, or the first that
    is not for embeddings."""
    try:
      names = [one['id'] for one in answer['data']]
    except (KeyError, TypeError):
      return None
    if self.__ai_named_model__:
      named = self.__ai_named_model__
      return named if named in names else None
    for name in names:
      if 'embed' not in name.lower():
        return name
    return None

  def _send(self, kind: str, tag: Any, path: str,
            body: Optional[Dict[str, Any]],
            texts: Optional[Tuple[str, str]]) -> None:
    """Sends a question: a GET without a body, else a POST of JSON."""
    request = QNetworkRequest(QUrl(self.__ai_server__ + path))
    request.setTransferTimeout(self.TIMEOUT)
    manager = self._getManager()
    if body is None:
      reply = manager.get(request)
    else:
      request.setRawHeader(QByteArray(b'Content-Type'),
                           QByteArray(b'application/json'))
      reply = manager.post(request,
                           QByteArray(json.dumps(body).encode('utf-8')))
    self.__ai_reply__ = reply
    self.__reply_kind__, self.__reply_tag__ = kind, tag
    self.__reply_texts__ = texts

  def _drop(self) -> None:
    """Drops the question waiting, if any."""
    reply = self.__ai_reply__
    self.__ai_reply__ = None
    if reply is not None:
      if not reply.isFinished():
        reply.abort()
      reply.deleteLater()
