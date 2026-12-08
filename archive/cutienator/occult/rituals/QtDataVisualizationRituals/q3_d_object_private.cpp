//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dobject_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/q3dobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/q3dobject_p.h>
#include <QtDataVisualization/private/q3dscene_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/engine/q3dobject.cpp, line 121, as _ZN16Q3DObjectPrivateC1EP9Q3DObject
inline Q3DObjectPrivate::Q3DObjectPrivate(Q3DObject *q) :
    q_ptr(q),
    m_isDirty(true)
{
}

//  from ../qtdatavis3d/src/datavisualization/engine/q3dobject.cpp, line 127, as _ZN16Q3DObjectPrivateD1Ev
inline Q3DObjectPrivate::~Q3DObjectPrivate()
{

}
//  -----------------------------------------------------------------------

//  Q3DObjectPrivate::Q3DObjectPrivate(Q3DObject *q)
extern "C" Q_DECL_EXPORT
Q3DObjectPrivate *ritual_ZN16Q3DObjectPrivateC1EP9Q3DObject(Q3DObject *q) {
  return new Q3DObjectPrivate(q);
}

//  Q3DObjectPrivate::~Q3DObjectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16Q3DObjectPrivateD1Ev(Q3DObjectPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  Q3DObjectPrivate::Q3DObjectPrivate(const Q3DObjectPrivate &other)
extern "C" Q_DECL_EXPORT
Q3DObjectPrivate *ritual_ZN16Q3DObjectPrivateC1ERKS_(
    const Q3DObjectPrivate *other) {
  return new Q3DObjectPrivate(*other);
}

//  reads the data member Q3DObject * Q3DObjectPrivate::q_ptr
extern "C" Q_DECL_EXPORT
Q3DObject *ritual_get_16Q3DObjectPrivate5q_ptr(Q3DObjectPrivate *self) {
  return self->q_ptr;
}

//  writes the data member Q3DObject * Q3DObjectPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_16Q3DObjectPrivate5q_ptr(
    Q3DObjectPrivate *self,
    Q3DObject *value) {
  self->q_ptr = value;
}

//  reads the data member QVector3D Q3DObjectPrivate::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16Q3DObjectPrivate10m_position(
    Q3DObjectPrivate *self) {
  return &self->m_position;
}

//  writes the data member QVector3D Q3DObjectPrivate::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_16Q3DObjectPrivate10m_position(
    Q3DObjectPrivate *self,
    const QVector3D *value) {
  self->m_position = *value;
}

//  reads the data member bool Q3DObjectPrivate::m_isDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_16Q3DObjectPrivate9m_isDirty(Q3DObjectPrivate *self) {
  return self->m_isDirty;
}

//  writes the data member bool Q3DObjectPrivate::m_isDirty
extern "C" Q_DECL_EXPORT
void ritual_set_16Q3DObjectPrivate9m_isDirty(
    Q3DObjectPrivate *self,
    bool value) {
  self->m_isDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Q3DObjectPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Q3DObjectPrivate() {
  return new QMetaType(QMetaType::fromType<Q3DObjectPrivate>());
}
