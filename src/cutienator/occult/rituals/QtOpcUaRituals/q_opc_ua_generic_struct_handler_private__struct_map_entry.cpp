//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/6.12.0/QtOpcUa/private/qopcuagenericstructhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpcUa/QtOpcUa>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/private/qopcuagenericstructhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtOpcUa/qopcuastructuredefinition.h>

//  QOpcUaGenericStructHandlerPrivate::StructMapEntry::StructMapEntry()
extern "C" Q_DECL_EXPORT
QOpcUaGenericStructHandlerPrivate::StructMapEntry *ritual_ZN33QOpcUaGenericStructHandlerPrivate14StructMapEntryC1Ev() {
  return new QOpcUaGenericStructHandlerPrivate::StructMapEntry();
}

//  reads the data member QString
//      QOpcUaGenericStructHandlerPrivate::StructMapEntry::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QOpcUaGenericStructHandlerPrivate14StructMapEntry4name(
    QOpcUaGenericStructHandlerPrivate::StructMapEntry *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QOpcUaGenericStructHandlerPrivate::StructMapEntry::name
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaGenericStructHandlerPrivate14StructMapEntry4name(
    QOpcUaGenericStructHandlerPrivate::StructMapEntry *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString
//      QOpcUaGenericStructHandlerPrivate::StructMapEntry::nodeId
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QOpcUaGenericStructHandlerPrivate14StructMapEntry6nodeId(
    QOpcUaGenericStructHandlerPrivate::StructMapEntry *self) {
  return new QString(self->nodeId);
}

//  writes the data member QString
//      QOpcUaGenericStructHandlerPrivate::StructMapEntry::nodeId
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaGenericStructHandlerPrivate14StructMapEntry6nodeId(
    QOpcUaGenericStructHandlerPrivate::StructMapEntry *self,
    const QString *value) {
  self->nodeId = *value;
}

//  reads the data member bool
//      QOpcUaGenericStructHandlerPrivate::StructMapEntry::isAbstract
extern "C" Q_DECL_EXPORT
bool ritual_get_33QOpcUaGenericStructHandlerPrivate14StructMapEntry10isAbstract(
    QOpcUaGenericStructHandlerPrivate::StructMapEntry *self) {
  return self->isAbstract;
}

//  writes the data member bool
//      QOpcUaGenericStructHandlerPrivate::StructMapEntry::isAbstract
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaGenericStructHandlerPrivate14StructMapEntry10isAbstract(
    QOpcUaGenericStructHandlerPrivate::StructMapEntry *self,
    bool value) {
  self->isAbstract = value;
}

//  reads the data member QOpcUaStructureDefinition
//      QOpcUaGenericStructHandlerPrivate::StructMapEntry::structureDefinitio
//      n
extern "C" Q_DECL_EXPORT
QOpcUaStructureDefinition *ritual_get_33QOpcUaGenericStructHandlerPrivate14StructMapEntry19structureDefinition(
    QOpcUaGenericStructHandlerPrivate::StructMapEntry *self) {
  return &self->structureDefinition;
}

//  writes the data member QOpcUaStructureDefinition
//      QOpcUaGenericStructHandlerPrivate::StructMapEntry::structureDefinitio
//      n
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaGenericStructHandlerPrivate14StructMapEntry19structureDefinition(
    QOpcUaGenericStructHandlerPrivate::StructMapEntry *self,
    const QOpcUaStructureDefinition *value) {
  self->structureDefinition = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QOpcUaGenericStructHandlerPrivate::StructMapEntry::~StructMapEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QOpcUaGenericStructHandlerPrivate14StructMapEntryD1Ev(
    QOpcUaGenericStructHandlerPrivate::StructMapEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpcUaGenericStructHandlerPrivate::StructMapEntry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaGenericStructHandlerPrivate_StructMapEntry() {
  return new QMetaType(QMetaType::fromType<QOpcUaGenericStructHandlerPrivate::StructMapEntry>());
}
