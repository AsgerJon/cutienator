"""The sizes of whole numbers of C++, as Qt names them; see 'CuteNumber'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ._cute_number import CuteNumber

#  Each a class built on 'CuteNumber': the name Qt gives it, the name
#  Qt's meta-types give the type of C++, the letter of D-Bus, its bits,
#  and whether it has a sign. D-Bus has no signed number of one byte.
qint8 = CuteNumber.makeSized('qint8', 'signed char', None, 8, True)
quint8 = CuteNumber.makeSized('quint8', 'uchar', 'y', 8, False)
qint16 = CuteNumber.makeSized('qint16', 'short', 'n', 16, True)
quint16 = CuteNumber.makeSized('quint16', 'ushort', 'q', 16, False)
qint32 = CuteNumber.makeSized('qint32', 'int', 'i', 32, True)
quint32 = CuteNumber.makeSized('quint32', 'uint', 'u', 32, False)
qint64 = CuteNumber.makeSized('qint64', 'qlonglong', 'x', 64, True)
quint64 = CuteNumber.makeSized('quint64', 'qulonglong', 't', 64, False)
