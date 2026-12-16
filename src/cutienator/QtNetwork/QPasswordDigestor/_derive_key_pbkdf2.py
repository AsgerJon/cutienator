"""
Qt's function 'QPasswordDigestor::deriveKeyPbkdf2', which belongs to no
class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals
from ...QtCore import QByteArray, QCryptographicHash


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QCryptographicHash.Algorithm, QByteArray, QByteArray, int, int)
  def deriveKeyPbkdf2(
      algorithm: QCryptographicHash.Algorithm,
      password: QByteArray,
      salt: QByteArray,
      iterations: int,
      dkLen: int,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QPasswordDigestor::deriveKeyPbkdf2(QCryptographicHash::Algorithm
    algorithm, const QByteArray &password, const QByteArray &salt, int
    iterations, quint64 dkLen)': a key made of a password by PBKDF2 of RFC
    8018, each bit of the key costs 'iterations' times the HMAC of the hash,
    so that guessing the password from the key is slow.

    Qt's own words:
    https://doc.qt.io/qt-6/qpassworddigestor.html#deriveKeyPbkdf2

    Parameters
    ----------

    algorithm : QCryptographicHash.Algorithm
      The hash. Passed on as its number.

    password : QByteArray
      The password as bytes: 'text.encode()' for a str.

    salt : QByteArray
      Bytes of your own choosing, kept with the key: the same password gives
      another key with each.

    iterations : int
      How many times the hash is taken.

    dkLen : int
      How many bytes of key.

    Returns
    -------

    QByteArray
      The key; empty where 'iterations' or 'dkLen' is below 1.
    """
    #  QByteArray QPasswordDigestor::deriveKeyPbkdf2(QCryptographicHash::
    #      Algorithm algorithm, const QByteArray &password, const
    #      QByteArray &salt, int iterations, quint64 dkLen)
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_cute_derive_key_pbkdf2',
        algorithm.value, CuteMixin._valueOf(password),
        CuteMixin._valueOf(salt), iterations, dkLen,
    )
    return QByteArray._cuteOwning(address)


deriveKeyPbkdf2 = _Function.deriveKeyPbkdf2
