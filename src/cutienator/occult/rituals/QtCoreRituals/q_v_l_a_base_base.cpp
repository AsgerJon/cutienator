//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qvarlengtharray.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qvarlengtharray.h>

//  QVLABaseBase::QVLABaseBase()
extern "C" Q_DECL_EXPORT
QVLABaseBase *ritual_ZN12QVLABaseBaseC1Ev() {
  return new QVLABaseBase();
}

//  QVLABaseBase::~QVLABaseBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVLABaseBaseD1Ev(QVLABaseBase *self) {
  delete self;
}

//  QVLABaseBase::QVLABaseBase(const QVLABaseBase &a0)
extern "C" Q_DECL_EXPORT
QVLABaseBase *ritual_ZN12QVLABaseBaseC1ERKS_(const QVLABaseBase *a0) {
  return new QVLABaseBase(*a0);
}

//  QVLABaseBase::QVLABaseBase(QVLABaseBase &&a0)
extern "C" Q_DECL_EXPORT
QVLABaseBase *ritual_ZN12QVLABaseBaseC1EOS_(QVLABaseBase *a0) {
  return new QVLABaseBase(std::move(*a0));
}

//  QVLABaseBase &QVLABaseBase::operator=(const QVLABaseBase &a0)
extern "C" Q_DECL_EXPORT
QVLABaseBase *ritual_ZN12QVLABaseBaseaSERKS_(
    QVLABaseBase *self,
    const QVLABaseBase *a0) {
  return &(self->operator=(*a0));
}

//  QVLABaseBase &QVLABaseBase::operator=(QVLABaseBase &&a0)
extern "C" Q_DECL_EXPORT
QVLABaseBase *ritual_ZN12QVLABaseBaseaSEOS_(
    QVLABaseBase *self,
    QVLABaseBase *a0) {
  return &(self->operator=(std::move(*a0)));
}

//  void QVLABaseBase::verify(qsizetype pos, qsizetype n) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12QVLABaseBase6verifyExx(
    const QVLABaseBase *self,
    qsizetype pos,
    qsizetype n) {
  self->verify(pos, n);
}

//  size_type QVLABaseBase::capacity() const
extern "C" Q_DECL_EXPORT
QVLABaseBase::size_type ritual_ZNK12QVLABaseBase8capacityEv(
    const QVLABaseBase *self) {
  return self->capacity();
}

//  size_type QVLABaseBase::size() const
extern "C" Q_DECL_EXPORT
QVLABaseBase::size_type ritual_ZNK12QVLABaseBase4sizeEv(
    const QVLABaseBase *self) {
  return self->size();
}

//  bool QVLABaseBase::empty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QVLABaseBase5emptyEv(const QVLABaseBase *self) {
  return self->empty();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qsizetype QVLABaseBase::a
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_12QVLABaseBase1a(QVLABaseBase *self) {
  return self->a;
}

//  writes the data member qsizetype QVLABaseBase::a
extern "C" Q_DECL_EXPORT
void ritual_set_12QVLABaseBase1a(QVLABaseBase *self, qsizetype value) {
  self->a = value;
}

//  reads the data member qsizetype QVLABaseBase::s
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_12QVLABaseBase1s(QVLABaseBase *self) {
  return self->s;
}

//  writes the data member qsizetype QVLABaseBase::s
extern "C" Q_DECL_EXPORT
void ritual_set_12QVLABaseBase1s(QVLABaseBase *self, qsizetype value) {
  self->s = value;
}

//  reads the data member void * QVLABaseBase::ptr
extern "C" Q_DECL_EXPORT
void *ritual_get_12QVLABaseBase3ptr(QVLABaseBase *self) {
  return self->ptr;
}

//  writes the data member void * QVLABaseBase::ptr
extern "C" Q_DECL_EXPORT
void ritual_set_12QVLABaseBase3ptr(QVLABaseBase *self, void *value) {
  self->ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVLABaseBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVLABaseBase() {
  return new QMetaType(QMetaType::fromType<QVLABaseBase>());
}
