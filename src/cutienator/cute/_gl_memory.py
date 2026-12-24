"""
What the cute classes of OpenGL's functions have in common: how much GL
reads or writes at the memory a program hands one of their functions
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-18, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import array
import ctypes
from typing import TYPE_CHECKING

from ..occult import GlUgly, Rituals
from ._cute_mixin import CuteMixin

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

def _counts(ones: str, more: Dict[int, int]) -> Dict[int, int]:
  """The pnames of a table: those of one value, in hex, and the others."""
  out = dict.fromkeys((int(each, 16) for each in ones.split()), 1)
  out.update(more)
  return out


#  How many elements each pname takes, by the functions of GL taking it:
#  measured on Mesa's OpenGL 4.6 of the compatibility profile, every value
#  GL's headers name handed to the getter into marked memory (the ledger's
#  P180); the tables of the imaging part and of 'glClearBuffer' by GL's
#  specification. A count below 0 is the pname of a value of GL that says
#  the count. After each table, the most it has, for a pname it has not.
_TABLES = {
    'get': (_counts("""
0B01 0B05 0B08 0B09 0B10 0B11 0B13 0B20 0B21 0B23 0B24 0B25 0B26 0B30
0B31 0B32 0B33 0B41 0B42 0B43 0B44 0B45 0B46 0B50 0B51 0B52 0B54 0B55
0B56 0B57 0B60 0B61 0B62 0B63 0B64 0B65 0B71 0B72 0B73 0B74 0B90 0B91
0B92 0B93 0B94 0B95 0B96 0B97 0B98 0BA0 0BA1 0BA3 0BA4 0BA5 0BB0 0BB1
0BC0 0BC1 0BC2 0BD0 0BE0 0BE1 0BE2 0BF0 0BF1 0BF2 0C00 0C01 0C02 0C11
0C20 0C21 0C30 0C31 0C32 0C33 0C40 0C50 0C51 0C52 0C53 0C54 0C60 0C61
0C62 0C63 0CB0 0CB1 0CB2 0CB3 0CB4 0CB5 0CB6 0CB7 0CB8 0CB9 0CF0 0CF1
0CF2 0CF3 0CF4 0CF5 0D00 0D01 0D02 0D03 0D04 0D05 0D10 0D11 0D12 0D13
0D14 0D15 0D16 0D17 0D18 0D19 0D1A 0D1B 0D1C 0D1D 0D1E 0D1F 0D30 0D31
0D32 0D33 0D34 0D35 0D36 0D37 0D38 0D39 0D3B 0D50 0D51 0D52 0D53 0D54
0D55 0D56 0D57 0D58 0D59 0D5A 0D5B 0D70 0D80 0D90 0D91 0D92 0D93 0D94
0D95 0D96 0D97 0D98 0DB0 0DB1 0DB2 0DB3 0DB4 0DB5 0DB6 0DB7 0DB8 0DD1
0DE0 0DE1 0DF1 0DF2 0DF4 2A00 2A01 2A02 3000 3001 3002 3003 3004 3005
3006 3007 4000 4001 4002 4003 4004 4005 4006 4007 8009 8037 8038 803A
8068 8069 806A 806B 806C 806D 806E 806F 8073 8074 8075 8076 8077 8078
8079 807A 807B 807C 807D 807E 807F 8080 8081 8082 8083 8084 8085 8086
8087 8088 8089 808A 808B 808C 808D 809D 809E 809F 80A0 80A8 80A9 80AA
80AB 80C8 80C9 80CA 80CB 80E8 80E9 80EF 8126 8127 8128 8192 81A8 81A9
81F8 821B 821C 821D 821E 8221 8242 8243 8256 825A 825B 825C 825E 825F
8262 8263 8264 8265 8266 826C 826D 826E 82D9 82DA 82E5 82E8 82E9 82F9
82FA 82FB 8450 8453 8454 8455 8457 8458 845A 845B 845C 845E 84E0 84E1
84E2 84E8 84EF 84F5 84F6 84F8 84FD 84FF 8504 8505 8513 8514 851C 8558
8559 855A 85B5 8620 862E 862F 8640 8642 8643 864B 864F 86A2 8758 87FE
8800 8801 8802 8803 8804 8820 8824 8825 8826 8827 8828 8829 882A 882B
882C 883D 884F 8861 8869 886C 886D 8871 8872 8890 8894 8895 8896 8897
8898 8899 889A 889B 889C 889D 88ED 88EF 88FC 88FF 8904 8905 8910 8911
8919 891A 891B 891C 8920 896E 896F 8970 8971 8972 8973 8974 8975 8A28
8A2B 8A2C 8A2D 8A2E 8A2F 8A30 8A31 8A32 8A33 8A34 8B49 8B4A 8B4B 8B4C
8B4D 8B8B 8B8D 8B9A 8B9B 8C1C 8C1D 8C29 8C2A 8C2B 8C2C 8C2D 8C2E 8C36
8C37 8C80 8C89 8C8A 8C8B 8C8F 8CA0 8CA3 8CA4 8CA5 8CA6 8CA7 8CAA 8CDF
8D57 8D69 8D6B 8D9E 8DB9 8DBA 8DDF 8DE0 8DE1 8DE7 8DE8 8DF9 8DFA 8DFB
8DFC 8DFD 8E1B 8E1E 8E1F 8E23 8E24 8E25 8E28 8E4C 8E4F 8E51 8E59 8E5A
8E5B 8E5C 8E5D 8E5E 8E5F 8E60 8E61 8E62 8E63 8E64 8E65 8E66 8E67 8E68
8E69 8E6A 8E6B 8E6C 8E6D 8E6E 8E6F 8E70 8E71 8E72 8E7D 8E7E 8E7F 8E80
8E81 8E82 8E83 8E84 8E85 8E86 8E89 8E8A 8F36 8F37 8F38 8F39 8F43 8F9D
8F9E 8F9F 900A 9047 9048 9049 904A 904B 906D 90BC 90CA 90CB 90CC 90CD
90CE 90CF 90D3 90D6 90D7 90D8 90D9 90DA 90DB 90DC 90DD 90DE 90DF 90EB
90EF 90F3 9104 9105 910E 910F 9110 9111 9122 9123 9124 9125 9126 9127
9128 9129 912A 912B 912C 912D 912E 9143 9144 9145 9193 919F 91B0 91BB
91BC 91BD 9285 92BF 92C1 92CC 92CD 92CE 92CF 92D0 92D1 92D2 92D3 92D4
92D5 92D6 92D7 92D8 92DC 92DF 92E0 9315 9316 9317 9318 933D 933E 933F
9340 935C 935D 937F 9382 9538 9543 9554 9557 9596 9631 19262
""", {
        0x0B00: 4, 0x0B02: 3, 0x0B03: 4, 0x0B04: 4, 0x0B06: 4, 0x0B07: 4,
        0x0B12: 2, 0x0B22: 2, 0x0B40: 2, 0x0B53: 4, 0x0B66: 4, 0x0B70: 2,
        0x0B80: 4, 0x0BA2: 4, 0x0BA6: 16, 0x0BA7: 16, 0x0BA8: 16, 0x0C10: 4,
        0x0C22: 4, 0x0C23: 4, 0x0D3A: 2, 0x0DD0: 2, 0x0DD2: 4, 0x0DD3: 2,
        0x8005: 4, 0x8129: 3, 0x825D: 2, 0x8459: 4, 0x845F: 4, 0x846D: 2,
        0x846E: 2, 0x84E3: 16, 0x84E4: 16, 0x84E5: 16, 0x8641: 16,
        0x86A3: -0x86A2, 0x87FB: 4, 0x87FC: 4, 0x87FD: 4, 0x87FF: -0x87FE,
        0x8891: 2, 0x88B7: 16, 0x8C3C: 4, 0x8DF8: -0x8DF9, 0x8E73: 2,
        0x8E74: 4, 0x92BE: 8, 0x9381: 2, 0x9597: 4, 0x9598: 4, 0x9599: 2,
    }), 16),
    'geti': (_counts("""
