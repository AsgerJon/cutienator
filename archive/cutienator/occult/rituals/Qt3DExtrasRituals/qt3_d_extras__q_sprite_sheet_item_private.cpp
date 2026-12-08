//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qspritesheetitem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qspritesheetitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qspritesheetitem.h>
#include <Qt3DExtras/private/qspritesheetitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/defaults/qspritesheetitem.cpp, line 14, as _ZN10Qt3DExtras23QSpriteSheetItemPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QSpriteSheetItemPrivate::QSpriteSheetItemPrivate()
    : QNodePrivate()
    , m_x(0)
    , m_y(0)
    , m_width(0)
    , m_height(0)
{

}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  Qt3DExtras::QSpriteSheetItemPrivate::QSpriteSheetItemPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QSpriteSheetItemPrivate *ritual_ZN10Qt3DExtras23QSpriteSheetItemPrivateC1Ev() {
  return new Qt3DExtras::QSpriteSheetItemPrivate();
}

//  QSpriteSheetItem *Qt3DExtras::QSpriteSheetItemPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QSpriteSheetItem *ritual_ZN10Qt3DExtras23QSpriteSheetItemPrivate6q_funcEv(
    Qt3DExtras::QSpriteSheetItemPrivate *self) {
  return self->q_func();
}

//  const QSpriteSheetItem *Qt3DExtras::QSpriteSheetItemPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QSpriteSheetItem *ritual_ZNK10Qt3DExtras23QSpriteSheetItemPrivate6q_funcEv(
    const Qt3DExtras::QSpriteSheetItemPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_x
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras23QSpriteSheetItemPrivate3m_x(
    Qt3DExtras::QSpriteSheetItemPrivate *self) {
  return self->m_x;
}

//  writes the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_x
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QSpriteSheetItemPrivate3m_x(
    Qt3DExtras::QSpriteSheetItemPrivate *self,
    int value) {
  self->m_x = value;
}

//  reads the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_y
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras23QSpriteSheetItemPrivate3m_y(
    Qt3DExtras::QSpriteSheetItemPrivate *self) {
  return self->m_y;
}

//  writes the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_y
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QSpriteSheetItemPrivate3m_y(
    Qt3DExtras::QSpriteSheetItemPrivate *self,
    int value) {
  self->m_y = value;
}

//  reads the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_width
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras23QSpriteSheetItemPrivate7m_width(
    Qt3DExtras::QSpriteSheetItemPrivate *self) {
  return self->m_width;
}

//  writes the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QSpriteSheetItemPrivate7m_width(
    Qt3DExtras::QSpriteSheetItemPrivate *self,
    int value) {
  self->m_width = value;
}

//  reads the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_height
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras23QSpriteSheetItemPrivate8m_height(
    Qt3DExtras::QSpriteSheetItemPrivate *self) {
  return self->m_height;
}

//  writes the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QSpriteSheetItemPrivate8m_height(
    Qt3DExtras::QSpriteSheetItemPrivate *self,
    int value) {
  self->m_height = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QSpriteSheetItemPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QSpriteSheetItemPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QSpriteSheetItemPrivate>());
}
