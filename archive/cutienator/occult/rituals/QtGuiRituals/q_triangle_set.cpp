//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtriangulator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtriangulator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTriangleSet::~QTriangleSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTriangleSetD1Ev(QTriangleSet *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QTriangleSet::QTriangleSet()
extern "C" Q_DECL_EXPORT
QTriangleSet *ritual_ZN12QTriangleSetC1Ev() {
  return new QTriangleSet();
}

//  QTriangleSet::QTriangleSet(const QTriangleSet &other)
extern "C" Q_DECL_EXPORT
QTriangleSet *ritual_ZN12QTriangleSetC1ERKS_(const QTriangleSet *other) {
  return new QTriangleSet(*other);
}

//  reads the data member QList<qreal> QTriangleSet::vertices
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_12QTriangleSet8vertices(QTriangleSet *self) {
  return &self->vertices;
}

//  writes the data member QList<qreal> QTriangleSet::vertices
extern "C" Q_DECL_EXPORT
void ritual_set_12QTriangleSet8vertices(
    QTriangleSet *self,
    const QList<double> *value) {
  self->vertices = *value;
}

//  reads the data member QVertexIndexVector QTriangleSet::indices
extern "C" Q_DECL_EXPORT
QVertexIndexVector *ritual_get_12QTriangleSet7indices(QTriangleSet *self) {
  return &self->indices;
}

//  writes the data member QVertexIndexVector QTriangleSet::indices
extern "C" Q_DECL_EXPORT
void ritual_set_12QTriangleSet7indices(
    QTriangleSet *self,
    const QVertexIndexVector *value) {
  self->indices = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTriangleSet, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTriangleSet() {
  return new QMetaType(QMetaType::fromType<QTriangleSet>());
}
