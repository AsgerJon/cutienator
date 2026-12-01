"""AiChat asks a language model on this machine a question in a
conversation, and reads its answer as it is written."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
from typing import TYPE_CHECKING

from cutienator.QtCore import QByteArray, QUrl
from cutienator.QtNetwork import QNetworkAccessManager, QNetworkReply
from cutienator.QtNetwork import QNetworkRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple

  Message = Dict[str, str]


class AiChat:
  """
  A conversation with a model of a server that speaks the API of OpenAI,
  as llama.cpp's server, LM Studio and Ollama do: 'ask' sends the
  messages so far to '/chat/completions', asking the answer as a stream
  of events, and 'poll' reads what came, through QtNetwork, never
  waiting: ('writing', text so far), ('done', text) or ('failed', why),
  or None while nothing new came. A server that answers whole, not as a
  stream, is read when it ends.

  'stop' drops the question; what was written of the answer stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readEvents(data: str) -> Tuple[List[str], bool, str]:
    """Gives the pieces of text in the events of a stream, whether the
    stream told its end, and what is left of a line cut off."""
    pieces, ended = [], False
    lines = data.split('\n')
    rest = lines.pop()
    for line in lines:
      line = line.strip()
      if not line.startswith('data:'):
        continue
      payload = line[len('data:'):].strip()
      if payload == '[DONE]':
        ended = True
        continue
      try:
        event = json.loads(payload)
        delta = event['choices'][0].get('delta') or {}
        piece = delta.get('content') or ''
      except (ValueError, KeyError, IndexError, TypeError, AttributeError):
        continue
      if piece:
        pieces.append(piece)
      if event['choices'][0].get('finish_reason'):
        ended = True
    return pieces, ended, rest

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  How long an answer may take, in milliseconds, and the most tokens
  #  it may have.
  TIMEOUT = 300000
  MAX_TOKENS = 2048

  #  Fallback Variables

  #  Private Variables
  __chat_manager__ = None
  __chat_reply__ = None
  __chat_text__ = ''
  __chat_rest__ = ''
  __chat_streamed__ = False
  __chat_raw__ = ''

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isWaiting(self) -> bool:
    """Tells whether an answer is being written."""
    return self.__chat_reply__ is not None

  def getText(self) -> str:
    """Gives what the model wrote of its last answer."""
    return self.__chat_text__

  def _getManager(self) -> QNetworkAccessManager:
    """Gives the manager of the network, made at first use."""
    if self.__chat_manager__ is None:
      self.__chat_manager__ = QNetworkAccessManager()
    return self.__chat_manager__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def ask(self, server: str, model: str, key: str,
          messages: List[Message]) -> None:
    """Asks a model of a server, with the key it wants, '' for none, to
    answer the messages, each a 'role', 'system', 'user' or 'assistant',
    and its 'content'; a question still waiting is dropped."""
    self.stop()
    body = {'model': model, 'messages': list(messages), 'stream': True,
            'temperature': 0.2, 'max_tokens': self.MAX_TOKENS}
    request = QNetworkRequest(QUrl(server.rstrip('/') + '/chat/completions'))
    request.setTransferTimeout(self.TIMEOUT)
    request.setRawHeader(QByteArray(b'Content-Type'),
                         QByteArray(b'application/json'))
    if key:
      request.setRawHeader(QByteArray(b'Authorization'), QByteArray(
          ('Bearer %s' % key).encode('ascii')))
    self.__chat_text__, self.__chat_rest__ = '', ''
    self.__chat_raw__ = ''
    self.__chat_streamed__ = False
    self.__chat_reply__ = self._getManager().post(
        request, QByteArray(json.dumps(body).encode('utf-8')))

  def poll(self) -> Optional[Tuple[str, str]]:
    """Reads what came of the answer, see the class."""
    reply = self.__chat_reply__
    if reply is None:
      return None
    data = bytes(reply.readAll()).decode('utf-8', 'replace')
    finished = reply.isFinished()
    if not data and not finished:
      return None
    self.__chat_raw__ += data
    pieces, _, rest = self.readEvents(self.__chat_rest__ + data)
    if pieces or 'data:' in data:
      self.__chat_streamed__ = True
    self.__chat_rest__ = rest
    self.__chat_text__ += ''.join(pieces)
    if not finished:
      return ('writing', self.__chat_text__) if pieces else None
    failed = reply.error() is not QNetworkReply.NetworkError.NoError
    why = reply.errorString()
    self._drop()
    if not self.__chat_streamed__:
      try:
        whole = json.loads(self.__chat_raw__)
        self.__chat_text__ = whole['choices'][0]['message']['content']
      except (ValueError, KeyError, IndexError, TypeError):
        if not failed:
          failed, why = True, 'the server gave no answer: %r' % (
              self.__chat_raw__[:200],)
    if failed and not self.__chat_text__:
      return 'failed', why
    return 'done', self.__chat_text__

  def stop(self) -> None:
    """Drops the question waiting; what was written stays."""
    self._drop()

  def _drop(self) -> None:
    """Lets go of the reply."""
    reply = self.__chat_reply__
    self.__chat_reply__ = None
    if reply is not None:
      if not reply.isFinished():
        reply.abort()
      reply.deleteLater()
