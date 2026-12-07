//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/6.12.0/QtOpcUa/private/qopcuagenericstructhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpcUa/QtOpcUa>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/private/qopcuagenericstructhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtOpcUa/qopcuaenumdefinition.h>

//  QOpcUaGenericStructHandlerPrivate::EnumMapEntry::EnumMapEntry()
extern "C" Q_DECL_EXPORT
QOpcUaGenericStructHandlerPrivate::EnumMapEntry *ritual_ZN33QOpcUaGenericStructHandlerPrivate12EnumMapEntryC1Ev() {
  return new QOpcUaGenericStructHandlerPrivate::EnumMapEntry();
}

//  reads the data member QString
//      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry4name(
    QOpcUaGenericStructHandlerPrivate::EnumMapEntry *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::name
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry4name(
    QOpcUaGenericStructHandlerPrivate::EnumMapEntry *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString
//      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::nodeId
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry6nodeId(
    QOpcUaGenericStructHandlerPrivate::EnumMapEntry *self) {
  return new QString(self->nodeId);
}

//  writes the data member QString
//      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::nodeId
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry6nodeId(
    QOpcUaGenericStructHandlerPrivate::EnumMapEntry *self,
    const QString *value) {
  self->nodeId = *value;
}

//  reads the data member bool
//      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::isAbstract
extern "C" Q_DECL_EXPORT
bool ritual_get_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry10isAbstract(
    QOpcUaGenericStructHandlerPrivate::EnumMapEntry *self) {
  return self->isAbstract;
}

//  writes the data member bool
//      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::isAbstract
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry10isAbstract(
    QOpcUaGenericStructHandlerPrivate::EnumMapEntry *self,
    bool value) {
  self->isAbstract = value;
}

//  reads the data member QOpcUaEnumDefinition
//      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::enumDefinition
extern "C" Q_DECL_EXPORT
QOpcUaEnumDefinition *ritual_get_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry14enumDefinition(
    QOpcUaGenericStructHandlerPrivate::EnumMapEntry *self) {
  return &self->enumDefinition;
}

//  writes the data member QOpcUaEnumDefinition
//      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::enumDefinition
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry14enumDefinition(
    QOpcUaGenericStructHandlerPrivate::EnumMapEntry *self,
    const QOpcUaEnumDefinition *value) {
  self->enumDefinition = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QOpcUaGenericStructHandlerPrivate::EnumMapEntry::~EnumMapEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QOpcUaGenericStructHandlerPrivate12EnumMapEntryD1Ev(
    QOpcUaGenericStructHandlerPrivate::EnumMapEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpcUaGenericStructHandlerPrivate::EnumMapEntry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaGenericStructHandlerPrivate_EnumMapEntry() {
  return new QMetaType(QMetaType::fromType<QOpcUaGenericStructHandlerPrivate::EnumMapEntry>());
}
