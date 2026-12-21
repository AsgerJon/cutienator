//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomUrl, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomUrl::DomUrl()
extern "C" Q_DECL_EXPORT
DomUrl *ritual_cute_dom_url_new() {
  return new DomUrl();
}

//  DomUrl::~DomUrl()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_url_delete(DomUrl *self) {
  delete self;
}

//  void DomUrl::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_url_read(DomUrl *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomUrl::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_url_write(
    const DomUrl *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  DomString * DomUrl::elementString() const
extern "C" Q_DECL_EXPORT
DomString *ritual_cute_dom_url_elementString(const DomUrl *self) {
  return self->elementString();
}

//  DomString * DomUrl::takeElementString()
extern "C" Q_DECL_EXPORT
DomString *ritual_cute_dom_url_takeElementString(DomUrl *self) {
  return self->takeElementString();
}

//  void DomUrl::setElementString(DomString *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_url_setElementString(DomUrl *self, DomString *a) {
  self->setElementString(a);
}

//  bool DomUrl::hasElementString() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_url_hasElementString(const DomUrl *self) {
  return self->hasElementString();
}

//  void DomUrl::clearElementString()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_url_clearElementString(DomUrl *self) {
  self->clearElementString();
}
