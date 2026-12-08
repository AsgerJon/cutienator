//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquickvaluetypes_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuick/private/qt3dquick_global_p.h>
#include <Qt3DQuick/Qt3DQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuick/private/qt3dquickvaluetypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/QtQml>
#include <QtQml/qjsvalue.h>
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qmatrix4x4.h>

//  void Qt3DCore::Quick::QQuick3DVector3DValueType::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick25QQuick3DVector3DValueType20qt_qmlMarker_foreignEv(
    Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  self->qt_qmlMarker_foreign();
}

//  void Qt3DCore::Quick::QQuick3DVector3DValueType::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick25QQuick3DVector3DValueType21qt_qmlMarker_extendedEv(
    Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  self->qt_qmlMarker_extended();
}

//  QVariant Qt3DCore::Quick::QQuick3DVector3DValueType::create(const
//      QJSValue &params)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8Qt3DCore5Quick25QQuick3DVector3DValueType6createERK8QJSValue(
    const QJSValue *params) {
  return new QVariant(
      Qt3DCore::Quick::QQuick3DVector3DValueType::create(
          *params));
}

//  QString Qt3DCore::Quick::QQuick3DVector3DValueType::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType8toStringEv(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  return new QString(self->toString());
}

//  qreal Qt3DCore::Quick::QQuick3DVector3DValueType::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType1xEv(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  return self->x();
}

//  qreal Qt3DCore::Quick::QQuick3DVector3DValueType::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType1yEv(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  return self->y();
}

//  qreal Qt3DCore::Quick::QQuick3DVector3DValueType::z() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType1zEv(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  return self->z();
}

//  void Qt3DCore::Quick::QQuick3DVector3DValueType::setX(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick25QQuick3DVector3DValueType4setXEd(
    Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    qreal a0) {
  self->setX(a0);
}

//  void Qt3DCore::Quick::QQuick3DVector3DValueType::setY(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick25QQuick3DVector3DValueType4setYEd(
    Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    qreal a0) {
  self->setY(a0);
}

//  void Qt3DCore::Quick::QQuick3DVector3DValueType::setZ(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick25QQuick3DVector3DValueType4setZEd(
    Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    qreal a0) {
  self->setZ(a0);
}

//  QVector3D Qt3DCore::Quick::QQuick3DVector3DValueType::crossProduct(const
//      QVector3D &vec) const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType12crossProductERK9QVector3D(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    const QVector3D *vec) {
  return new QVector3D(self->crossProduct(*vec));
}

//  qreal Qt3DCore::Quick::QQuick3DVector3DValueType::dotProduct(const
//      QVector3D &vec) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType10dotProductERK9QVector3D(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    const QVector3D *vec) {
  return self->dotProduct(*vec);
}

//  QVector3D Qt3DCore::Quick::QQuick3DVector3DValueType::times(const
//      QMatrix4x4 &m) const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType5timesERK10QMatrix4x4(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    const QMatrix4x4 *m) {
  return new QVector3D(self->times(*m));
}

//  QVector3D Qt3DCore::Quick::QQuick3DVector3DValueType::times(const
//      QVector3D &vec) const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType5timesERK9QVector3D(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    const QVector3D *vec) {
  return new QVector3D(self->times(*vec));
}

//  QVector3D Qt3DCore::Quick::QQuick3DVector3DValueType::times(qreal scalar)
//      const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType5timesEd(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    qreal scalar) {
  return new QVector3D(self->times(scalar));
}

//  QVector3D Qt3DCore::Quick::QQuick3DVector3DValueType::plus(const
//      QVector3D &vec) const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType4plusERK9QVector3D(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    const QVector3D *vec) {
  return new QVector3D(self->plus(*vec));
}

//  QVector3D Qt3DCore::Quick::QQuick3DVector3DValueType::minus(const
//      QVector3D &vec) const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType5minusERK9QVector3D(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    const QVector3D *vec) {
  return new QVector3D(self->minus(*vec));
}

//  QVector3D Qt3DCore::Quick::QQuick3DVector3DValueType::normalized() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType10normalizedEv(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  return new QVector3D(self->normalized());
}

//  qreal Qt3DCore::Quick::QQuick3DVector3DValueType::length() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType6lengthEv(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  return self->length();
}

//  QVector2D Qt3DCore::Quick::QQuick3DVector3DValueType::toVector2d() const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType10toVector2dEv(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  return new QVector2D(self->toVector2d());
}

//  QVector4D Qt3DCore::Quick::QQuick3DVector3DValueType::toVector4d() const
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType10toVector4dEv(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  return new QVector4D(self->toVector4d());
}

//  bool Qt3DCore::Quick::QQuick3DVector3DValueType::fuzzyEquals(const
//      QVector3D &vec, qreal epsilon) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType11fuzzyEqualsERK9QVector3Dd(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    const QVector3D *vec,
    qreal epsilon) {
  return self->fuzzyEquals(*vec, epsilon);
}

//  bool Qt3DCore::Quick::QQuick3DVector3DValueType::fuzzyEquals(const
//      QVector3D &vec) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore5Quick25QQuick3DVector3DValueType11fuzzyEqualsERK9QVector3D(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    const QVector3D *vec) {
  return self->fuzzyEquals(*vec);
}

//  Qt3DCore::Quick::QQuick3DVector3DValueType::~QQuick3DVector3DValueType()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick25QQuick3DVector3DValueTypeD1Ev(
    Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::Quick::QQuick3DVector3DValueType::QQuick3DVector3DValueType()
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::QQuick3DVector3DValueType *ritual_ZN8Qt3DCore5Quick25QQuick3DVector3DValueTypeC1Ev() {
  return new Qt3DCore::Quick::QQuick3DVector3DValueType();
}

//  Qt3DCore::Quick::QQuick3DVector3DValueType::QQuick3DVector3DValueType(con
//      st Qt3DCore::Quick::QQuick3DVector3DValueType &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::QQuick3DVector3DValueType *ritual_ZN8Qt3DCore5Quick25QQuick3DVector3DValueTypeC1ERKS1_(
    const Qt3DCore::Quick::QQuick3DVector3DValueType *other) {
  return new Qt3DCore::Quick::QQuick3DVector3DValueType(*other);
}

//  reads the data member QVector3D
//      Qt3DCore::Quick::QQuick3DVector3DValueType::v
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore5Quick25QQuick3DVector3DValueType1v(
    Qt3DCore::Quick::QQuick3DVector3DValueType *self) {
  return &self->v;
}

//  writes the data member QVector3D
//      Qt3DCore::Quick::QQuick3DVector3DValueType::v
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Quick25QQuick3DVector3DValueType1v(
    Qt3DCore::Quick::QQuick3DVector3DValueType *self,
    const QVector3D *value) {
  self->v = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::Quick::QQuick3DVector3DValueType, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_Quick_QQuick3DVector3DValueType() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::Quick::QQuick3DVector3DValueType>());
}

//  the meta-object moc wrote for Qt3DCore::Quick::QQuick3DVector3DValueType,
//      which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DCore_Quick_QQuick3DVector3DValueType() {
  return &Qt3DCore::Quick::QQuick3DVector3DValueType::staticMetaObject;
}