0BE0 0BE1 0BE2 0C60 0C61 0C62 0C63 0DE0 0DE1 8009 8068 8069 806A 806F
8078 80C8 80C9 80CA 80CB 82D6 82D7 82D8 84F5 84F6 8513 8514 883D 8919
8A28 8A29 8A2A 8C1C 8C1D 8C2C 8C84 8C85 8C8F 8E52 8F3A 8F3B 8F3C 8F3D
8F3E 8F4F 900A 906E 90D3 90D4 90D5 9104 9105 91BE 91BF 92C1 92C2 92C3
9596
""", {
        0x0B70: 2, 0x0BA2: 4, 0x0BA8: 16, 0x0C10: 4, 0x0C23: 4, 0x84E5: 16,
        0x9597: 4, 0x9598: 4,
    }), 16),
    'fog': (_counts("""
0B61 0B62 0B63 0B64 0B65 8450
""", {
        0x0B66: 4,
    }), 4),
    'lightmodel': (_counts("""
0B51 0B52 81F8
""", {
        0x0B53: 4,
    }), 4),
    'pointparameter': (_counts("""
8126 8127 8128 8CA0
""", {
        0x8129: 3,
    }), 3),
    'patch': (_counts("""

""", {
        0x8E73: 2, 0x8E74: 4,
    }), 4),
    'attachment': (_counts("""
8210 8211 8212 8213 8214 8215 8216 8217 8CD0 8CD1 8CD2 8CD3 8CD4 8DA7
9630 9632
""", {}), 1),
    'bufferparameter': (_counts("""
821F 8220 8764 8765 88BB 88BC 911F 9120 9121
""", {}), 1),
    'framebuffer': (_counts("""
0C32 0C33 80A8 80A9 8B9A 8B9B 8BBB 9310 9311 9312 9313 9314 9342 9343
""", {}), 1),
    'interface': (_counts("""
92F5 92F6 92F7
""", {}), 1),
    'light': (_counts("""
1205 1206 1207 1208 1209
""", {
        0x1200: 4, 0x1201: 4, 0x1202: 4, 0x1203: 4, 0x1204: 3,
    }), 4),
    'material': (_counts("""
1601
""", {
        0x1200: 4, 0x1201: 4, 0x1202: 4, 0x1600: 4, 0x1603: 3,
    }), 4),
    'pipeline': (_counts("""
8259 8B30 8B31 8B83 8B84 8DD9 8E87 8E88 91B9
""", {}), 1),
    'program': (_counts("""
8257 8258 8741 887F 8916 8917 8918 8A35 8A36 8B80 8B82 8B83 8B84 8B85
8B86 8B87 8B89 8B8A 8C76 8C7F 8C83 8E75 8E76 8E77 8E78 8E79 91B1 92D9
""", {
        0x8267: 3,
    }), 3),
    'query': (_counts("""
8864 8865
""", {}), 1),
    'queryi': (_counts("""
8864 8865
""", {}), 1),
    'renderbuffer': (_counts("""
8CAB 8D42 8D43 8D44 8D50 8D51 8D52 8D53 8D54 8D55
""", {}), 1),
    'sampler': (_counts("""
2800 2801 2802 2803 8072 813A 813B 84FE 8501 884C 884D 884F 8A48 9366
""", {
        0x1004: 4,
    }), 4),
    'shader': (_counts("""
