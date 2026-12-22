"""
QSSGResourceId is the enumerating class of 'QSSGResourceId' of Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGResourceId in
#  'ssg/qssgrenderbasetypes.h', a folder of headers EnumGenerator
#  writes no file for.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum
from ..QtCore import QList


class QSSGResourceId(CuteNum, scoped=True, passing=True):
  """
  The id of a resource of a 3D scene of Qt Quick 3D, as a material.
  'QQuick3DExtensionHelpers.getResourceId' gives the one of an object of the
  program.

  Qt names one number, 'Invalid', which stands for no object. Every other
  is a member without a name. It is kept only for as long as the program
  has it, as Qt gives a new number for each new object.
  """

  Invalid = Kee[int](0)


#  The rituals of Qt's 'QList<QSSGResourceId>', which
#  'QList[QSSGResourceId]' is made of; see 'q_list_of_ids.cpp'.
QList.createSpecialization(
    QSSGResourceId, 'enum',
    make='ritual_cute_resource_id_list_make',
    add='ritual_cute_resource_id_list_add',
    size='ritual_cute_resource_id_list_size',
    at='ritual_cute_resource_id_list_at',
    drop='ritual_cute_resource_id_list_drop',
)
