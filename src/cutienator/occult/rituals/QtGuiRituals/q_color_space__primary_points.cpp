//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qcolorspace.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qcolorspace.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetatype.h>

//  PrimaryPoints QColorSpace::PrimaryPoints::fromPrimaries(Primaries
//      primaries)
extern "C" Q_DECL_EXPORT
QColorSpace::PrimaryPoints *ritual_ZN11QColorSpace13PrimaryPoints13fromPrimariesENS_9PrimariesE(
    QColorSpace::Primaries primaries) {
  return new QColorSpace::PrimaryPoints(
      QColorSpace::PrimaryPoints::fromPrimaries(
          primaries));
}

//  bool QColorSpace::PrimaryPoints::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QColorSpace13PrimaryPoints7isValidEv(
    const QColorSpace::PrimaryPoints *self) {
  return self->isValid();
}

//  QColorSpace::PrimaryPoints::PrimaryPoints()
extern "C" Q_DECL_EXPORT
QColorSpace::PrimaryPoints *ritual_ZN11QColorSpace13PrimaryPointsC1Ev() {
  return new QColorSpace::PrimaryPoints();
}

//  QColorSpace::PrimaryPoints::PrimaryPoints(const
//      QColorSpace::PrimaryPoints &other)
extern "C" Q_DECL_EXPORT
QColorSpace::PrimaryPoints *ritual_ZN11QColorSpace13PrimaryPointsC1ERKS0_(
    const QColorSpace::PrimaryPoints *other) {
  return new QColorSpace::PrimaryPoints(*other);
}

//  QColorSpace::PrimaryPoints::~PrimaryPoints()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QColorSpace13PrimaryPointsD1Ev(
    QColorSpace::PrimaryPoints *self) {
  delete self;
}

//  reads the data member QPointF QColorSpace::PrimaryPoints::whitePoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_11QColorSpace13PrimaryPoints10whitePoint(
    QColorSpace::PrimaryPoints *self) {
  return &self->whitePoint;
}

//  writes the data member QPointF QColorSpace::PrimaryPoints::whitePoint
extern "C" Q_DECL_EXPORT
void ritual_set_11QColorSpace13PrimaryPoints10whitePoint(
    QColorSpace::PrimaryPoints *self,
    const QPointF *value) {
  self->whitePoint = *value;
}

//  reads the data member QPointF QColorSpace::PrimaryPoints::redPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_11QColorSpace13PrimaryPoints8redPoint(
    QColorSpace::PrimaryPoints *self) {
  return &self->redPoint;
}

//  writes the data member QPointF QColorSpace::PrimaryPoints::redPoint
extern "C" Q_DECL_EXPORT
void ritual_set_11QColorSpace13PrimaryPoints8redPoint(
    QColorSpace::PrimaryPoints *self,
    const QPointF *value) {
  self->redPoint = *value;
}

//  reads the data member QPointF QColorSpace::PrimaryPoints::greenPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_11QColorSpace13PrimaryPoints10greenPoint(
    QColorSpace::PrimaryPoints *self) {
  return &self->greenPoint;
}

//  writes the data member QPointF QColorSpace::PrimaryPoints::greenPoint
extern "C" Q_DECL_EXPORT
void ritual_set_11QColorSpace13PrimaryPoints10greenPoint(
    QColorSpace::PrimaryPoints *self,
    const QPointF *value) {
  self->greenPoint = *value;
}

//  reads the data member QPointF QColorSpace::PrimaryPoints::bluePoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_11QColorSpace13PrimaryPoints9bluePoint(
    QColorSpace::PrimaryPoints *self) {
  return &self->bluePoint;
}

//  writes the data member QPointF QColorSpace::PrimaryPoints::bluePoint
extern "C" Q_DECL_EXPORT
void ritual_set_11QColorSpace13PrimaryPoints9bluePoint(
    QColorSpace::PrimaryPoints *self,
    const QPointF *value) {
  self->bluePoint = *value;
}

//  the QMetaType of QColorSpace::PrimaryPoints, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorSpace_PrimaryPoints() {
  return new QMetaType(QMetaType::fromType<QColorSpace::PrimaryPoints>());
}
