//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMetaCallEvent::Data::Data()
extern "C" Q_DECL_EXPORT
QMetaCallEvent::Data *ritual_ZN14QMetaCallEvent4DataC1Ev() {
  return new QMetaCallEvent::Data();
}

//  reads the data member void ** QMetaCallEvent::Data::args_
extern "C" Q_DECL_EXPORT
void **ritual_get_14QMetaCallEvent4Data5args_(QMetaCallEvent::Data *self) {
  return self->args_;
}

//  writes the data member void ** QMetaCallEvent::Data::args_
extern "C" Q_DECL_EXPORT
void ritual_set_14QMetaCallEvent4Data5args_(
    QMetaCallEvent::Data *self,
    void **value) {
  self->args_ = value;
}

//  reads the data member QObjectPrivate::StaticMetaCallFunction
//      QMetaCallEvent::Data::callFunction_
extern "C" Q_DECL_EXPORT
void *ritual_get_14QMetaCallEvent4Data13callFunction_(
    QMetaCallEvent::Data *self) {
  return reinterpret_cast<void *>(self->callFunction_);
}

//  writes the data member QObjectPrivate::StaticMetaCallFunction
//      QMetaCallEvent::Data::callFunction_
extern "C" Q_DECL_EXPORT
void ritual_set_14QMetaCallEvent4Data13callFunction_(
    QMetaCallEvent::Data *self,
    void *value) {
  self->callFunction_ = reinterpret_cast<QObjectPrivate::StaticMetaCallFunction>(value);
}

//  reads the data member int QMetaCallEvent::Data::nargs_
extern "C" Q_DECL_EXPORT
int ritual_get_14QMetaCallEvent4Data6nargs_(QMetaCallEvent::Data *self) {
  return self->nargs_;
}

//  writes the data member int QMetaCallEvent::Data::nargs_
extern "C" Q_DECL_EXPORT
void ritual_set_14QMetaCallEvent4Data6nargs_(
    QMetaCallEvent::Data *self,
    int value) {
  self->nargs_ = value;
}

//  reads the data member ushort QMetaCallEvent::Data::method_offset_
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QMetaCallEvent4Data14method_offset_(
    QMetaCallEvent::Data *self) {
  return self->method_offset_;
}

//  writes the data member ushort QMetaCallEvent::Data::method_offset_
extern "C" Q_DECL_EXPORT
void ritual_set_14QMetaCallEvent4Data14method_offset_(
    QMetaCallEvent::Data *self,
    ushort value) {
  self->method_offset_ = value;
}

//  reads the data member ushort QMetaCallEvent::Data::method_relative_
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QMetaCallEvent4Data16method_relative_(
    QMetaCallEvent::Data *self) {
  return self->method_relative_;
}

//  writes the data member ushort QMetaCallEvent::Data::method_relative_
extern "C" Q_DECL_EXPORT
void ritual_set_14QMetaCallEvent4Data16method_relative_(
    QMetaCallEvent::Data *self,
    ushort value) {
  self->method_relative_ = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaCallEvent::Data, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaCallEvent_Data() {
  return new QMetaType(QMetaType::fromType<QMetaCallEvent::Data>());
}
