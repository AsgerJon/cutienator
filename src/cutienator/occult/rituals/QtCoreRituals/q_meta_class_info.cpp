//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetaobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qmetaobject.h>

//  QMetaClassInfo::QMetaClassInfo()
extern "C" Q_DECL_EXPORT
QMetaClassInfo *ritual_ZN14QMetaClassInfoC1Ev() {
  return new QMetaClassInfo();
}

//  const char *QMetaClassInfo::name() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK14QMetaClassInfo4nameEv(const QMetaClassInfo *self) {
  return self->name();
}

//  const char *QMetaClassInfo::value() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK14QMetaClassInfo5valueEv(const QMetaClassInfo *self) {
  return self->value();
}

//  const QMetaObject *QMetaClassInfo::enclosingMetaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QMetaClassInfo19enclosingMetaObjectEv(
    const QMetaClassInfo *self) {
  return self->enclosingMetaObject();
}

//  QMetaClassInfo::~QMetaClassInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMetaClassInfoD1Ev(QMetaClassInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMetaClassInfo::QMetaClassInfo(const QMetaClassInfo &other)
extern "C" Q_DECL_EXPORT
QMetaClassInfo *ritual_ZN14QMetaClassInfoC1ERKS_(
    const QMetaClassInfo *other) {
  return new QMetaClassInfo(*other);
}

//  reads the data member const QMetaObject * QMetaClassInfo::mobj
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_14QMetaClassInfo4mobj(QMetaClassInfo *self) {
  return self->mobj;
}

//  writes the data member const QMetaObject * QMetaClassInfo::mobj
extern "C" Q_DECL_EXPORT
void ritual_set_14QMetaClassInfo4mobj(
    QMetaClassInfo *self,
    const QMetaObject *value) {
  self->mobj = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member Data QMetaClassInfo::data
extern "C" Q_DECL_EXPORT
QMetaClassInfo::Data *ritual_get_14QMetaClassInfo4data(
    QMetaClassInfo *self) {
  return &self->data;
}

//  writes the data member Data QMetaClassInfo::data
extern "C" Q_DECL_EXPORT
void ritual_set_14QMetaClassInfo4data(
    QMetaClassInfo *self,
    const QMetaClassInfo::Data *value) {
  self->data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaClassInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaClassInfo() {
  return new QMetaType(QMetaType::fromType<QMetaClassInfo>());
}
