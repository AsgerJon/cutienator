//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomLocale, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomLocale::DomLocale()
extern "C" Q_DECL_EXPORT
DomLocale *ritual_cute_dom_locale_new() {
  return new DomLocale();
}

//  DomLocale::~DomLocale()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_locale_delete(DomLocale *self) {
  delete self;
}

//  void DomLocale::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_locale_read(DomLocale *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomLocale::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_locale_write(
    const DomLocale *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomLocale::hasAttributeLanguage() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_locale_hasAttributeLanguage(const DomLocale *self) {
  return self->hasAttributeLanguage();
}

//  QString DomLocale::attributeLanguage() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_locale_attributeLanguage(const DomLocale *self) {
  return new QString(self->attributeLanguage());
}

//  void DomLocale::setAttributeLanguage(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_locale_setAttributeLanguage(
    DomLocale *self,
    const QString *a) {
  self->setAttributeLanguage(*a);
}

//  void DomLocale::clearAttributeLanguage()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_locale_clearAttributeLanguage(DomLocale *self) {
  self->clearAttributeLanguage();
}

//  bool DomLocale::hasAttributeCountry() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_locale_hasAttributeCountry(const DomLocale *self) {
  return self->hasAttributeCountry();
}

//  QString DomLocale::attributeCountry() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_locale_attributeCountry(const DomLocale *self) {
  return new QString(self->attributeCountry());
}

//  void DomLocale::setAttributeCountry(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_locale_setAttributeCountry(
    DomLocale *self,
    const QString *a) {
  self->setAttributeCountry(*a);
}

//  void DomLocale::clearAttributeCountry()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_locale_clearAttributeCountry(DomLocale *self) {
  self->clearAttributeCountry();
}
