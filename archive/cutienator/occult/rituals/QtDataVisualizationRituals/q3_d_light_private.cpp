//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dlight_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/q3dlight_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/q3dlight_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/engine/q3dlight.cpp, line 80, as _ZN15Q3DLightPrivateC1EP8Q3DLight
inline Q3DLightPrivate::Q3DLightPrivate(Q3DLight *q) :
    q_ptr(q),
    m_automaticLight(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/engine/q3dlight.cpp, line 86, as _ZN15Q3DLightPrivateD1Ev
inline Q3DLightPrivate::~Q3DLightPrivate()
{
}

//  from ../qtdatavis3d/src/datavisualization/engine/q3dlight.cpp, line 90, as _ZN15Q3DLightPrivate4syncER8Q3DLight
inline void Q3DLightPrivate::sync(Q3DLight &other)
{
    if (q_ptr->isDirty()) {
        other.setPosition(q_ptr->position());
        other.setAutoPosition(q_ptr->isAutoPosition());
        q_ptr->setDirty(false);
    }
}
//  -----------------------------------------------------------------------

//  Q3DLightPrivate::Q3DLightPrivate(Q3DLight *q)
extern "C" Q_DECL_EXPORT
Q3DLightPrivate *ritual_ZN15Q3DLightPrivateC1EP8Q3DLight(Q3DLight *q) {
  return new Q3DLightPrivate(q);
}

//  Q3DLightPrivate::~Q3DLightPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DLightPrivateD1Ev(Q3DLightPrivate *self) {
  delete self;
}

//  void Q3DLightPrivate::sync(Q3DLight &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DLightPrivate4syncER8Q3DLight(
    Q3DLightPrivate *self,
    Q3DLight *other) {
  self->sync(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Q3DLightPrivate::Q3DLightPrivate(const Q3DLightPrivate &other)
extern "C" Q_DECL_EXPORT
Q3DLightPrivate *ritual_ZN15Q3DLightPrivateC1ERKS_(
    const Q3DLightPrivate *other) {
  return new Q3DLightPrivate(*other);
}

//  reads the data member Q3DLight * Q3DLightPrivate::q_ptr
extern "C" Q_DECL_EXPORT
Q3DLight *ritual_get_15Q3DLightPrivate5q_ptr(Q3DLightPrivate *self) {
  return self->q_ptr;
}

//  writes the data member Q3DLight * Q3DLightPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DLightPrivate5q_ptr(
    Q3DLightPrivate *self,
    Q3DLight *value) {
  self->q_ptr = value;
}

//  reads the data member bool Q3DLightPrivate::m_automaticLight
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DLightPrivate16m_automaticLight(Q3DLightPrivate *self) {
  return self->m_automaticLight;
}

//  writes the data member bool Q3DLightPrivate::m_automaticLight
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DLightPrivate16m_automaticLight(
    Q3DLightPrivate *self,
    bool value) {
  self->m_automaticLight = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Q3DLightPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Q3DLightPrivate() {
  return new QMetaType(QMetaType::fromType<Q3DLightPrivate>());
}