8B4F 8B80 8B81 8B84 8B88 91B1 9552
""", {}), 1),
    'stage': (_counts("""
8DE5 8DE6 8E47 8E48 8E49
""", {}), 1),
    'texenv': (_counts("""
0D1C 2200 8501 8571 8572 8573 8580 8581 8582 8583 8588 8589 858A 858B
8590 8591 8592 8593 8598 8599 859A 859B 8862
""", {
        0x2201: 4,
    }), 4),
    'texgen': (_counts("""
2500
""", {
        0x2501: 4, 0x2502: 4,
    }), 4),
    'texlevel': (_counts("""
1000 1001 1003 1005 805C 805D 805E 805F 8060 8061 8071 86A1 884A 88F1
8C10 8C11 8C12 8C13 8C14 8C15 8C16 8C2D 8C3F 9106 9107 919D 919E
""", {}), 1),
    'texparameter': (_counts("""
2800 2801 2802 2803 8066 8067 8072 813A 813B 813C 813D 8191 82DB 82DC
82DD 82DE 82DF 84FE 8501 884B 884C 884D 884F 8A48 8E42 8E43 8E44 8E45
90C7 90EA 912F 9366 9580
""", {
        0x1004: 4, 0x8E46: 4,
    }), 4),
    'vertexarray': (_counts("""
8895
""", {}), 1),
    'vertexarrayi': (_counts("""
82D7
""", {}), 1),
    'vertexattrib': (_counts("""
82D4 82D5 8622 8623 8624 8625 874E 886A 889F 88FD 88FE
""", {
        0x8626: 4,
    }), 4),
    'xfb': (_counts("""
8E23 8E24
""", {}), 1),
    'xfbi': (_counts("""
8C84 8C85
""", {}), 1),
    'clearbuffer': (_counts("""
1801 1802
""", {
        0x1800: 4,
    }), 4),
    'colortable': (_counts("""
80D8 80D9 80DA 80DB 80DC 80DD 80DE 80DF
""", {
        0x80D6: 4, 0x80D7: 4,
    }), 4),
    'convolution': (_counts("""
8013 8017 8018 8019 801A 801B
""", {
        0x8014: 4, 0x8015: 4, 0x8154: 4,
    }), 4),
    'histogram': (_counts("""
