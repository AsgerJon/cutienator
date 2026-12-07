//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qvariant.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qvariant.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qvariant_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVariant::PrivateShared::PrivateShared()
extern "C" Q_DECL_EXPORT
QVariant::PrivateShared *ritual_ZN8QVariant13PrivateSharedC1Ev() {
  return new QVariant::PrivateShared();
}

//  int QVariant::PrivateShared::computeOffset(PrivateShared *ps, size_t
//      align)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QVariant13PrivateShared13computeOffsetEPS0_m(
    QVariant::PrivateShared *ps,
    size_t align) {
  return QVariant::PrivateShared::computeOffset(ps, align);
}

//  size_t QVariant::PrivateShared::computeAllocationSize(size_t size, size_t
//      align)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN8QVariant13PrivateShared21computeAllocationSizeEmm(
    size_t size,
    size_t align) {
  return QVariant::PrivateShared::computeAllocationSize(size, align);
}

//  PrivateShared *QVariant::PrivateShared::create(size_t size, size_t align)
extern "C" Q_DECL_EXPORT
QVariant::PrivateShared *ritual_ZN8QVariant13PrivateShared6createEmm(
    size_t size,
    size_t align) {
  return QVariant::PrivateShared::create(size, align);
}

//  void QVariant::PrivateShared::free(PrivateShared *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant13PrivateShared4freeEPS0_(
    QVariant::PrivateShared *p) {
  QVariant::PrivateShared::free(p);
}

//  const void *QVariant::PrivateShared::data() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK8QVariant13PrivateShared4dataEv(
    const QVariant::PrivateShared *self) {
  return self->data();
}

//  void *QVariant::PrivateShared::data()
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QVariant13PrivateShared4dataEv(
    QVariant::PrivateShared *self) {
  return self->data();
}

//  QVariant::PrivateShared::~PrivateShared()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant13PrivateSharedD1Ev(QVariant::PrivateShared *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  QVariant::PrivateShared::PrivateShared(const QVariant::PrivateShared
//      &other)
extern "C" Q_DECL_EXPORT
QVariant::PrivateShared *ritual_ZN8QVariant13PrivateSharedC1ERKS0_(
    const QVariant::PrivateShared *other) {
  return new QVariant::PrivateShared(*other);
}

//  reads the data member QAtomicInt QVariant::PrivateShared::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_8QVariant13PrivateShared3ref(
    QVariant::PrivateShared *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QVariant::PrivateShared::ref
extern "C" Q_DECL_EXPORT
void ritual_set_8QVariant13PrivateShared3ref(
    QVariant::PrivateShared *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member int QVariant::PrivateShared::offset
extern "C" Q_DECL_EXPORT
int ritual_get_8QVariant13PrivateShared6offset(
    QVariant::PrivateShared *self) {
  return self->offset;
}

//  writes the data member int QVariant::PrivateShared::offset
extern "C" Q_DECL_EXPORT
void ritual_set_8QVariant13PrivateShared6offset(
    QVariant::PrivateShared *self,
    int value) {
  self->offset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVariant::PrivateShared, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVariant_PrivateShared() {
  return new QMetaType(QMetaType::fromType<QVariant::PrivateShared>());
}
