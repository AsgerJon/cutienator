//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qobjectdefs.h>

//  QMetaMethodReturnArgument::~QMetaMethodReturnArgument()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QMetaMethodReturnArgumentD1Ev(
    QMetaMethodReturnArgument *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMetaMethodReturnArgument::QMetaMethodReturnArgument()
extern "C" Q_DECL_EXPORT
QMetaMethodReturnArgument *ritual_ZN25QMetaMethodReturnArgumentC1Ev() {
  return new QMetaMethodReturnArgument();
}

//  QMetaMethodReturnArgument::QMetaMethodReturnArgument(const
//      QMetaMethodReturnArgument &other)
extern "C" Q_DECL_EXPORT
QMetaMethodReturnArgument *ritual_ZN25QMetaMethodReturnArgumentC1ERKS_(
    const QMetaMethodReturnArgument *other) {
  return new QMetaMethodReturnArgument(*other);
}

//  reads the data member const QtPrivate::QMetaTypeInterface *
//      QMetaMethodReturnArgument::metaType
extern "C" Q_DECL_EXPORT
const QtPrivate::QMetaTypeInterface *ritual_get_25QMetaMethodReturnArgument8metaType(
    QMetaMethodReturnArgument *self) {
  return self->metaType;
}

//  writes the data member const QtPrivate::QMetaTypeInterface *
//      QMetaMethodReturnArgument::metaType
extern "C" Q_DECL_EXPORT
void ritual_set_25QMetaMethodReturnArgument8metaType(
    QMetaMethodReturnArgument *self,
    const QtPrivate::QMetaTypeInterface *value) {
  self->metaType = value;
}

//  reads the data member const char * QMetaMethodReturnArgument::name
extern "C" Q_DECL_EXPORT
const char *ritual_get_25QMetaMethodReturnArgument4name(
    QMetaMethodReturnArgument *self) {
  return self->name;
}

//  writes the data member const char * QMetaMethodReturnArgument::name
extern "C" Q_DECL_EXPORT
void ritual_set_25QMetaMethodReturnArgument4name(
    QMetaMethodReturnArgument *self,
    const char *value) {
  self->name = value;
}

//  reads the data member void * QMetaMethodReturnArgument::data
extern "C" Q_DECL_EXPORT
void *ritual_get_25QMetaMethodReturnArgument4data(
    QMetaMethodReturnArgument *self) {
  return self->data;
}

//  writes the data member void * QMetaMethodReturnArgument::data
extern "C" Q_DECL_EXPORT
void ritual_set_25QMetaMethodReturnArgument4data(
    QMetaMethodReturnArgument *self,
    void *value) {
  self->data = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaMethodReturnArgument, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaMethodReturnArgument() {
  return new QMetaType(QMetaType::fromType<QMetaMethodReturnArgument>());
}
