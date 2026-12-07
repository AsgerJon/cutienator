//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtriangulator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtriangulator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Type QVertexIndexVector::type() const
extern "C" Q_DECL_EXPORT
QVertexIndexVector::Type ritual_ZNK18QVertexIndexVector4typeEv(
    const QVertexIndexVector *self) {
  return self->type();
}

//  void QVertexIndexVector::setDataUint(const QList<quint32> &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QVertexIndexVector11setDataUintERK5QListIjE(
    QVertexIndexVector *self,
    const QList<quint32> *data) {
  self->setDataUint(*data);
}

//  void QVertexIndexVector::setDataUshort(const QList<quint16> &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QVertexIndexVector13setDataUshortERK5QListItE(
    QVertexIndexVector *self,
    const QList<quint16> *data) {
  self->setDataUshort(*data);
}

//  const void *QVertexIndexVector::data() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK18QVertexIndexVector4dataEv(
    const QVertexIndexVector *self) {
  return self->data();
}

//  int QVertexIndexVector::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QVertexIndexVector4sizeEv(const QVertexIndexVector *self) {
  return self->size();
}

//  QVertexIndexVector::~QVertexIndexVector()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QVertexIndexVectorD1Ev(QVertexIndexVector *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QVertexIndexVector::QVertexIndexVector()
extern "C" Q_DECL_EXPORT
QVertexIndexVector *ritual_ZN18QVertexIndexVectorC1Ev() {
  return new QVertexIndexVector();
}

//  QVertexIndexVector::QVertexIndexVector(const QVertexIndexVector &other)
extern "C" Q_DECL_EXPORT
QVertexIndexVector *ritual_ZN18QVertexIndexVectorC1ERKS_(
    const QVertexIndexVector *other) {
  return new QVertexIndexVector(*other);
}

//  reads the data member Type QVertexIndexVector::t
extern "C" Q_DECL_EXPORT
QVertexIndexVector::Type ritual_get_18QVertexIndexVector1t(
    QVertexIndexVector *self) {
  return self->t;
}

//  writes the data member Type QVertexIndexVector::t
extern "C" Q_DECL_EXPORT
void ritual_set_18QVertexIndexVector1t(
    QVertexIndexVector *self,
    QVertexIndexVector::Type value) {
  self->t = value;
}

//  reads the data member QList<quint32> QVertexIndexVector::indices32
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_18QVertexIndexVector9indices32(
    QVertexIndexVector *self) {
  return &self->indices32;
}

//  writes the data member QList<quint32> QVertexIndexVector::indices32
extern "C" Q_DECL_EXPORT
void ritual_set_18QVertexIndexVector9indices32(
    QVertexIndexVector *self,
    const QList<unsigned int> *value) {
  self->indices32 = *value;
}

//  reads the data member QList<quint16> QVertexIndexVector::indices16
extern "C" Q_DECL_EXPORT
QList<unsigned short> *ritual_get_18QVertexIndexVector9indices16(
    QVertexIndexVector *self) {
  return &self->indices16;
}

//  writes the data member QList<quint16> QVertexIndexVector::indices16
extern "C" Q_DECL_EXPORT
void ritual_set_18QVertexIndexVector9indices16(
    QVertexIndexVector *self,
    const QList<unsigned short> *value) {
  self->indices16 = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVertexIndexVector, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVertexIndexVector() {
  return new QMetaType(QMetaType::fromType<QVertexIndexVector>());
}
