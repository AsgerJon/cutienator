//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlcompiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  DocumentModel::XmlLocation::XmlLocation(int theLine, int theColumn)
extern "C" Q_DECL_EXPORT
DocumentModel::XmlLocation *ritual_ZN13DocumentModel11XmlLocationC1Eii(
    int theLine,
    int theColumn) {
  return new DocumentModel::XmlLocation(theLine, theColumn);
}

//  DocumentModel::XmlLocation::~XmlLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DocumentModel11XmlLocationD1Ev(
    DocumentModel::XmlLocation *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  DocumentModel::XmlLocation::XmlLocation(const DocumentModel::XmlLocation
//      &other)
extern "C" Q_DECL_EXPORT
DocumentModel::XmlLocation *ritual_ZN13DocumentModel11XmlLocationC1ERKS0_(
    const DocumentModel::XmlLocation *other) {
  return new DocumentModel::XmlLocation(*other);
}

//  reads the data member int DocumentModel::XmlLocation::line
extern "C" Q_DECL_EXPORT
int ritual_get_13DocumentModel11XmlLocation4line(
    DocumentModel::XmlLocation *self) {
  return self->line;
}

//  writes the data member int DocumentModel::XmlLocation::line
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel11XmlLocation4line(
    DocumentModel::XmlLocation *self,
    int value) {
  self->line = value;
}

//  reads the data member int DocumentModel::XmlLocation::column
extern "C" Q_DECL_EXPORT
int ritual_get_13DocumentModel11XmlLocation6column(
    DocumentModel::XmlLocation *self) {
  return self->column;
}

//  writes the data member int DocumentModel::XmlLocation::column
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel11XmlLocation6column(
    DocumentModel::XmlLocation *self,
    int value) {
  self->column = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DocumentModel::XmlLocation, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DocumentModel_XmlLocation() {
  return new QMetaType(QMetaType::fromType<DocumentModel::XmlLocation>());
}
