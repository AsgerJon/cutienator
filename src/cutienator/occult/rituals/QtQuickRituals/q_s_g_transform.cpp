//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgtransform_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>

//  void QSGTransform::setMatrix(const QMatrix4x4 &matrix)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSGTransform9setMatrixERK10QMatrix4x4(
    QSGTransform *self,
    const QMatrix4x4 *matrix) {
  self->setMatrix(*matrix);
}

//  QMatrix4x4 QSGTransform::matrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK12QSGTransform6matrixEv(const QSGTransform *self) {
  return new QMatrix4x4(self->matrix());
}

//  bool QSGTransform::isIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSGTransform10isIdentityEv(const QSGTransform *self) {
  return self->isIdentity();
}

//  bool QSGTransform::operator==(const QMatrix4x4 &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSGTransformeqERK10QMatrix4x4(
    const QSGTransform *self,
    const QMatrix4x4 *other) {
  return self->operator==(*other);
}

//  bool QSGTransform::operator!=(const QMatrix4x4 &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSGTransformneERK10QMatrix4x4(
    const QSGTransform *self,
    const QMatrix4x4 *other) {
  return self->operator!=(*other);
}

//  bool QSGTransform::operator==(const QSGTransform &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSGTransformeqERKS_(
    const QSGTransform *self,
    const QSGTransform *other) {
  return self->operator==(*other);
}

//  bool QSGTransform::operator!=(const QSGTransform &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSGTransformneERKS_(
    const QSGTransform *self,
    const QSGTransform *other) {
  return self->operator!=(*other);
}

//  int QSGTransform::compareTo(const QSGTransform &other) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QSGTransform9compareToERKS_(
    const QSGTransform *self,
    const QSGTransform *other) {
  return self->compareTo(*other);
}

//  const float *QSGTransform::invertedData() const
extern "C" Q_DECL_EXPORT
const float *ritual_ZNK12QSGTransform12invertedDataEv(
    const QSGTransform *self) {
  return self->invertedData();
}

//  QSGTransform::~QSGTransform()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSGTransformD1Ev(QSGTransform *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGTransform::QSGTransform()
extern "C" Q_DECL_EXPORT
QSGTransform *ritual_ZN12QSGTransformC1Ev() {
  return new QSGTransform();
}

//  QSGTransform::QSGTransform(const QSGTransform &other)
extern "C" Q_DECL_EXPORT
QSGTransform *ritual_ZN12QSGTransformC1ERKS_(const QSGTransform *other) {
  return new QSGTransform(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSharedPointer<QMatrix4x4>
//      QSGTransform::m_matrixPtr
extern "C" Q_DECL_EXPORT
QSharedPointer<QMatrix4x4> *ritual_get_12QSGTransform11m_matrixPtr(
    QSGTransform *self) {
  return new QSharedPointer<QMatrix4x4>(self->m_matrixPtr);
}

//  writes the data member QSharedPointer<QMatrix4x4>
//      QSGTransform::m_matrixPtr
extern "C" Q_DECL_EXPORT
void ritual_set_12QSGTransform11m_matrixPtr(
    QSGTransform *self,
    const QSharedPointer<QMatrix4x4> *value) {
  self->m_matrixPtr = value ? *value : QSharedPointer<QMatrix4x4>();
}

//  reads the data member QSharedPointer<QMatrix4x4>
//      QSGTransform::m_invertedPtr
extern "C" Q_DECL_EXPORT
QSharedPointer<QMatrix4x4> *ritual_get_12QSGTransform13m_invertedPtr(
    QSGTransform *self) {
  return new QSharedPointer<QMatrix4x4>(self->m_invertedPtr);
}

//  writes the data member QSharedPointer<QMatrix4x4>
//      QSGTransform::m_invertedPtr
extern "C" Q_DECL_EXPORT
void ritual_set_12QSGTransform13m_invertedPtr(
    QSGTransform *self,
    const QSharedPointer<QMatrix4x4> *value) {
  self->m_invertedPtr = value ? *value : QSharedPointer<QMatrix4x4>();
}

//  a QSharedPointer<QMatrix4x4> Python holds (get)
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_QSGTransform__qsp_QMatrix4x4(
    QSharedPointer<QMatrix4x4> *self) {
  return self->get();
}

//  a QSharedPointer<QMatrix4x4> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QMatrix4x4> *ritual_share_QSGTransform__qsp_QMatrix4x4(
    QMatrix4x4 *self) {
  return new QSharedPointer<QMatrix4x4>(self);
}

//  a QSharedPointer<QMatrix4x4> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSGTransform__qsp_QMatrix4x4(
    QSharedPointer<QMatrix4x4> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGTransform, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGTransform() {
  return new QMetaType(QMetaType::fromType<QSGTransform>());
}
