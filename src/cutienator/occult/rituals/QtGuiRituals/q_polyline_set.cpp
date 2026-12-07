//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtriangulator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtriangulator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPolylineSet::~QPolylineSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPolylineSetD1Ev(QPolylineSet *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QPolylineSet::QPolylineSet()
extern "C" Q_DECL_EXPORT
QPolylineSet *ritual_ZN12QPolylineSetC1Ev() {
  return new QPolylineSet();
}

//  QPolylineSet::QPolylineSet(const QPolylineSet &other)
extern "C" Q_DECL_EXPORT
QPolylineSet *ritual_ZN12QPolylineSetC1ERKS_(const QPolylineSet *other) {
  return new QPolylineSet(*other);
}

//  reads the data member QList<qreal> QPolylineSet::vertices
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_12QPolylineSet8vertices(QPolylineSet *self) {
  return &self->vertices;
}

//  writes the data member QList<qreal> QPolylineSet::vertices
extern "C" Q_DECL_EXPORT
void ritual_set_12QPolylineSet8vertices(
    QPolylineSet *self,
    const QList<double> *value) {
  self->vertices = *value;
}

//  reads the data member QVertexIndexVector QPolylineSet::indices
extern "C" Q_DECL_EXPORT
QVertexIndexVector *ritual_get_12QPolylineSet7indices(QPolylineSet *self) {
  return &self->indices;
}

//  writes the data member QVertexIndexVector QPolylineSet::indices
extern "C" Q_DECL_EXPORT
void ritual_set_12QPolylineSet7indices(
    QPolylineSet *self,
    const QVertexIndexVector *value) {
  self->indices = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPolylineSet, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPolylineSet() {
  return new QMetaType(QMetaType::fromType<QPolylineSet>());
}
