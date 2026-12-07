//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomLocale::DomLocale()
extern "C" Q_DECL_EXPORT
DomLocale *ritual_ZN9DomLocaleC1Ev() {
  return new DomLocale();
}

//  DomLocale::~DomLocale()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLocaleD1Ev(DomLocale *self) {
  delete self;
}

//  void DomLocale::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLocale4readER16QXmlStreamReader(
    DomLocale *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomLocale::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9DomLocale5writeER16QXmlStreamWriterRK7QString(
    const DomLocale *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomLocale::hasAttributeLanguage() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomLocale20hasAttributeLanguageEv(const DomLocale *self) {
  return self->hasAttributeLanguage();
}

//  QString DomLocale::attributeLanguage() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomLocale17attributeLanguageEv(const DomLocale *self) {
  return new QString(self->attributeLanguage());
}

//  void DomLocale::setAttributeLanguage(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLocale20setAttributeLanguageERK7QString(
    DomLocale *self,
    const QString *a) {
  self->setAttributeLanguage(*a);
}

//  void DomLocale::clearAttributeLanguage()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLocale22clearAttributeLanguageEv(DomLocale *self) {
  self->clearAttributeLanguage();
}

//  bool DomLocale::hasAttributeCountry() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomLocale19hasAttributeCountryEv(const DomLocale *self) {
  return self->hasAttributeCountry();
}

//  QString DomLocale::attributeCountry() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomLocale16attributeCountryEv(const DomLocale *self) {
  return new QString(self->attributeCountry());
}

//  void DomLocale::setAttributeCountry(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLocale19setAttributeCountryERK7QString(
    DomLocale *self,
    const QString *a) {
  self->setAttributeCountry(*a);
}

//  void DomLocale::clearAttributeCountry()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLocale21clearAttributeCountryEv(DomLocale *self) {
  self->clearAttributeCountry();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomLocale::m_attr_language
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomLocale15m_attr_language(DomLocale *self) {
  return new QString(self->m_attr_language);
}

//  writes the data member QString DomLocale::m_attr_language
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLocale15m_attr_language(
    DomLocale *self,
    const QString *value) {
  self->m_attr_language = *value;
}

//  reads the data member bool DomLocale::m_has_attr_language
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomLocale19m_has_attr_language(DomLocale *self) {
  return self->m_has_attr_language;
}

//  writes the data member bool DomLocale::m_has_attr_language
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLocale19m_has_attr_language(
    DomLocale *self,
    bool value) {
  self->m_has_attr_language = value;
}

//  reads the data member QString DomLocale::m_attr_country
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomLocale14m_attr_country(DomLocale *self) {
  return new QString(self->m_attr_country);
}

//  writes the data member QString DomLocale::m_attr_country
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLocale14m_attr_country(
    DomLocale *self,
    const QString *value) {
  self->m_attr_country = *value;
}

//  reads the data member bool DomLocale::m_has_attr_country
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomLocale18m_has_attr_country(DomLocale *self) {
  return self->m_has_attr_country;
}

//  writes the data member bool DomLocale::m_has_attr_country
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLocale18m_has_attr_country(DomLocale *self, bool value) {
  self->m_has_attr_country = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomLocale, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomLocale() {
  return new QMetaType(QMetaType::fromType<DomLocale>());
}
