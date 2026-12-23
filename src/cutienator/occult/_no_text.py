"""
NoText is the text a function of a program gives Qt where it has none.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations


class NoText(str):
  """
  An empty 'str' that is handed to Qt as no text at all, in C++ a 'QString()'
  whose 'isNull()' is True, where any other 'str' is a text, also one with no
  letters. Qt tells the two apart in few places: a QTranslator that gives no
  text has no translation, and the next one is asked. See
  'Rituals.giveText' and 'QTranslator._handTranslation'.

  Written by hand on 2026-12-22 (the ledger's P216).
  """
