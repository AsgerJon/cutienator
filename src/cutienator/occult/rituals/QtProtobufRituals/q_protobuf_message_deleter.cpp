//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/qprotobufmessage.h, Qt 6.12.0. Changes made here are lost.
#include <QtProtobuf/qprotobufmessage.h>

//  void QProtobufMessageDeleter::operator()(QProtobufMessage *ptr) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK23QProtobufMessageDeleterclEP16QProtobufMessage(
    const QProtobufMessageDeleter *self,
    QProtobufMessage *ptr) {
  self->operator()(ptr);
}

//  QProtobufMessageDeleter::~QProtobufMessageDeleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QProtobufMessageDeleterD1Ev(QProtobufMessageDeleter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QProtobufMessageDeleter::QProtobufMessageDeleter()
extern "C" Q_DECL_EXPORT
QProtobufMessageDeleter *ritual_ZN23QProtobufMessageDeleterC1Ev() {
  return new QProtobufMessageDeleter();
}

//  QProtobufMessageDeleter::QProtobufMessageDeleter(const
//      QProtobufMessageDeleter &other)
extern "C" Q_DECL_EXPORT
QProtobufMessageDeleter *ritual_ZN23QProtobufMessageDeleterC1ERKS_(
    const QProtobufMessageDeleter *other) {
  return new QProtobufMessageDeleter(*other);
}
