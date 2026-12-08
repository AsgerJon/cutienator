//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeocameratiles_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeocameratiles_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qdoublevector3d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QGeoCameraTilesPrivate::ClippedFootprint::ClippedFootprint()
extern "C" Q_DECL_EXPORT
QGeoCameraTilesPrivate::ClippedFootprint *ritual_ZN22QGeoCameraTilesPrivate16ClippedFootprintC1Ev() {
  return new QGeoCameraTilesPrivate::ClippedFootprint();
}

//  QGeoCameraTilesPrivate::ClippedFootprint::ClippedFootprint(const
//      PolygonVector &left_, const PolygonVector &mid_, const PolygonVector
//      &right_)
extern "C" Q_DECL_EXPORT
QGeoCameraTilesPrivate::ClippedFootprint *ritual_ZN22QGeoCameraTilesPrivate16ClippedFootprintC1ERK5QListI15QDoubleVector3DES5_S5_(
    const QList<QDoubleVector3D> *left_,
    const QList<QDoubleVector3D> *mid_,
    const QList<QDoubleVector3D> *right_) {
  return new QGeoCameraTilesPrivate::ClippedFootprint(
      *left_,
      *mid_,
      *right_);
}

//  QGeoCameraTilesPrivate::ClippedFootprint::~ClippedFootprint()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGeoCameraTilesPrivate16ClippedFootprintD1Ev(
    QGeoCameraTilesPrivate::ClippedFootprint *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoCameraTilesPrivate::ClippedFootprint::ClippedFootprint(const
//      QGeoCameraTilesPrivate::ClippedFootprint &other)
extern "C" Q_DECL_EXPORT
QGeoCameraTilesPrivate::ClippedFootprint *ritual_ZN22QGeoCameraTilesPrivate16ClippedFootprintC1ERKS0_(
    const QGeoCameraTilesPrivate::ClippedFootprint *other) {
  return new QGeoCameraTilesPrivate::ClippedFootprint(*other);
}

//  reads the data member PolygonVector
//      QGeoCameraTilesPrivate::ClippedFootprint::left
extern "C" Q_DECL_EXPORT
QList<QDoubleVector3D> *ritual_get_22QGeoCameraTilesPrivate16ClippedFootprint4left(
    QGeoCameraTilesPrivate::ClippedFootprint *self) {
  return &self->left;
}

//  writes the data member PolygonVector
//      QGeoCameraTilesPrivate::ClippedFootprint::left
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate16ClippedFootprint4left(
    QGeoCameraTilesPrivate::ClippedFootprint *self,
    const QList<QDoubleVector3D> *value) {
  self->left = *value;
}

//  reads the data member PolygonVector
//      QGeoCameraTilesPrivate::ClippedFootprint::mid
extern "C" Q_DECL_EXPORT
QList<QDoubleVector3D> *ritual_get_22QGeoCameraTilesPrivate16ClippedFootprint3mid(
    QGeoCameraTilesPrivate::ClippedFootprint *self) {
  return &self->mid;
}

//  writes the data member PolygonVector
//      QGeoCameraTilesPrivate::ClippedFootprint::mid
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate16ClippedFootprint3mid(
    QGeoCameraTilesPrivate::ClippedFootprint *self,
    const QList<QDoubleVector3D> *value) {
  self->mid = *value;
}

//  reads the data member PolygonVector
//      QGeoCameraTilesPrivate::ClippedFootprint::right
extern "C" Q_DECL_EXPORT
QList<QDoubleVector3D> *ritual_get_22QGeoCameraTilesPrivate16ClippedFootprint5right(
    QGeoCameraTilesPrivate::ClippedFootprint *self) {
  return &self->right;
}

//  writes the data member PolygonVector
//      QGeoCameraTilesPrivate::ClippedFootprint::right
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate16ClippedFootprint5right(
    QGeoCameraTilesPrivate::ClippedFootprint *self,
    const QList<QDoubleVector3D> *value) {
  self->right = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoCameraTilesPrivate::ClippedFootprint, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoCameraTilesPrivate_ClippedFootprint() {
  return new QMetaType(QMetaType::fromType<QGeoCameraTilesPrivate::ClippedFootprint>());
}
