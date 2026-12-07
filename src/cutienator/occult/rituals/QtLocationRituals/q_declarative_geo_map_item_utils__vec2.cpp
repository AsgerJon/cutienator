//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativegeomapitemutils_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qdeclarativegeomapitemutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qdoublevector2d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QDeclarativeGeoMapItemUtils::vec2::vec2(const QDoubleVector2D &p)
extern "C" Q_DECL_EXPORT
QDeclarativeGeoMapItemUtils::vec2 *ritual_ZN27QDeclarativeGeoMapItemUtils4vec2C1ERK15QDoubleVector2D(
    const QDoubleVector2D *p) {
  return new QDeclarativeGeoMapItemUtils::vec2(*p);
}

//  QDeclarativeGeoMapItemUtils::vec2::vec2()
extern "C" Q_DECL_EXPORT
QDeclarativeGeoMapItemUtils::vec2 *ritual_ZN27QDeclarativeGeoMapItemUtils4vec2C1Ev() {
  return new QDeclarativeGeoMapItemUtils::vec2();
}

//  vec2 &QDeclarativeGeoMapItemUtils::vec2::operator=(const QPointF &p)
extern "C" Q_DECL_EXPORT
QDeclarativeGeoMapItemUtils::vec2 *ritual_ZN27QDeclarativeGeoMapItemUtils4vec2aSERK7QPointF(
    QDeclarativeGeoMapItemUtils::vec2 *self,
    const QPointF *p) {
  return &(self->operator=(*p));
}

//  vec2 &QDeclarativeGeoMapItemUtils::vec2::operator=(const QDoubleVector2D
//      &p)
extern "C" Q_DECL_EXPORT
QDeclarativeGeoMapItemUtils::vec2 *ritual_ZN27QDeclarativeGeoMapItemUtils4vec2aSERK15QDoubleVector2D(
    QDeclarativeGeoMapItemUtils::vec2 *self,
    const QDoubleVector2D *p) {
  return &(self->operator=(*p));
}

//  QDoubleVector2D QDeclarativeGeoMapItemUtils::vec2::toDoubleVector2D()
//      const
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_ZNK27QDeclarativeGeoMapItemUtils4vec216toDoubleVector2DEv(
    const QDeclarativeGeoMapItemUtils::vec2 *self) {
  return new QDoubleVector2D(self->toDoubleVector2D());
}

//  QDeclarativeGeoMapItemUtils::vec2::~vec2()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDeclarativeGeoMapItemUtils4vec2D1Ev(
    QDeclarativeGeoMapItemUtils::vec2 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QDeclarativeGeoMapItemUtils::vec2::vec2(const
//      QDeclarativeGeoMapItemUtils::vec2 &other)
extern "C" Q_DECL_EXPORT
QDeclarativeGeoMapItemUtils::vec2 *ritual_ZN27QDeclarativeGeoMapItemUtils4vec2C1ERKS0_(
    const QDeclarativeGeoMapItemUtils::vec2 *other) {
  return new QDeclarativeGeoMapItemUtils::vec2(*other);
}

//  reads the data member float QDeclarativeGeoMapItemUtils::vec2::x
extern "C" Q_DECL_EXPORT
float ritual_get_27QDeclarativeGeoMapItemUtils4vec21x(
    QDeclarativeGeoMapItemUtils::vec2 *self) {
  return self->x;
}

//  writes the data member float QDeclarativeGeoMapItemUtils::vec2::x
extern "C" Q_DECL_EXPORT
void ritual_set_27QDeclarativeGeoMapItemUtils4vec21x(
    QDeclarativeGeoMapItemUtils::vec2 *self,
    float value) {
  self->x = value;
}

//  reads the data member float QDeclarativeGeoMapItemUtils::vec2::y
extern "C" Q_DECL_EXPORT
float ritual_get_27QDeclarativeGeoMapItemUtils4vec21y(
    QDeclarativeGeoMapItemUtils::vec2 *self) {
  return self->y;
}

//  writes the data member float QDeclarativeGeoMapItemUtils::vec2::y
extern "C" Q_DECL_EXPORT
void ritual_set_27QDeclarativeGeoMapItemUtils4vec21y(
    QDeclarativeGeoMapItemUtils::vec2 *self,
    float value) {
  self->y = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDeclarativeGeoMapItemUtils::vec2, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDeclarativeGeoMapItemUtils_vec2() {
  return new QMetaType(QMetaType::fromType<QDeclarativeGeoMapItemUtils::vec2>());
}
