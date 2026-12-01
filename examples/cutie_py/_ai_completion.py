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
                  files: Sequence[Tuple[str, str]] = (), path: str = ''
                  ) -> str:
    """
    Gives the prompt asking a model what goes between two texts.

    Files, each a name and a text, as the library of the suggestions the
    user kept, see 'HistoryLibrary', are put before them in the form of
    a repository Qwen2.5-Coder learned, '<|repo_name|>', then
    '<|file_sep|>' and the name of each file, the file of the cursor
    last; a model of another family is not shown them. The files come
    first and change seldom, so the server reads them from its cache.
    """
    prefix, suffix, middle, _ = cls.findTemplate(model)
    if 'codestral' in model.lower():
      #  Codestral asks the text after first.
      return '%s%s%s%s' % (prefix, after, suffix, before)
    asked = '%s%s%s%s%s' % (prefix, before, suffix, after, middle)
    if not files or prefix != '<|fim_prefix|>':
      return asked
    parts = ['<|repo_name|>kept_suggestions']
    for name, text in files:
      parts.append('<|file_sep|>%s\n%s' % (name, text))
    parts.append('<|file_sep|>%s\n%s' % (
        os.path.basename(path) or 'current%s' % (
            os.path.splitext(path)[1] or '.py'), asked))
    return '\n'.join(parts)

  @staticmethod
  def readOverflow(answer: Any) -> int:
    """Gives the tokens of a question llama.cpp's server refused as more
    than its context has room for, as its answer tells, else 0."""
    try:
      error = answer['error']
      if error.get('type') == 'exceed_context_size_error':
        return int(error['n_prompt_tokens'])
    except (KeyError, TypeError, ValueError, AttributeError):
      pass  # No such refusal: another failure, told as it is.
    return 0

  @classmethod
  def cutWindow(cls, text: str, place: int, before: int, after: int
                ) -> Tuple[str, str]:
    """
    Gives the code a question shows around a place in a text: at least
    'before' letters before it and at most 'after' after it.

    The start does not follow each letter typed: it is set back to a
    multiple of 'STEP' and on to the start of the next line, so it stays
    put while the user types, and the server reads the code before the
    cursor from its cache, the new letters alone anew.
    """
    start = max(0, place - before)
    if start:
      start -= start % cls.STEP
      line = text.find('\n', start, place)
      if line >= 0:
        start = line + 1
    return text[start:place], text[place:place + after]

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
  TIMEOUT = 60000
  #  Letters the start of the code before the cursor moves by at once;
  #  see 'cutWindow'.
  STEP = 1024
  #  Milliseconds the question that warms the cache may take: it reads
  #  the whole library of what the user kept, a minute for 25,000
  #  tokens of it on the processor of gcloud, without a GPU.
  WARM_TIMEOUT = 300000

  #  Fallback Variables

  #  Private Variables
  __ai_server__ = 'http://127.0.0.1:1234/v1'
  __ai_named_model__ = ''
  __ai_key__ = ''
  __ai_model__ = None
  __max_tokens__ = 96
  __ai_manager__ = None
  __ai_reply__ = None
  __reply_kind__ = None
  __reply_tag__ = None
  __reply_texts__ = None
  __reply_letters__ = 0
  #  Letters of a prompt for each of its tokens, as the server last
  #  counted them; 3 until it did, as comp1337 counts.
  __letters_per_token__ = 3.0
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

  def getKey(self) -> str:
    """Gives the key the server asks for, '' for none."""
    return self.__ai_key__

  def getModel(self) -> Optional[str]:
    """Gives the model asked, or None while none is found."""
    return self.__ai_model__

  def getLettersPerToken(self) -> float:
    """Gives how many letters of a prompt make a token of the model, as
    the server counted the last prompt, 3 until it did."""
    return self.__letters_per_token__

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

  def setServer(self, server: str, model: str = '', key: str = '') -> None:
    """Sets the address of the API, the model to ask, '' for the first
    it has, and the key the server asks for, '' for none, sent as
    'Authorization: Bearer' with each question; a change finds the
    server again."""
    server = server.strip().rstrip('/')
    model, key = model.strip(), key.strip()
    if (server, model, key) == (self.__ai_server__,
                                self.__ai_named_model__, self.__ai_key__):
      return
    self.__ai_server__, self.__ai_named_model__ = server, model
    self.__ai_key__ = key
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
          files: Sequence[Tuple[str, str]] = (), path: str = '',
          tokens: int = 0, timeout: int = 0, limit: int = 0) -> bool:
    """
    Asks what goes between two texts, shown the files given before them,
    in a file at the path given; drops a question still waiting; tells
    whether it was asked, which it is not while no model is found.

    The model writes at most so many tokens, 0 for 'setMaxTokens', and
    the question may take so many milliseconds, 0 for 'TIMEOUT'. With a
    limit, in milliseconds, llama.cpp's server stops writing once it
    wrote that long and ended a line, and gives what it has: the line
    at the cursor comes in time on a slow machine. Other servers have
    no such limit; it is for the server CutiePy runs.
    """
    if not self.isReady():
      return False
    self._drop()
    model = self.__ai_model__
    body = {
        'model': model,
        'prompt': self.writePrompt(model, before, after, files, path),
        'max_tokens': tokens or self.__max_tokens__,
        'temperature': 0.1,
        'stream': False,
        'stop': list(self.findTemplate(model)[3]),
    }
    if limit:
      body['t_max_predict_ms'] = limit
    self._send('completion', tag, '/completions', body, (before, after),
               timeout)
    self.__reply_letters__ = len(body['prompt'])
    return True

  def poll(self) -> Optional[Answer]:
    """
    Looks whether the question waiting is answered: gives ('done', tag,
    text) or ('failed', tag, why) once, else None. Finds the server
    first, when it is time to.

    The tokens of the prompt the server tells, as 'usage', give
    'getLettersPerToken'. A question llama.cpp's server refuses as more
    than its context has room for gives ('retry', tag, why): the letters
    for each token are taken from its refusal, the server is not
    counted as down, and the question is to be asked again, shorter.
    """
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
    data = bytes(reply.readAll())
    letters = self.__reply_letters__
    self._drop()
    answer = None  # type: Optional[Dict[str, Any]]
    try:
      answer = json.loads(data.decode('utf-8'))
    except ValueError as refusal:
      if not failed:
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
    if failed:
      tokens = self.readOverflow(answer)
      if tokens:
        self.__letters_per_token__ = letters / tokens
        return 'retry', tag, ('the question had %d tokens, more than the '
                              'model has room for' % tokens)
    if not failed:
      try:
        text = answer['choices'][0]['text']
      except (KeyError, IndexError, TypeError):
        failed, why = True, 'the server gave no text: %r' % (answer,)
    if not failed:
      try:
        tokens = int(answer['usage']['prompt_tokens'])
      except (KeyError, TypeError, ValueError):
        tokens = 0
      if tokens > 0:
        self.__letters_per_token__ = letters / tokens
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
            texts: Optional[Tuple[str, str]], timeout: int = 0) -> None:
    """Sends a question: a GET without a body, else a POST of JSON,
    given so many milliseconds, 0 for 'TIMEOUT'."""
    request = QNetworkRequest(QUrl(self.__ai_server__ + path))
    request.setTransferTimeout(timeout or self.TIMEOUT)
    if self.__ai_key__:
      request.setRawHeader(QByteArray(b'Authorization'), QByteArray(
          ('Bearer %s' % self.__ai_key__).encode('ascii')))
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
