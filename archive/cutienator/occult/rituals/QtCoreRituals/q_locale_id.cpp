//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QLocaleId::operator==(QLocaleId other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QLocaleIdeqES_(
    const QLocaleId *self,
    const QLocaleId *other) {
  return self->operator==(*other);
}

//  bool QLocaleId::operator!=(QLocaleId other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QLocaleIdneES_(
    const QLocaleId *self,
    const QLocaleId *other) {
  return self->operator!=(*other);
}

//  bool QLocaleId::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QLocaleId7isValidEv(const QLocaleId *self) {
  return self->isValid();
}

//  bool QLocaleId::matchesAll() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QLocaleId10matchesAllEv(const QLocaleId *self) {
  return self->matchesAll();
}

//  bool QLocaleId::acceptLanguage(quint16 lang) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QLocaleId14acceptLanguageEt(
    const QLocaleId *self,
    quint16 lang) {
  return self->acceptLanguage(lang);
}

//  bool QLocaleId::acceptScriptTerritory(QLocaleId other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QLocaleId21acceptScriptTerritoryES_(
    const QLocaleId *self,
    const QLocaleId *other) {
  return self->acceptScriptTerritory(*other);
}

//  QLocaleId::~QLocaleId()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QLocaleIdD1Ev(QLocaleId *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLocaleId::QLocaleId()
extern "C" Q_DECL_EXPORT
QLocaleId *ritual_ZN9QLocaleIdC1Ev() {
  return new QLocaleId();
}

//  QLocaleId::QLocaleId(const QLocaleId &other)
extern "C" Q_DECL_EXPORT
QLocaleId *ritual_ZN9QLocaleIdC1ERKS_(const QLocaleId *other) {
  return new QLocaleId(*other);
}

//  reads the data member ushort QLocaleId::language_id
extern "C" Q_DECL_EXPORT
ushort ritual_get_9QLocaleId11language_id(QLocaleId *self) {
  return self->language_id;
}

//  writes the data member ushort QLocaleId::language_id
extern "C" Q_DECL_EXPORT
void ritual_set_9QLocaleId11language_id(QLocaleId *self, ushort value) {
  self->language_id = value;
}

//  reads the data member ushort QLocaleId::script_id
extern "C" Q_DECL_EXPORT
ushort ritual_get_9QLocaleId9script_id(QLocaleId *self) {
  return self->script_id;
}

//  writes the data member ushort QLocaleId::script_id
extern "C" Q_DECL_EXPORT
void ritual_set_9QLocaleId9script_id(QLocaleId *self, ushort value) {
  self->script_id = value;
}

//  reads the data member ushort QLocaleId::territory_id
extern "C" Q_DECL_EXPORT
ushort ritual_get_9QLocaleId12territory_id(QLocaleId *self) {
  return self->territory_id;
}

//  writes the data member ushort QLocaleId::territory_id
extern "C" Q_DECL_EXPORT
void ritual_set_9QLocaleId12territory_id(QLocaleId *self, ushort value) {
  self->territory_id = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLocaleId, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocaleId() {
  return new QMetaType(QMetaType::fromType<QLocaleId>());
}