8026 8027 8028 8029 802A 802B 802C 802D 802F 8030
""", {}), 1),
}

_FORMATS = {
    0x1900: 1, 0x1901: 1, 0x1902: 1, 0x1903: 1, 0x1904: 1, 0x1905: 1,
    0x1906: 1, 0x1907: 3, 0x1908: 4, 0x1909: 1, 0x190A: 2, 0x8000: 4,
    0x80E0: 3, 0x80E1: 4, 0x8227: 2, 0x8228: 2, 0x84F9: 2, 0x8D94: 1,
    0x8D95: 1, 0x8D96: 1, 0x8D97: 1, 0x8D98: 3, 0x8D99: 4, 0x8D9A: 3,
    0x8D9B: 4, 0x8D9C: 1, 0x8D9D: 2,
}

_TYPES = {
    0x1400: 1, 0x1401: 1, 0x1402: 2, 0x1403: 2, 0x1404: 4, 0x1405: 4,
    0x1406: 4, 0x140A: 8, 0x140B: 2, 0x8D61: 2,
}

_PACKED = {
    0x8032: 1, 0x8033: 2, 0x8034: 2, 0x8035: 4, 0x8036: 4, 0x8362: 1,
    0x8363: 2, 0x8364: 2, 0x8365: 2, 0x8366: 2, 0x8367: 4, 0x8368: 4,
    0x84FA: 4, 0x8C3B: 4, 0x8C3E: 4, 0x8DAD: 8,
}

_INDICES = {
    0x1401: 1, 0x1403: 2, 0x1405: 4,
}

_LISTS = {
    0x1400: 1, 0x1401: 1, 0x1402: 2, 0x1403: 2, 0x1404: 4, 0x1405: 4,
    0x1406: 4, 0x1407: 2, 0x1408: 3, 0x1409: 4,
}

_MAPS = {
    0x0D90: 4, 0x0D91: 1, 0x0D92: 3, 0x0D93: 1, 0x0D94: 2, 0x0D95: 3,
    0x0D96: 4, 0x0D97: 3, 0x0D98: 4,
}

_UNIFORMS = {
    0x1404: 1, 0x1405: 1, 0x1406: 1, 0x140A: 1, 0x8B50: 2, 0x8B51: 3,
    0x8B52: 4, 0x8B53: 2, 0x8B54: 3, 0x8B55: 4, 0x8B56: 1, 0x8B57: 2,
    0x8B58: 3, 0x8B59: 4, 0x8B5A: 4, 0x8B5B: 9, 0x8B5C: 16, 0x8B5D: 1,
    0x8B5E: 1, 0x8B5F: 1, 0x8B60: 1, 0x8B61: 1, 0x8B62: 1, 0x8B63: 1,
    0x8B64: 1, 0x8B65: 6, 0x8B66: 8, 0x8B67: 6, 0x8B68: 12, 0x8B69: 8,
    0x8B6A: 12, 0x8DC0: 1, 0x8DC1: 1, 0x8DC2: 1, 0x8DC3: 1, 0x8DC4: 1,
    0x8DC5: 1, 0x8DC6: 2, 0x8DC7: 3, 0x8DC8: 4, 0x8DC9: 1, 0x8DCA: 1,
    0x8DCB: 1, 0x8DCC: 1, 0x8DCD: 1, 0x8DCE: 1, 0x8DCF: 1, 0x8DD0: 1,
    0x8DD1: 1, 0x8DD2: 1, 0x8DD3: 1, 0x8DD4: 1, 0x8DD5: 1, 0x8DD6: 1,
    0x8DD7: 1, 0x8DD8: 1, 0x8E56: 1, 0x8E57: 1, 0x8E58: 1, 0x8F46: 4,
    0x8F47: 9, 0x8F48: 16, 0x8F49: 6, 0x8F4A: 8, 0x8F4B: 6, 0x8F4C: 12,
    0x8F4D: 8, 0x8F4E: 12, 0x8FFC: 2, 0x8FFD: 3, 0x8FFE: 4, 0x9001: 1,
    0x9002: 1, 0x9003: 1, 0x900C: 1, 0x900D: 1, 0x900E: 1, 0x900F: 1,
    0x904C: 1, 0x904D: 1, 0x904E: 1, 0x904F: 1, 0x9050: 1, 0x9051: 1,
    0x9052: 1, 0x9053: 1, 0x9054: 1, 0x9055: 1, 0x9056: 1, 0x9057: 1,
    0x9058: 1, 0x9059: 1, 0x905A: 1, 0x905B: 1, 0x905C: 1, 0x905D: 1,
    0x905E: 1, 0x905F: 1, 0x9060: 1, 0x9061: 1, 0x9062: 1, 0x9063: 1,
    0x9064: 1, 0x9065: 1, 0x9066: 1, 0x9067: 1, 0x9068: 1, 0x9069: 1,
    0x906A: 1, 0x906B: 1, 0x906C: 1, 0x9108: 1, 0x9109: 1, 0x910A: 1,
    0x910B: 1, 0x910C: 1, 0x910D: 1, 0x92DB: 1,
}

_ACTIVE = {
    'uniformblock': (0x8A43, 0x8A42),
    'atomicbuffer': (0x92C6, 0x92C5),
    'subroutineuniform': (0x8E4B, 0x8E4A),
}

_ACTIVE_FUNCTIONS = {
    'uniformblock': 'glGetActiveUniformBlockiv',
    'atomicbuffer': 'glGetActiveAtomicCounterBufferiv',
    'subroutineuniform': 'glGetActiveSubroutineUniformiv',
}

#  The pnames of an extension GL may not have, for which an OpenGL without
#  it ends the program where it should refuse: Mesa's, asked for
#  'GL_DEVICE_NODE_MASK_EXT' of Windows alone (2026-12-18, 3 of 3).
_ELSEWHERE = {0x959A: b'GL_EXT_external_objects_win32'}


class GlMemory(CuteMixin):
  """
  The base of QOpenGLFunctions, with QOpenGLExtraFunctions on it, and of
  QAbstractOpenGLFunctions, with each of QOpenGLFunctions_1_0 to
  QOpenGLFunctions_4_5_Compatibility on it.

  A function of GL handed memory reads or writes there as far as a count,
  a 'pname' or a picture says, and never looks how much there is. Each
  function of these classes taking memory looks first, and raises
  ValueError where the memory holds less, before GL is called:

  - a count the name says ('glVertex3fv' reads 3 floats) or one handed
    over ('glUniform4fv' reads 4 floats 'count' times), through
    'CuteMixin._memoryHolds';
  - a 'pname' ('glGetIntegerv(GL_VIEWPORT, ...)' writes 4 ints): how many
    each pname the headers of GL name takes was measured on Mesa's OpenGL
    4.6 and is held here ('_glCount'); a pname not among them counts as the
    most its table has, and three are asked of GL at the call, as
    'GL_COMPRESSED_TEXTURE_FORMATS', as many as
    'GL_NUM_COMPRESSED_TEXTURE_FORMATS' says;
  - a picture ('glTexImage2D', 'glReadPixels'): its size by width, height,
    depth, format and type, with the rows as GL's pack or unpack state lays
    them out, asked of GL at the call ('_glPixelsFit');
  - where a buffer is bound for it, as a pixel unpack buffer for
    'glTexSubImage2D' or an element buffer for 'glDrawElements', GL takes
    what it is handed as an offset into that buffer: an int, or None for 0,
    is passed on, and memory is refused ('_glUnbound').

  An address handed over as an int is the program's word, as in C++, and is
  not looked at. Where GL keeps the address and reads there later, as
  'glVertexPointer' does as it draws, what it reads is not looked at.
  Written by hand on 2026-12-18 (the ledger's P180): GL read and wrote past
  the memory it was handed.

  Every function of GL needs a QOpenGLContext current on its thread, and an
  object that was made ready by 'initializeOpenGLFunctions' in it. Qt does
  not look, and ended the program. What stands for the C++ object looks
  before each call ('GlUgly'), and RuntimeError is raised, saying what is
  missing (2026-12-22, the ledger's P207). An object a context gives goes
  with that context, and raises RuntimeError from then on; see
  '_cuteOfContext'.
  """

  #  What stands for the C++ object, which looks whether GL can be called.
  __ugly_class__ = GlUgly

  def _callAs(self, qtClass: str, ritualName: str, *args: Any) -> Any:
    """
    As 'CuteMixin._callAs', by which the functions of QOpenGLFunctions run
    their rituals, by 'GlUgly.callAt', which looks whether GL can be
    called.
    """
    address = self._addressAs(qtClass)
    return self.__ugly_side__.callAt(address, ritualName, *args)

  @staticmethod
  def _textAt(address: Optional[int]) -> Optional[str]:
    """Gives the text OpenGL keeps at an address, as 'glGetString' gives one
    of its version; None for no address. Written by hand on 2026-12-24 (the
    ledger's P258): the function gave the address, a number."""
    if not address:
      return None
    return ctypes.string_at(address).decode('utf-8', 'replace')

  @classmethod
  def _cuteOfContext(cls, address: Optional[int], context: Any) -> Any:
    """
    Gives the cute object standing for an object of GL's functions that
    belongs to a QOpenGLContext, which removes it as it goes. It holds the
    cute object of the context, and is of no use once Qt has removed that.

    Parameters
    ----------

    address : Optional[int]
      What the ritual gave back: an address, or None.

    context : Any
      The cute QOpenGLContext it was asked of.

    Returns
    -------

    Any
      The cute object, or None where 'address' is None.
    """
    found = cls._cuteAt(address)
    if found is None:
      return None
    if not isinstance(found, cls):
      #  It was handed over before as an object of a class this one is built
      #  on, as a QOpenGLFunctions that is a QOpenGLExtraFunctions.
      found = cls._cuteAnew(address)
    if found.__held_inside__ is not context:
      found.__held_inside__ = context
      found.uglySide.setContext(context.uglySide)
    return found

  @staticmethod
  def _glInts(*pnames: int) -> list:
    """
    Asks GL, in the context current on this thread, for the first int of
    each of 'pnames' by 'glGetIntegerv', in one call to C++
    ('ritual_cute_gl_ints'); 0 where GL refuses one or there is no current
    context.

    Parameters
    ----------

    pnames : int
      What GL is asked for, as 'GL_UNPACK_ALIGNMENT'.

    Returns
    -------

    list
      One int for each.
    """
    asked = (ctypes.c_uint * len(pnames))(*pnames)
    answers = (ctypes.c_int * len(pnames))()
    Rituals.callFrom('QtGui', 'ritual_cute_gl_ints', len(pnames),
                     ctypes.addressof(asked), ctypes.addressof(answers))
    return list(answers)

  def _glCount(self, table: str, key: int) -> int:
    """
    The elements a function of GL reads or writes for the pname 'key': as
    measured, in the table 'table' ('get' for 'glGetIntegerv' and its like);
    the most the table has for a pname it has not; and, for the three
    whose count is another value of GL, that value, asked of GL. A pname
    of an extension the current context has not, on which an OpenGL ends
    the program, is refused ('_ELSEWHERE').

    Parameters
    ----------

    table : str
      The name of the table, as 'get' or 'light'.

    key : int
      The pname handed over.

    Returns
    -------

    int
      How many elements GL reads or writes.

    Raises
    ------

    ValueError
      The pname is of an extension the current context has not, and an
      OpenGL ends the program on it.
    """
    if key in _ELSEWHERE and table in ('get', 'geti'):
      from ..QtGui import QOpenGLContext
      context = QOpenGLContext.currentContext()
      extension = _ELSEWHERE[key]
      if context is not None and not context.hasExtension(extension):
        infoSpec = """GL is asked for 0x%04X, a value of its extension
        '%s', which the current context has not: Mesa's OpenGL ends the
        program there."""
        info = infoSpec % (key, extension.decode())
        raise ValueError(' '.join(info.split()))
    counts, most = _TABLES[table]
    try:
      count = counts[key]
    except (KeyError, TypeError):
      return most
    if count < 0:
      return max(self._glInts(-count)[0], 0)
    return count

  def _glUnbound(
      self,
      given: Tuple[Optional[int], Any],
      function: str,
      binding: int,
  ) -> bool:
    """
    Says whether the memory handed over is memory, to be looked at: where a
    buffer is bound for it, GL takes it as an offset into that buffer and
    looks at the range itself. An int, or None for 0, is then passed on,
    and memory of Python is refused, as its address is no offset.

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the call.

    function : str
      The name of the function of GL, for the words of an error.

    binding : int
      The binding of the buffer GL reads from, as
      'GL_PIXEL_UNPACK_BUFFER_BINDING'.

    Returns
    -------

    bool
      True where no buffer is bound and memory was handed over or None.

    Raises
    ------

    ValueError
      A buffer is bound, and memory of Python was handed over; or none is,
      and an offset was.
    """
    address, made = given
    if made is None and address is not None and not 0 <= address < 4096:
      return False
    bound = self._glInts(binding)[0]
    if made is None and address is not None:
      if bound:
        return False
      infoSpec = """'%s' was handed %d, an offset into a buffer, and no
      buffer is bound to 0x%X: GL would read there, where no program has
      memory. Bind the buffer first, or hand over the memory itself."""
      info = infoSpec % (function, address, binding)
      raise ValueError(' '.join(info.split()))
    return self._glFree(given, function, bound, binding)

  @staticmethod
  def _glFree(
      given: Tuple[Optional[int], Any],
      function: str,
      bound: int,
      binding: int,
  ) -> bool:
    """
    What '_glUnbound' says, from the buffer GL said is bound.

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the call.

    function : str
      The name of the function of GL, for the words of an error.

    bound : int
      The buffer GL said is bound, or 0 for none.

    binding : int
      Where GL was asked for it.

    Returns
    -------

    bool
      True where no buffer is bound.

    Raises
    ------

    ValueError
      A buffer is bound, and memory of Python was handed over.
    """
    if not bound:
      return True
    if given[1] is None:
      return False
    infoSpec = """A buffer is bound where Qt's '%s' reads or writes (its
    binding 0x%04X), so GL takes what it is handed as an offset into that
    buffer: hand it an int, or None for 0, not memory."""
    raise ValueError(' '.join((infoSpec % (function, binding)).split()))

  @staticmethod
  def _glPixelBits(format_: int, type_: int) -> int:
    """
    The bits of one pixel of a format and a type of GL; for a format or a
    type it does not know, the most there is (4 parts of 8 bytes).

    Parameters
    ----------

    format_ : int
      The format, as 'GL_RGBA'.

    type_ : int
      The type, as 'GL_UNSIGNED_BYTE'.

    Returns
    -------

    int
      The bits.
    """
    if type_ == 0x1A00:
      return 1
    packed = _PACKED.get(type_, 0)
    if packed:
      return 8 * packed
    return 8 * _TYPES.get(type_, 8) * _FORMATS.get(format_, 4)

  def _glPictureBytes(
      self,
      pack: bool,
      width: int,
      height: int,
      depth: int,
      format_: int,
      type_: int,
      images: bool,
      state: tuple,
  ) -> int:
    """
    The bytes GL reads or writes for a picture, from the first on: rows as
    the pack or unpack state lays them out (row length, alignment, rows and
    pixels skipped, and for a picture of three dimensions the height of
    each image and the images skipped).

    Parameters
    ----------

    pack : bool
      True where GL writes the picture (the pack state), False where it
      reads it (the unpack state).

    width : int
      Its width.

    height : int
      Its height.

    depth : int
      Its depth.

    format_ : int
      Its format.

    type_ : int
      Its type.

    images : bool
      Whether the function takes a picture of three dimensions, for which
      GL skips images too.

    state : tuple
      Row length, rows skipped, pixels skipped, alignment, image height
      and images skipped.

    Returns
    -------

    int
      The bytes.
    """
    rowLength, skipRows, skipPixels, alignment = state[:4]
    bits = self._glPixelBits(format_, type_)
    row = max(rowLength, 0) or width
    stride = -(-row * bits // (8 * max(alignment, 1))) * max(alignment, 1)
    need = (max(skipRows, 0) + height - 1) * stride
    need += -(-(max(skipPixels, 0) + width) * bits // 8)
    if images:
      imageHeight, skipImages = state[4:6]
      each = stride * (max(imageHeight, 0) or height)
      need += (max(skipImages, 0) + depth - 1) * each
    return need

  def _glPixelsFit(
      self,
      given: Tuple[Optional[int], Any],
      function: str,
      pack: bool,
      width: int,
      height: int,
      depth: int,
      format_: int,
      type_: int,
      images: bool = False,
      empty: bool = False,
      state: Optional[tuple] = None,
  ) -> None:
    """
    Looks whether the memory handed to a function of GL holds the picture
    it reads or writes there; none where a buffer is bound for it, as GL
    takes an offset then and looks itself ('_glUnbound').

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the call.

    function : str
      The name of the function of GL, for the words of an error.

    pack : bool
      True where GL writes the picture, False where it reads it.

    width : int
      Its width.

    height : int
      Its height.

    depth : int
      Its depth.

    format_ : int
      Its format.

    type_ : int
      Its type.

    images : bool
      Whether the function takes a picture of three dimensions.

    empty : bool
      Whether None is taken, as for 'glTexImage2D', where GL then makes
      room for the picture and reads nothing.

    state : Optional[tuple]
      The state to lay the rows out by, in the place of GL's, as
      'QOpenGLTexture.setData' hands GL the options it is given: row
      length, rows skipped, pixels skipped, alignment, image height and
      images skipped.

    Raises
    ------

    ValueError
      The memory holds less than the picture, or None is given where GL
      reads or writes, or memory is given where a buffer is bound.
    """
    address, made = given
    if made is None and (address is not None or empty):
      return
    if width <= 0 or height <= 0 or depth <= 0:
      return
    binding = 0x88ED if pack else 0x88EF
    if state is None:
      base = 0x0D00 if pack else 0x0CF0
      sizes = (0x806C, 0x806B) if pack else (0x806E, 0x806D)
      answers = self._glInts(binding, base + 2, base + 3, base + 4,
                             base + 5, *sizes)
      bound, state = answers[0], tuple(answers[1:])
    else:
      bound = self._glInts(binding)[0]
    if not self._glFree(given, function, bound, binding):
      return
    need = self._glPictureBytes(pack, width, height, depth, format_, type_,
                                images, state)
    self._memoryHolds(given, need, 1, function)

  def _glTexelFits(
      self,
      given: Tuple[Optional[int], Any],
      function: str,
      format_: int,
      type_: int,
      empty: bool = False,
  ) -> None:
    """
    Looks whether the memory holds one element of a format and a type, as
    'glClearTexImage' reads.

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the call.

    function : str
      The name of the function of GL, for the words of an error.

    format_ : int
      The format.

    type_ : int
      The type.

    empty : bool
      Whether None is taken (GL fills with zeros then).

    Raises
    ------

    ValueError
      The memory holds less than one element.
    """
    each = -(-self._glPixelBits(format_, type_) // 8)
    self._memoryHolds(given, 1, each, function, empty)

  def _glTextFits(
      self,
      given: Tuple[Optional[int], Any],
      length: Optional[int],
      function: str,
      empty: bool = False,
  ) -> None:
    """
    Looks whether the memory holds a text GL reads: 'length' bytes where it
    is 0 or more, and up to a zero byte where it is below 0 or None.

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the call.

    length : Optional[int]
      The length handed over, or None where the function takes none.

    function : str
      The name of the function of GL, for the words of an error.

    empty : bool
      Whether None is taken.

    Raises
    ------

    ValueError
      The memory holds fewer bytes, or no zero byte.
    """
    if length is not None and length >= 0:
      self._memoryHolds(given, length, 1, function, empty)
      return
    self._memoryHolds(given, 1, 1, function, empty)
    self._zeroWithin(given, 1, function)

  def _glTextsFit(
      self,
      given: Tuple[Optional[int], Any],
      count: int,
      lengths: Optional[Tuple[Optional[int], Any]],
      function: str,
  ) -> None:
    """
    Looks whether a list of texts holds 'count' of them, each a text and,
    where 'lengths' gives one of 0 or more, as long as that.

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the list of texts.

    count : int
      The count handed over.

    lengths : Optional[Tuple[Optional[int], Any]]
      What '_memoryOf' gave for the lengths, looked at already; None where
      the function takes none.

    function : str
      The name of the function of GL, for the words of an error.

    Raises
    ------

    ValueError
      The list holds fewer texts, one is None, or one is shorter than its
      length.
    """
    self._memoryHolds(given, count, ctypes.sizeof(ctypes.c_void_p),
                      function)
    address, made = given
    if count <= 0 or not isinstance(made, ctypes.Array):
      return
    if getattr(made, '_type_', None) is not ctypes.c_char_p:
      return
    told = None
    if lengths is not None and lengths[1] is not None:
      told = (ctypes.c_int * count).from_address(lengths[0])
    for index in range(count):
      text = made[index]
      if text is None:
        infoSpec = """Qt's '%s' reads the text at %d of the list, and None
        is there: hand it a text."""
        raise ValueError(' '.join((infoSpec % (function, index)).split()))
      if told is not None and told[index] > len(text):
        infoSpec = """Qt's '%s' reads %d bytes of the text at %d of the
        list, which holds %d: hand it a length no longer than its text,
        or -1 for all of it."""
        info = infoSpec % (function, told[index], index, len(text))
        raise ValueError(' '.join(info.split()))

  def _glUniformCount(self, program: int, location: int) -> int:
    """
    How many values 'glGetUniformfv' and its like write for the uniform at
    a location: its parts, by its type, asked of GL ('glGetActiveUniform'
    and 'glGetUniformLocation' of each uniform of the program); 0 where no
    uniform is there, as GL then writes nothing.

    Parameters
    ----------

    program : int
      The program.

    location : int
      The location.

    Returns
    -------

    int
      How many values.
    """
    if location < 0:
      return 0
    box = array.array('i', [0]) * 16
    self.glGetProgramiv(program, 0x8B86, box)
    count = box[0]
    self.glGetProgramiv(program, 0x8B87, box)
    room = max(box[0], 1) + 8
    for index in range(max(count, 0)):
      name = bytearray(room)
      length, size, type_ = self.glGetActiveUniform(program, index, room,
                                                    name)
      text = bytes(name[:max(length, 0)])
      if text.endswith(b'[0]'):
        text = text[:-3]
      base = self.glGetUniformLocation(program, text)
      if base < 0:
        continue
      places = [base]
      if size > 1 and base < location:
        places = [self.glGetUniformLocation(program, b'%s[%d]' % (text, n))
                  for n in range(size)]
      if location in places:
        return _UNIFORMS.get(type_, 16)
    return 0

  def _glActiveCount(
      self,
      kind: str,
      head: tuple,
      pname: int,
  ) -> int:
    """
    The ints 'glGetActiveUniformBlockiv', 'glGetActiveAtomicCounterBufferiv'
    and 'glGetActiveSubroutineUniformiv' write for a pname: 1, or for the
    list of indices each gives, as many as GL says there are.

    Parameters
    ----------

    kind : str
      'uniformblock', 'atomicbuffer' or 'subroutineuniform'.

    head : tuple
      The arguments before the pname.

    pname : int
      The pname handed over.

    Returns
    -------

    int
      How many ints.
    """
    asked, count = _ACTIVE[kind]
    if pname != asked:
      return 1
    box = array.array('i', [0]) * 16
    getattr(self, _ACTIVE_FUNCTIONS[kind])(*head, count, box)
    return max(box[0], 0)

  def _glLevelInts(self, target: int, level: int, *pnames: int) -> list:
    """
    Asks GL for ints of a level of the texture bound at a target, by
    'glGetTexLevelParameteriv', as its width.

    Parameters
    ----------

    target : int
      The target.

    level : int
      The level.

    pnames : int
      What GL is asked for.

    Returns
    -------

    list
      One int for each.
    """
    out = []
    for pname in pnames:
      box = array.array('i', [0]) * 4
      self.glGetTexLevelParameteriv(target, level, pname, box)
      out.append(box[0])
    return out

  def _glTexImageFits(
      self,
      given: Tuple[Optional[int], Any],
      function: str,
      target: int,
      level: int,
      format_: int,
      type_: int,
  ) -> None:
    """
    Looks whether the memory holds the picture 'glGetTexImage' writes: the
    level of the texture bound at the target, of the size GL says.

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the call.

    function : str
      The name of the function of GL, for the words of an error.

    target : int
      The target.

    level : int
      The level.

    format_ : int
      The format written.

    type_ : int
      The type written.

    Raises
    ------

    ValueError
      The memory holds less than the picture, or None is given, or memory
      where a pixel pack buffer is bound.
    """
    address, made = given
    if made is None and address is not None:
      return
    width, height, depth = self._glLevelInts(
        target, level, 0x1000, 0x1001, 0x8071)
    self._glPixelsFit(given, function, True, width, max(height, 1),
                      max(depth, 1), format_, type_, True)

  def _glCompressedImageFits(
      self,
      given: Tuple[Optional[int], Any],
      function: str,
      target: int,
      level: int,
  ) -> None:
    """
    Looks whether the memory holds what 'glGetCompressedTexImage' writes:
    as many bytes as GL says the level of the texture holds.

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the call.

    function : str
      The name of the function of GL, for the words of an error.

    target : int
      The target.

    level : int
      The level.

    Raises
    ------

    ValueError
      The memory holds less, or None is given, or memory where a pixel
      pack buffer is bound.
    """
    if self._glUnbound(given, function, 0x88ED):
      size = self._glLevelInts(target, level, 0x86A0)[0]
      self._memoryHolds(given, size, 1, function)

  def _glFilterFits(
      self,
      given: Tuple[Optional[int], Any],
      function: str,
      kind: str,
      target: int,
      format_: int,
      type_: int,
  ) -> None:
    """
    Looks whether the memory holds what a getter of the imaging part of GL
    writes ('glGetColorTable', 'glGetConvolutionFilter', both parts of
    'glGetSeparableFilter', 'glGetHistogram', 'glGetMinmax'): a picture of
    the width and height GL says the table has.

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the call.

    function : str
      The name of the function of GL, for the words of an error.

    kind : str
      'colortable', 'convolution', 'row', 'column', 'histogram' or
      'minmax'.

    target : int
      The target.

    format_ : int
      The format written.

    type_ : int
      The type written.

    Raises
    ------

    ValueError
      The memory holds less than the picture, or None is given, or memory
      where a pixel pack buffer is bound.
    """
    address, made = given
    if made is None and address is not None:
      return
    width = height = 1
    box = array.array('i', [0]) * 4
    if kind == 'colortable':
      self.glGetColorTableParameteriv(target, 0x80D9, box)
      width = box[0]
    elif kind in ('convolution', 'row', 'column'):
      self.glGetConvolutionParameteriv(target, 0x8018, box)
      width = box[0]
      self.glGetConvolutionParameteriv(target, 0x8019, box)
      height = box[0] if kind == 'convolution' else 1
      if kind == 'column':
        width = box[0]
    elif kind == 'histogram':
      self.glGetHistogramParameteriv(target, 0x8026, box)
      width = box[0]
    else:
      width = 2
    self._glPixelsFit(given, function, True, width, max(height, 1), 1,
                      format_, type_)

  def _glMapCount(self, target: int, query: int) -> int:
    """
    The values 'glGetMapdv' and its like write for a map and a query: its
    points (order, or both orders, times the values of a point, asked of
    GL), its order or orders, or its domain.

    Parameters
    ----------

    target : int
      The map, as 'GL_MAP1_VERTEX_3'.

    query : int
      'GL_COEFF', 'GL_ORDER' or 'GL_DOMAIN'.

    Returns
    -------

    int
      How many values; 4 for a map or a query GL has not.
    """
    each = _MAPS.get(target & ~0x20)
    if each is None or query not in (0x0A00, 0x0A01, 0x0A02):
      return 4
    sides = 2 if target & 0x20 else 1
    if query == 0x0A01:
      return sides
    if query == 0x0A02:
      return 2 * sides
    box = array.array('i', [0]) * 4
    self.glGetMapiv(target, 0x0A01, box)
    return max(box[0], 0) * (max(box[1], 0) if sides == 2 else 1) * each

  @staticmethod
  def _glMapPoints(
      target: int,
      ustride: int,
      uorder: int,
      vstride: int = 0,
      vorder: int = 1,
  ) -> int:
    """
    The values 'glMap1f' and 'glMap2f' and their like read: the last point
    of the orders and strides handed over, and its values; none where GL
    refuses the map, an order below 1 or a stride below a point.

    Parameters
    ----------

    target : int
      The map, as 'GL_MAP1_VERTEX_3'.

    ustride : int
      The stride of the first side.

    uorder : int
      The order of the first side.

    vstride : int
      The stride of the second side, of a map of two.

    vorder : int
      The order of the second side, of a map of two.

    Returns
    -------

    int
      How many values.
    """
    each = _MAPS.get(target & ~0x20)
    if each is None or uorder < 1 or vorder < 1 or ustride < each:
      return 0
    if target & 0x20 and vstride < each:
      return 0
    return (uorder - 1) * ustride + (vorder - 1) * vstride + each

  def _glPixelMapCount(self, map_: int) -> int:
    """
    The values 'glGetPixelMapfv' and its like write for a map: its size,
    asked of GL; for a map GL has not, the most a map holds.

    Parameters
    ----------

    map_ : int
      The map, as 'GL_PIXEL_MAP_I_TO_R'.

    Returns
    -------

    int
      How many values.
    """
    if 0x0C70 <= map_ <= 0x0C79:
      return max(self._glInts(map_ + 0x40)[0], 0)
    return max(self._glInts(0x0D34)[0], 0)

  @staticmethod
  def _glIndexBytes(type_: int) -> int:
    """
    The bytes of an index of a type of GL ('glDrawElements'): 1, 2 or 4,
    and 4 for a type GL has not.

    Parameters
    ----------

    type_ : int
      The type, as 'GL_UNSIGNED_SHORT'.

    Returns
    -------

    int
      The bytes.
    """
    return _INDICES.get(type_, 4)

  @staticmethod
  def _glListBytes(type_: int) -> int:
    """
    The bytes of a name of a list of a type of GL ('glCallLists'), and 4 for
    a type GL has not.

    Parameters
    ----------

    type_ : int
      The type, as 'GL_UNSIGNED_INT' or 'GL_2_BYTES'.

    Returns
    -------

    int
      The bytes.
    """
    return _LISTS.get(type_, 4)

  @staticmethod
  def _glIndirectBytes(drawcount: int, stride: int, each: int) -> int:
    """
    The bytes 'glMultiDrawArraysIndirect' and
    'glMultiDrawElementsIndirect' read: 'drawcount' commands of 'each'
    bytes, 'stride' apart where it is not 0.

    Parameters
    ----------

    drawcount : int
      The count of commands.

    stride : int
      The bytes from one to the next, or 0 for one after the other.

    each : int
      The bytes of one command, 16 or 20.

    Returns
    -------

    int
      The bytes.
    """
    if drawcount <= 0:
      return 0
    return (drawcount - 1) * (stride or each) + each
