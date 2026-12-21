//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomHeader, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomHeader::DomHeader()
extern "C" Q_DECL_EXPORT
DomHeader *ritual_cute_dom_header_new() {
  return new DomHeader();
}

//  DomHeader::~DomHeader()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_header_delete(DomHeader *self) {
  delete self;
}

//  void DomHeader::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_header_read(DomHeader *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomHeader::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_header_write(
    const DomHeader *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomHeader::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_header_text(const DomHeader *self) {
  return new QString(self->text());
}

//  void DomHeader::setText(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_header_setText(DomHeader *self, const QString *a) {
  self->setText(*a);
}

//  bool DomHeader::hasAttributeLocation() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_header_hasAttributeLocation(const DomHeader *self) {
  return self->hasAttributeLocation();
}

//  QString DomHeader::attributeLocation() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_header_attributeLocation(const DomHeader *self) {
  return new QString(self->attributeLocation());
}

//  void DomHeader::setAttributeLocation(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_header_setAttributeLocation(
    DomHeader *self,
    const QString *a) {
  self->setAttributeLocation(*a);
}

//  void DomHeader::clearAttributeLocation()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_header_clearAttributeLocation(DomHeader *self) {
  self->clearAttributeLocation();
}
