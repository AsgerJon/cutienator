//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomString, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomString::DomString()
extern "C" Q_DECL_EXPORT
DomString *ritual_cute_dom_string_new() {
  return new DomString();
}

//  DomString::~DomString()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_delete(DomString *self) {
  delete self;
}

//  void DomString::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_read(DomString *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomString::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_write(
    const DomString *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomString::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_text(const DomString *self) {
  return new QString(self->text());
}

//  void DomString::setText(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_setText(DomString *self, const QString *a) {
  self->setText(*a);
}

//  bool DomString::hasAttributeNotr() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_hasAttributeNotr(const DomString *self) {
  return self->hasAttributeNotr();
}

//  QString DomString::attributeNotr() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_attributeNotr(const DomString *self) {
  return new QString(self->attributeNotr());
}

//  void DomString::setAttributeNotr(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_setAttributeNotr(
    DomString *self,
    const QString *a) {
  self->setAttributeNotr(*a);
}

//  void DomString::clearAttributeNotr()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_clearAttributeNotr(DomString *self) {
  self->clearAttributeNotr();
}

//  bool DomString::hasAttributeComment() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_hasAttributeComment(const DomString *self) {
  return self->hasAttributeComment();
}

//  QString DomString::attributeComment() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_attributeComment(const DomString *self) {
  return new QString(self->attributeComment());
}

//  void DomString::setAttributeComment(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_setAttributeComment(
    DomString *self,
    const QString *a) {
  self->setAttributeComment(*a);
}

//  void DomString::clearAttributeComment()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_clearAttributeComment(DomString *self) {
  self->clearAttributeComment();
}

//  bool DomString::hasAttributeExtraComment() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_hasAttributeExtraComment(const DomString *self) {
  return self->hasAttributeExtraComment();
}

//  QString DomString::attributeExtraComment() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_attributeExtraComment(
    const DomString *self) {
  return new QString(self->attributeExtraComment());
}

//  void DomString::setAttributeExtraComment(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_setAttributeExtraComment(
    DomString *self,
    const QString *a) {
  self->setAttributeExtraComment(*a);
}

//  void DomString::clearAttributeExtraComment()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_clearAttributeExtraComment(DomString *self) {
  self->clearAttributeExtraComment();
}

//  bool DomString::hasAttributeId() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_hasAttributeId(const DomString *self) {
  return self->hasAttributeId();
}

//  QString DomString::attributeId() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_attributeId(const DomString *self) {
  return new QString(self->attributeId());
}

//  void DomString::setAttributeId(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_setAttributeId(
    DomString *self,
    const QString *a) {
  self->setAttributeId(*a);
}

//  void DomString::clearAttributeId()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_clearAttributeId(DomString *self) {
  self->clearAttributeId();
}
