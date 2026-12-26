"""
Broker is the other end of the tests of QtMqtt: a small broker of MQTT, of
the versions 3.1.1 and 5, that listens in the loop of the test itself.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
from typing import Any, Dict, List, Tuple

from cutienator.QtNetwork import QHostAddress, QTcpServer


def number(value: int) -> bytes:
  """A length as MQTT writes it: seven bits a byte."""
  out = bytearray()
  while True:
    value, low = value >> 7, value & 0x7f
    out.append(low | (0x80 if value else 0))
    if not value:
      return bytes(out)


def text(value: Any) -> bytes:
  """A text or bytes, with the length before."""
  data = value.encode() if isinstance(value, str) else bytes(value)
  return struct.pack('>H', len(data)) + data


def packet(head: int, body: bytes) -> bytes:
  """One whole packet."""
  return bytes([head]) + number(len(body)) + body


class Reader:
  """Reads the parts of a packet one after the other."""

  def __init__(self, data: bytes) -> None:
    """From the beginning."""
    self.data, self.at = data, 0

  def take(self, size: int) -> bytes:
    """So many bytes."""
    part = self.data[self.at:self.at + size]
    if len(part) < size:
      raise EOFError('the packet is shorter than it says')
    self.at += size
    return part

  def byte(self) -> int:
    """One."""
    return self.take(1)[0]

  def short(self) -> int:
    """Two, the high one first."""
    return struct.unpack('>H', self.take(2))[0]

  def text(self) -> bytes:
    """With its length before."""
    return self.take(self.short())

  def number(self) -> int:
    """A length, seven bits a byte."""
    value = shift = 0
    while True:
      each = self.byte()
      value |= (each & 0x7f) << shift
      shift += 7
      if not each & 0x80:
        return value

  def properties(self) -> bytes:
    """Those of version 5, as they are."""
    return self.take(self.number())

  def rest(self) -> bytes:
    """What is left."""
    return self.take(len(self.data) - self.at)


class Broker:
  """Listens on this machine, and notes every packet it is sent."""

  def __init__(self) -> None:
    """Accepts everybody."""
    self.server = QTcpServer()
    if not self.server.listen(QHostAddress('127.0.0.1')):
      raise OSError(self.server.errorString())
    self.server.newConnection.connect(self.welcome)
    #  What it answers a CONNECT with: the reason, and properties of 5.
    self.code, self.given = 0, b''
    #  By their names: each packet as a dict.
    self.seen = []  # type: List[Dict[str, Any]]
    self.links = []  # type: List[Any]
    self.held = {}  # type: Dict[int, Tuple[bytes, bytes, bytes]]

  @property
  def port(self) -> int:
    """Where."""
    return self.server.serverPort()

  def named(self, name: str) -> List[Dict[str, Any]]:
    """The packets of one name."""
    return [each for each in self.seen if each['name'] == name]

  def welcome(self) -> None:
    """Somebody is there."""
    link = self.server.nextPendingConnection()
    self.adopt(link, link.readyRead, lambda: bytes(link.readAll()),
               link.write)

  def adopt(self, link: Any, comes: Any, read: Any, write: Any) -> None:
    """Hears one end, by whatever it is joined."""
    state = {'link': link, 'data': b'', 'write': write, 'level': 4,
             'filters': []}  # type: Dict[str, Any]
    self.links.append(state)

    def hear(*args: Any) -> None:
      """Takes the whole packets out of what came."""
      state['data'] += bytes(args[0]) if args else read()
      while self.step(state):
        pass

    comes.connect(hear)
    state['hear'] = hear

  def step(self, state: Dict[str, Any]) -> bool:
    """Takes one packet, and says whether there was one."""
    data = state['data']
    if len(data) < 2:
      return False
    reader = Reader(data)
    try:
      head = reader.byte()
      body = Reader(reader.take(reader.number()))
    except (EOFError, IndexError):
      return False
    state['data'] = data[reader.at:]
    self.answer(state, head, body)
    return True

  def answer(self, state: Dict[str, Any], head: int, body: Reader) -> None:
    """Does what a broker does with it."""
    kind, isFive = head >> 4, state['level'] == 5
    note = {'flags': head & 15}  # type: Dict[str, Any]
    if kind == 1:
      note['protocol'], state['level'] = body.text(), body.byte()
      isFive, flags = state['level'] == 5, body.byte()
      note.update(level=state['level'], clean=bool(flags & 2),
                  alive=body.short())
      note['properties'] = body.properties() if isFive else b''
      note['id'] = body.text()
      if flags & 4:
        note['willProperties'] = body.properties() if isFive else b''
        note['will'] = (body.text(), body.text(), flags >> 3 & 3,
                        bool(flags & 32))
      note['user'] = body.text() if flags & 128 else None
      note['word'] = body.text() if flags & 64 else None
      self.note('connect', note)
      given = number(len(self.given)) + self.given if isFive else b''
      state['write'](packet(0x20, bytes([0, self.code]) + given))
    elif kind == 3:
      topic, quality = body.text(), head >> 1 & 3
      identity = body.short() if quality else 0
      given = body.properties() if isFive else b''
      note.update(topic=topic, id=identity, properties=given,
                  data=body.rest())
      self.note('publish', note)
      if quality == 1:
        state['write'](packet(0x40, struct.pack('>H', identity)))
      elif quality == 2:
        state['write'](packet(0x50, struct.pack('>H', identity)))
      self.spread(topic, given, note['data'])
    elif kind == 6:
      identity = body.short()
      self.note('release', dict(note, id=identity))
      state['write'](packet(0x70, struct.pack('>H', identity)))
    elif kind in (8, 10):
      identity = body.short()
      given = body.properties() if isFive else b''
      topic = body.text()
      wanted = body.byte() if kind == 8 else 0
      self.note('subscribe' if kind == 8 else 'unsubscribe', dict(
          note, id=identity, properties=given, topic=topic, wanted=wanted))
      if kind == 8:
        state['filters'].append(topic)
      elif topic in state['filters']:
        state['filters'].remove(topic)
      out = struct.pack('>H', identity) + (b'\0' if isFive else b'')
      out += bytes([wanted & 3]) if kind == 8 else (
          b'\0' if isFive else b'')
      state['write'](packet(0x90 if kind == 8 else 0xb0, out))
    elif kind == 12:
      self.note('ping', note)
      state['write'](packet(0xd0, b''))
    elif kind == 14:
      self.note('leave', note)
    elif kind == 15:
      note.update(code=body.byte(), properties=body.properties())
      self.note('prove', note)
    else:
      self.note('kind %d' % kind, note)

  def note(self, name: str, what: Dict[str, Any]) -> None:
    """Keeps it."""
    self.seen.append(dict(what, name=name))

  @staticmethod
  def fits(wanted: bytes, topic: bytes) -> bool:
    """Whether a topic is one of a filter, '+' and '#' in it."""
    one, other = wanted.split(b'/'), topic.split(b'/')
    for place, part in enumerate(one):
      if part == b'#':
        return True
      if place >= len(other) or part not in (b'+', other[place]):
        return False
    return len(one) == len(other)

  def spread(self, topic: bytes, given: bytes, data: bytes,
             flags: int = 0, identity: int = 0) -> None:
    """Sends it to each who wants it."""
    for state in self.links:
      if any(self.fits(each, topic) for each in state['filters']):
        body = text(topic)
        if flags & 6:
          body += struct.pack('>H', identity)
        if state['level'] == 5:
          body += number(len(given)) + given
        state['write'](packet(0x30 | flags, body + data))
