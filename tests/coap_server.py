"""
CoapServer is the other end of the tests of QtCoap: a small server of CoAP
over UDP that answers in the loop of the test itself.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
from typing import Any, Callable, Dict, List, Optional, Tuple

from cutienator.QtNetwork import QHostAddress, QUdpSocket

#  The types of a message, and the numbers of some options.
CON, NON, ACK, RST = range(4)
OBSERVE, URI_PATH, FORMAT, URI_QUERY = 6, 11, 12, 15
METHODS = {1: 'GET', 2: 'POST', 3: 'PUT', 4: 'DELETE'}


def code(whole: int, part: int) -> int:
  """The byte '2.05' is, of 2 and 5."""
  return whole << 5 | part


class CoapServer:
  """Answers on this machine by the function of a test."""

  def __init__(self, answer: Callable[[Dict[str, Any]], Any]) -> None:
    """
    Listens.

    Parameters
    ----------

    answer : Callable[[Dict[str, Any]], Any]
      Is handed what was asked, and gives the code, the options and the
      bytes of the answer, or None for none at all.
    """
    self.link = QUdpSocket()
    if not self.link.bind(QHostAddress('127.0.0.1'), 0):
      raise OSError(self.link.errorString())
    self.answer = answer
    self.seen = []  # type: List[Dict[str, Any]]
    self.number = 7000
    self.link.readyRead.connect(self.hear)

  def url(self, path: str) -> str:
    """Where something is."""
    return 'coap://127.0.0.1:%d/%s' % (self.link.localPort(), path)

  @staticmethod
  def read(data: bytes) -> Dict[str, Any]:
    """Takes a message apart."""
    head, kind, identity = struct.unpack('>BBH', data[:4])
    size = head & 15
    asked = dict(type=head >> 4 & 3, code=kind, id=identity,
                 token=data[4:4 + size], options=[], data=b'')
    asked['method'] = METHODS.get(kind, str(kind))
    at, option = 4 + size, 0
    while at < len(data):
      if data[at] == 0xff:
        asked['data'] = data[at + 1:]
        break
      parts, at = [data[at] >> 4, data[at] & 15], at + 1
      for place, part in enumerate(parts):
        if part == 13:
          parts[place], at = data[at] + 13, at + 1
        elif part == 14:
          parts[place] = struct.unpack('>H', data[at:at + 2])[0] + 269
          at += 2
      option += parts[0]
      asked['options'].append((option, data[at:at + parts[1]]))
      at += parts[1]
    asked['path'] = '/'.join(
        value.decode() for name, value in asked['options']
        if name == URI_PATH)
    return asked

  @staticmethod
  def write(kind: int, what: int, identity: int, token: bytes,
            options: List[Tuple[int, bytes]], data: bytes) -> bytes:
    """Puts a message together."""
    out = bytearray(struct.pack(
        '>BBH', 0x40 | kind << 4 | len(token), what, identity))
    out += token
    before = 0
    for name, value in sorted(options, key=lambda one: one[0]):
      step, before = name - before, name
      extra = b''
      if step > 12:
        extra, step = bytes([step - 13]), 13
      size = len(value)
      more = b''
      if size > 12:
        more, size = bytes([size - 13]), 13
      out += bytes([step << 4 | size]) + extra + more + value
    return bytes(out + (b'\xff' + data if data else b''))

  def hear(self) -> None:
    """Answers all that came."""
    while self.link.hasPendingDatagrams():
      packet = self.link.receiveDatagram()
      asked = self.read(bytes(packet.data()))
      asked['from'] = packet.senderAddress(), packet.senderPort()
      self.seen.append(asked)
      if asked['type'] in (ACK, RST) or not asked['code']:
        continue
      given = self.answer(asked)
      if given is not None:
        self.send(asked, *given)

  def send(self, asked: Dict[str, Any], what: int,
           options: Optional[List[Tuple[int, bytes]]] = None,
           data: bytes = b'', isLater: bool = False) -> None:
    """Sends an answer, at once with the receipt, or later by itself."""
    self.number += 1
    kind = NON if isLater or asked['type'] == NON else ACK
    identity = self.number if kind == NON else asked['id']
    self.link.writeDatagram(
        self.write(kind, what, identity, asked['token'], options or [],
                   data), *asked['from'])
