//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetatype.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qmetatype.h>

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QMetaTypeInterface::QMetaTypeInterface()
extern "C" Q_DECL_EXPORT
QtPrivate::QMetaTypeInterface *ritual_ZN9QtPrivate18QMetaTypeInterfaceC1Ev() {
  return new QtPrivate::QMetaTypeInterface();
}

//  reads the data member ushort QtPrivate::QMetaTypeInterface::revision
extern "C" Q_DECL_EXPORT
ushort ritual_get_9QtPrivate18QMetaTypeInterface8revision(
    QtPrivate::QMetaTypeInterface *self) {
  return self->revision;
}

//  writes the data member ushort QtPrivate::QMetaTypeInterface::revision
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface8revision(
    QtPrivate::QMetaTypeInterface *self,
    ushort value) {
  self->revision = value;
}

//  reads the data member ushort QtPrivate::QMetaTypeInterface::alignment
extern "C" Q_DECL_EXPORT
ushort ritual_get_9QtPrivate18QMetaTypeInterface9alignment(
    QtPrivate::QMetaTypeInterface *self) {
  return self->alignment;
}

//  writes the data member ushort QtPrivate::QMetaTypeInterface::alignment
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface9alignment(
    QtPrivate::QMetaTypeInterface *self,
    ushort value) {
  self->alignment = value;
}

//  reads the data member uint QtPrivate::QMetaTypeInterface::size
extern "C" Q_DECL_EXPORT
uint ritual_get_9QtPrivate18QMetaTypeInterface4size(
    QtPrivate::QMetaTypeInterface *self) {
  return self->size;
}

//  writes the data member uint QtPrivate::QMetaTypeInterface::size
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface4size(
    QtPrivate::QMetaTypeInterface *self,
    uint value) {
  self->size = value;
}

//  reads the data member uint QtPrivate::QMetaTypeInterface::flags
extern "C" Q_DECL_EXPORT
uint ritual_get_9QtPrivate18QMetaTypeInterface5flags(
    QtPrivate::QMetaTypeInterface *self) {
  return self->flags;
}

//  writes the data member uint QtPrivate::QMetaTypeInterface::flags
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface5flags(
    QtPrivate::QMetaTypeInterface *self,
    uint value) {
  self->flags = value;
}

//  reads the data member MetaObjectFn
//      QtPrivate::QMetaTypeInterface::metaObjectFn
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface12metaObjectFn(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->metaObjectFn);
}

//  writes the data member MetaObjectFn
//      QtPrivate::QMetaTypeInterface::metaObjectFn
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface12metaObjectFn(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->metaObjectFn = reinterpret_cast<QtPrivate::QMetaTypeInterface::MetaObjectFn>(value);
}

//  reads the data member const char * QtPrivate::QMetaTypeInterface::name
extern "C" Q_DECL_EXPORT
const char *ritual_get_9QtPrivate18QMetaTypeInterface4name(
    QtPrivate::QMetaTypeInterface *self) {
  return self->name;
}

//  writes the data member const char * QtPrivate::QMetaTypeInterface::name
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface4name(
    QtPrivate::QMetaTypeInterface *self,
    const char *value) {
  self->name = value;
}

//  reads the data member DefaultCtrFn
//      QtPrivate::QMetaTypeInterface::defaultCtr
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface10defaultCtr(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->defaultCtr);
}

//  writes the data member DefaultCtrFn
//      QtPrivate::QMetaTypeInterface::defaultCtr
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface10defaultCtr(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->defaultCtr = reinterpret_cast<QtPrivate::QMetaTypeInterface::DefaultCtrFn>(value);
}

//  reads the data member CopyCtrFn QtPrivate::QMetaTypeInterface::copyCtr
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface7copyCtr(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->copyCtr);
}

//  writes the data member CopyCtrFn QtPrivate::QMetaTypeInterface::copyCtr
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface7copyCtr(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->copyCtr = reinterpret_cast<QtPrivate::QMetaTypeInterface::CopyCtrFn>(value);
}

//  reads the data member MoveCtrFn QtPrivate::QMetaTypeInterface::moveCtr
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface7moveCtr(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->moveCtr);
}

//  writes the data member MoveCtrFn QtPrivate::QMetaTypeInterface::moveCtr
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface7moveCtr(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->moveCtr = reinterpret_cast<QtPrivate::QMetaTypeInterface::MoveCtrFn>(value);
}

//  reads the data member DtorFn QtPrivate::QMetaTypeInterface::dtor
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface4dtor(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->dtor);
}

//  writes the data member DtorFn QtPrivate::QMetaTypeInterface::dtor
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface4dtor(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->dtor = reinterpret_cast<QtPrivate::QMetaTypeInterface::DtorFn>(value);
}

//  reads the data member EqualsFn QtPrivate::QMetaTypeInterface::equals
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface6equals(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->equals);
}

//  writes the data member EqualsFn QtPrivate::QMetaTypeInterface::equals
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface6equals(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->equals = reinterpret_cast<QtPrivate::QMetaTypeInterface::EqualsFn>(value);
}

//  reads the data member LessThanFn QtPrivate::QMetaTypeInterface::lessThan
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface8lessThan(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->lessThan);
}

//  writes the data member LessThanFn QtPrivate::QMetaTypeInterface::lessThan
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface8lessThan(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->lessThan = reinterpret_cast<QtPrivate::QMetaTypeInterface::LessThanFn>(value);
}

//  reads the data member DebugStreamFn
//      QtPrivate::QMetaTypeInterface::debugStream
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface11debugStream(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->debugStream);
}

//  writes the data member DebugStreamFn
//      QtPrivate::QMetaTypeInterface::debugStream
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface11debugStream(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->debugStream = reinterpret_cast<QtPrivate::QMetaTypeInterface::DebugStreamFn>(value);
}

//  reads the data member DataStreamOutFn
//      QtPrivate::QMetaTypeInterface::dataStreamOut
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface13dataStreamOut(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->dataStreamOut);
}

//  writes the data member DataStreamOutFn
//      QtPrivate::QMetaTypeInterface::dataStreamOut
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface13dataStreamOut(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->dataStreamOut = reinterpret_cast<QtPrivate::QMetaTypeInterface::DataStreamOutFn>(value);
}

//  reads the data member DataStreamInFn
//      QtPrivate::QMetaTypeInterface::dataStreamIn
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface12dataStreamIn(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->dataStreamIn);
}

//  writes the data member DataStreamInFn
//      QtPrivate::QMetaTypeInterface::dataStreamIn
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface12dataStreamIn(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->dataStreamIn = reinterpret_cast<QtPrivate::QMetaTypeInterface::DataStreamInFn>(value);
}

//  reads the data member LegacyRegisterOp
//      QtPrivate::QMetaTypeInterface::legacyRegisterOp
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QMetaTypeInterface16legacyRegisterOp(
    QtPrivate::QMetaTypeInterface *self) {
  return reinterpret_cast<void *>(self->legacyRegisterOp);
}

//  writes the data member LegacyRegisterOp
//      QtPrivate::QMetaTypeInterface::legacyRegisterOp
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QMetaTypeInterface16legacyRegisterOp(
    QtPrivate::QMetaTypeInterface *self,
    void *value) {
  self->legacyRegisterOp = reinterpret_cast<QtPrivate::QMetaTypeInterface::LegacyRegisterOp>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QtPrivate::QMetaTypeInterface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QMetaTypeInterface() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QMetaTypeInterface>());
}
