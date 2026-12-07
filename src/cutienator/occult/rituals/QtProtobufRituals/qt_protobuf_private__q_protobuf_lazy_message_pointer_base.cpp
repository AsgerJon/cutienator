//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/qprotobuflazymessagepointer.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtProtobuf/qprotobuflazymessagepointer.h>

//  QtProtobufPrivate::QProtobufLazyMessagePointerBase::QProtobufLazyMessageP
//      ointerBase()
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::QProtobufLazyMessagePointerBase *ritual_ZN17QtProtobufPrivate31QProtobufLazyMessagePointerBaseC1Ev() {
  return new QtProtobufPrivate::QProtobufLazyMessagePointerBase();
}

//  QtProtobufPrivate::QProtobufLazyMessagePointerBase::QProtobufLazyMessageP
//      ointerBase(QProtobufMessage *ptr)
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::QProtobufLazyMessagePointerBase *ritual_ZN17QtProtobufPrivate31QProtobufLazyMessagePointerBaseC1EP16QProtobufMessage(
    QProtobufMessage *ptr) {
  return new QtProtobufPrivate::QProtobufLazyMessagePointerBase(ptr);
}

//  QtProtobufPrivate::QProtobufLazyMessagePointerBase::QProtobufLazyMessageP
//      ointerBase(QProtobufLazyMessagePointerBase &&other)
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::QProtobufLazyMessagePointerBase *ritual_ZN17QtProtobufPrivate31QProtobufLazyMessagePointerBaseC1EOS0_(
    QtProtobufPrivate::QProtobufLazyMessagePointerBase *other) {
  return new QtProtobufPrivate::QProtobufLazyMessagePointerBase(
      std::move(*other));
}

//  QProtobufLazyMessagePointerBase &QtProtobufPrivate::QProtobufLazyMessageP
//      ointerBase::operator=(QProtobufLazyMessagePointerBase &&other)
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::QProtobufLazyMessagePointerBase *ritual_ZN17QtProtobufPrivate31QProtobufLazyMessagePointerBaseaSEOS0_(
    QtProtobufPrivate::QProtobufLazyMessagePointerBase *self,
    QtProtobufPrivate::QProtobufLazyMessagePointerBase *other) {
  return &(self->operator=(std::move(*other)));
}

//  QProtobufMessage
//      *QtProtobufPrivate::QProtobufLazyMessagePointerBase::message() const
extern "C" Q_DECL_EXPORT
QProtobufMessage *ritual_ZNK17QtProtobufPrivate31QProtobufLazyMessagePointerBase7messageEv(
    const QtProtobufPrivate::QProtobufLazyMessagePointerBase *self) {
  return self->message();
}

//  void QtProtobufPrivate::QProtobufLazyMessagePointerBase::setMessage(QProt
//      obufMessage *msg) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QtProtobufPrivate31QProtobufLazyMessagePointerBase10setMessageEP16QProtobufMessage(
    const QtProtobufPrivate::QProtobufLazyMessagePointerBase *self,
    QProtobufMessage *msg) {
  self->setMessage(msg);
}

//  QtProtobufPrivate::QProtobufLazyMessagePointerBase::~QProtobufLazyMessage
//      PointerBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtProtobufPrivate31QProtobufLazyMessagePointerBaseD1Ev(
    QtProtobufPrivate::QProtobufLazyMessagePointerBase *self) {
  delete self;
}

//  void QtProtobufPrivate::QProtobufLazyMessagePointerBase::swap(QProtobufLa
//      zyMessagePointerBase &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtProtobufPrivate31QProtobufLazyMessagePointerBase4swapERS0_(
    QtProtobufPrivate::QProtobufLazyMessagePointerBase *self,
    QtProtobufPrivate::QProtobufLazyMessagePointerBase *other) {
  self->swap(*other);
}

//  bool QtProtobufPrivate::QProtobufLazyMessagePointerBase::operator bool()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QtProtobufPrivate31QProtobufLazyMessagePointerBasecvbEv(
    const QtProtobufPrivate::QProtobufLazyMessagePointerBase *self) {
  return self->operator bool();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QProtobufMessage *
//      QtProtobufPrivate::QProtobufLazyMessagePointerBase::m_ptr
extern "C" Q_DECL_EXPORT
QProtobufMessage *ritual_get_17QtProtobufPrivate31QProtobufLazyMessagePointerBase5m_ptr(
    QtProtobufPrivate::QProtobufLazyMessagePointerBase *self) {
  return self->m_ptr;
}

//  writes the data member QProtobufMessage *
//      QtProtobufPrivate::QProtobufLazyMessagePointerBase::m_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_17QtProtobufPrivate31QProtobufLazyMessagePointerBase5m_ptr(
    QtProtobufPrivate::QProtobufLazyMessagePointerBase *self,
    QProtobufMessage *value) {
  self->m_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtProtobufPrivate::QProtobufLazyMessagePointerBase, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtProtobufPrivate_QProtobufLazyMessagePointerBase() {
  return new QMetaType(QMetaType::fromType<QtProtobufPrivate::QProtobufLazyMessagePointerBase>());
}
